#!/usr/bin/env python3
"""Control de comprobantes de gastos de una pyme ficticia.

Trabajo final del curso "Agentes de IA aplicados a las ciencias económicas"
(Secretaría de Extensión, FCE-UNC). Autor: Ignacio Muesa.

Qué hace este script (los cálculos y controles los hace el código, no el agente):

1. Lee un lote de comprobantes en CSV o JSON.
2. Valida cada fila: campos obligatorios, formato y dígito verificador del CUIT,
   fechas, importes negativos.
3. Controla que neto + IVA = total (con una tolerancia de redondeo).
4. Detecta duplicados: mismo CUIT emisor + tipo + punto de venta + número.
5. Clasifica cada comprobante en una categoría de gasto con reglas por palabras
   clave (lista cerrada) o lo deja "sin_clasificar".
6. Marca "a revisar" todo comprobante con algún problema y explica el motivo.
7. Escribe una planilla de carga EN BORRADOR en datos/salida/ y muestra un
   resumen en JSON por pantalla.

El script nunca modifica el archivo de entrada y nunca escribe la planilla
definitiva: pasar un borrador a definitivo requiere la aprobación de una persona
(ver --aprobar).

Solo usa la biblioteca estándar de Python 3 (3.9 o superior).

Ejemplos:
    python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_lote1.csv
    python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_lote1.csv --salida datos/salida
    python3 herramientas/control_comprobantes.py --aprobar datos/salida/lote1_borrador.csv
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import unicodedata
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------

CAMPOS_ENTRADA = [
    "id", "fecha", "tipo", "punto_venta", "numero", "cuit_emisor",
    "razon_social", "descripcion", "neto", "iva", "total",
]
OBLIGATORIOS = CAMPOS_ENTRADA  # todos los campos de entrada son obligatorios

CAMPOS_SALIDA = CAMPOS_ENTRADA + [
    "tipo_normalizado", "categoria", "estado", "motivo",
    "archivo_origen", "fila_origen", "estado_planilla",
]

# Lista cerrada de categorías y palabras clave que las activan (sin tildes,
# en minúscula). El orden importa: gana la primera categoría que coincide.
REGLAS_CATEGORIA = [
    ("alquiler", ["alquiler", "expensas", "locacion"]),
    ("combustible", ["combustible", "nafta", "gasoil", "diesel", "gnc", "estacion de servicio"]),
    ("servicios", ["electricidad", "energia electrica", "gas natural", "agua corriente",
                   "internet", "telefonia", "telefono", "abono", "servicio de luz",
                   "servicio de gas", "servicio de agua", "luz", "servicio tecnico"]),
    ("honorarios", ["honorarios", "asesoramiento", "contable", "contador", "abogad",
                    "consultoria", "estudio juridico"]),
    ("insumos", ["resma", "insumo", "tornillo", "ferreteria", "papel", "libreria",
                 "tinta", "toner", "cartucho", "limpieza", "pintura", "herramienta",
                 "lampara", "cinta", "guantes", "materiales"]),
]
CATEGORIAS_VALIDAS = [c for c, _ in REGLAS_CATEGORIA] + ["otros"]

# Tipos de comprobante aceptados y su abreviatura normalizada.
TIPOS = {
    "factura a": "FA", "fa": "FA", "a": "FA",
    "factura b": "FB", "fb": "FB", "b": "FB",
    "factura c": "FC", "fc": "FC", "c": "FC",
    "nota de credito a": "NCA", "nca": "NCA",
    "nota de credito b": "NCB", "ncb": "NCB",
    "nota de credito c": "NCC", "ncc": "NCC",
    "nota de credito": "NC", "nc": "NC",
    "nota de debito a": "NDA", "nda": "NDA",
    "nota de debito b": "NDB", "ndb": "NDB",
    "nota de debito c": "NDC", "ndc": "NDC",
    "nota de debito": "ND", "nd": "ND",
}

PESOS_CUIT = [5, 4, 3, 2, 7, 6, 5, 4, 3, 2]
CENTAVO = Decimal("0.01")
MARCA_BORRADOR = "BORRADOR - pendiente de aprobación humana"
MARCA_FINAL = "FINAL - aprobado"


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------

def sin_tildes(texto: str) -> str:
    """Devuelve el texto en minúscula y sin tildes, para comparar palabras clave."""
    texto = unicodedata.normalize("NFD", texto or "")
    texto = "".join(ch for ch in texto if unicodedata.category(ch) != "Mn")
    return texto.lower().strip()


def parse_importe(valor):
    """Convierte un importe a Decimal. Acepta '1234.50', '1234,50', '1.234,50'
    y '$ 1.234,50'. Devuelve None si está vacío y lanza ValueError si no es número."""
    if valor is None:
        return None
    s = str(valor).strip().replace("$", "").replace(" ", "")
    if s == "":
        return None
    if "," in s and "." in s:
        # El separador decimal es el que aparece último.
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return Decimal(s).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ValueError(f"importe no numérico: {valor!r}")


def parse_fecha(valor: str):
    """Acepta AAAA-MM-DD o DD/MM/AAAA. Devuelve date o None si no es válida."""
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return dt.datetime.strptime((valor or "").strip(), fmt).date()
        except ValueError:
            continue
    return None


def digito_verificador_cuit(diez_digitos: str) -> int:
    """Calcula el dígito verificador de un CUIT con el algoritmo módulo 11.
    Devuelve -1 cuando el resultado da 10 (CUIT inválido con ese prefijo)."""
    suma = sum(int(d) * p for d, p in zip(diez_digitos, PESOS_CUIT))
    resto = 11 - (suma % 11)
    if resto == 11:
        return 0
    if resto == 10:
        return -1
    return resto


def validar_cuit(cuit: str):
    """Devuelve (ok, motivo). Acepta con o sin guiones (30-99000001-4 o 30990000014)."""
    digitos = re.sub(r"\D", "", cuit or "")
    if len(digitos) != 11:
        return False, f"CUIT con formato inválido ({len(digitos)} dígitos, se esperan 11)"
    esperado = digito_verificador_cuit(digitos[:10])
    if esperado == -1 or int(digitos[10]) != esperado:
        return False, "CUIT con dígito verificador incorrecto"
    return True, ""


def normalizar_tipo(tipo: str) -> str:
    t = re.sub(r"\s+", " ", sin_tildes(tipo))
    return TIPOS.get(t, "")


def normalizar_numero(valor: str) -> str:
    """'123' y '00000123' son el mismo número de comprobante."""
    d = re.sub(r"\D", "", valor or "")
    return d.lstrip("0") or ("0" if d else "")


def clasificar(descripcion: str, razon_social: str = "") -> str:
    """Asigna una categoría por palabras clave en la descripción (y la razón social
    como respaldo). Devuelve 'sin_clasificar' si ninguna regla coincide."""
    texto = sin_tildes(f"{descripcion} {razon_social}")
    for categoria, claves in REGLAS_CATEGORIA:
        for clave in claves:
            if re.search(r"\b" + re.escape(clave), texto):
                return categoria
    return "sin_clasificar"


def fmt(d) -> str:
    return "" if d is None else f"{d:.2f}"


# ---------------------------------------------------------------------------
# Lectura
# ---------------------------------------------------------------------------

def leer_lote(ruta: Path):
    """Lee un CSV (separado por coma o punto y coma) o un JSON (lista de objetos,
    o un objeto con la clave 'comprobantes'). Devuelve una lista de dicts."""
    if not ruta.is_file():
        raise FileNotFoundError(f"No existe el archivo de entrada: {ruta}")
    if ruta.suffix.lower() == ".json":
        data = json.loads(ruta.read_text(encoding="utf-8-sig"))
        if isinstance(data, dict):
            data = data.get("comprobantes", [])
        if not isinstance(data, list):
            raise ValueError("El JSON debe ser una lista de comprobantes.")
        return [{k: ("" if v is None else str(v)) for k, v in fila.items()} for fila in data]
    texto = ruta.read_text(encoding="utf-8-sig")
    primera = texto.splitlines()[0] if texto.strip() else ""
    sep = ";" if primera.count(";") > primera.count(",") else ","
    lector = csv.DictReader(texto.splitlines(), delimiter=sep)
    if lector.fieldnames:
        lector.fieldnames = [f.strip() for f in lector.fieldnames]
    return [{k: (v or "") for k, v in fila.items() if k is not None} for fila in lector]


# ---------------------------------------------------------------------------
# Control
# ---------------------------------------------------------------------------

def controlar(filas, archivo_origen: str, tolerancia: Decimal = CENTAVO,
              respetar_categoria: bool = False):
    """Aplica todos los controles a cada fila. Devuelve la lista de filas de salida.

    Con respetar_categoria=True (se usa al aprobar), una categoría de la lista
    cerrada que ya trae la fila se mantiene: así no se pierde la que asignó la
    persona a un comprobante que las reglas no reconocían."""
    salida = []
    vistos = {}  # clave de duplicado -> id de la primera aparición

    for i, fila in enumerate(filas, start=2):  # fila 2 = primera fila de datos en el CSV
        motivos = []
        f = {c: str(fila.get(c, "") or "").strip() for c in CAMPOS_ENTRADA}
        if not f["id"]:
            f["id"] = f"fila{i}"

        vacios = [c for c in OBLIGATORIOS if f[c] == ""]
        if vacios:
            motivos.append("campo vacío: " + ", ".join(vacios))

        # Fecha
        if f["fecha"] and parse_fecha(f["fecha"]) is None:
            motivos.append("fecha inválida")

        # Tipo
        tipo_norm = normalizar_tipo(f["tipo"])
        if f["tipo"] and not tipo_norm:
            motivos.append(f"tipo de comprobante desconocido: {f['tipo']}")
        es_nota_credito = tipo_norm.startswith("NC")

        # CUIT
        if f["cuit_emisor"]:
            ok, motivo = validar_cuit(f["cuit_emisor"])
            if not ok:
                motivos.append(motivo)

        # Importes
        importes = {}
        for campo in ("neto", "iva", "total"):
            try:
                importes[campo] = parse_importe(f[campo])
            except ValueError:
                importes[campo] = None
                if f[campo]:
                    motivos.append(f"{campo} no numérico")
        neto, iva, total = importes["neto"], importes["iva"], importes["total"]

        negativos = [c for c, v in importes.items() if v is not None and v < 0]
        if negativos and not es_nota_credito:
            motivos.append("importe negativo (" + ", ".join(negativos) + ") en un comprobante que no es nota de crédito")
        if es_nota_credito:
            # Una nota de crédito se registra con signo negativo (resta gasto).
            positivos = [c for c, v in importes.items() if v is not None and v > 0]
            if positivos:
                motivos.append("nota de crédito con importes positivos: confirmar el signo")

        # neto + IVA = total
        if neto is not None and iva is not None and total is not None:
            diferencia = (neto + iva - total).copy_abs()
            if diferencia > tolerancia:
                motivos.append(
                    f"neto + IVA ({fmt(neto + iva)}) no coincide con el total ({fmt(total)}); "
                    f"diferencia {fmt(diferencia)}"
                )

        # Duplicados
        if f["cuit_emisor"] and f["tipo"] and f["punto_venta"] and f["numero"]:
            clave = (
                re.sub(r"\D", "", f["cuit_emisor"]),
                tipo_norm or sin_tildes(f["tipo"]),
                normalizar_numero(f["punto_venta"]),
                normalizar_numero(f["numero"]),
            )
            if clave in vistos:
                motivos.append(f"duplicado de {vistos[clave]} (mismo CUIT emisor, tipo, punto de venta y número)")
            else:
                vistos[clave] = f["id"]

        # Categoría
        categoria = clasificar(f["descripcion"], f["razon_social"])
        asignada = str(fila.get("categoria", "") or "").strip()
        if respetar_categoria and asignada in CATEGORIAS_VALIDAS:
            categoria = asignada
        if categoria == "sin_clasificar" and f["descripcion"]:
            motivos.append("categoría no reconocida por las reglas: asignar manualmente")

        salida.append({
            **f,
            "neto": fmt(neto) if neto is not None else f["neto"],
            "iva": fmt(iva) if iva is not None else f["iva"],
            "total": fmt(total) if total is not None else f["total"],
            "tipo_normalizado": tipo_norm,
            "categoria": categoria,
            "estado": "a revisar" if motivos else "OK",
            "motivo": "; ".join(motivos),
            "archivo_origen": archivo_origen,
            "fila_origen": str(i),
            "estado_planilla": MARCA_BORRADOR,
        })
    return salida


def resumir(salida, archivo_origen: str, archivo_salida: str, tolerancia: Decimal):
    """Arma el resumen JSON. Los totales se suman con los importes con signo."""
    def suma(campo, solo_ok=False):
        s = Decimal("0")
        for r in salida:
            if solo_ok and r["estado"] != "OK":
                continue
            try:
                v = parse_importe(r[campo])
            except ValueError:
                v = None
            if v is not None:
                s += v
        return s

    por_categoria = {}
    for r in salida:
        c = por_categoria.setdefault(r["categoria"], {"cantidad": 0, "total": Decimal("0")})
        c["cantidad"] += 1
        try:
            v = parse_importe(r["total"])
        except ValueError:
            v = None
        if v is not None:
            c["total"] += v

    return {
        "archivo_origen": archivo_origen,
        "archivo_salida": archivo_salida,
        "estado_planilla": MARCA_BORRADOR,
        "tolerancia": fmt(tolerancia),
        "comprobantes": len(salida),
        "ok": sum(1 for r in salida if r["estado"] == "OK"),
        "a_revisar": sum(1 for r in salida if r["estado"] == "a revisar"),
        "total_lote": fmt(suma("total")),
        "total_ok": fmt(suma("total", solo_ok=True)),
        "por_categoria": {k: {"cantidad": v["cantidad"], "total": fmt(v["total"])}
                         for k, v in sorted(por_categoria.items())},
        "a_revisar_detalle": [
            {"id": r["id"], "fila_origen": r["fila_origen"], "motivo": r["motivo"]}
            for r in salida if r["estado"] == "a revisar"
        ],
        "siguiente_paso": "Mostrar el borrador a la persona y pedir aprobación antes de marcarlo como definitivo.",
    }


def escribir_csv(filas, ruta: Path):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS_SALIDA)
        w.writeheader()
        for r in filas:
            w.writerow({c: r.get(c, "") for c in CAMPOS_SALIDA})


def aprobar(borrador: Path, salida_dir: Path, tolerancia: Decimal = CENTAVO) -> Path:
    """Copia un borrador a una planilla definitiva. Solo debe ejecutarse después
    de que la persona aprobó el borrador de forma explícita. No borra el borrador.

    Antes de aprobar vuelve a correr todos los controles sobre las filas del
    borrador: la columna 'estado' sola no alcanza, porque el archivo se puede
    editar a mano (por la persona o por el agente)."""
    if not borrador.is_file():
        raise FileNotFoundError(f"No existe el borrador: {borrador}")
    if "_borrador" not in borrador.stem:
        raise ValueError("Solo se puede aprobar un archivo de borrador (nombre con '_borrador').")
    with borrador.open(encoding="utf-8-sig", newline="") as fh:
        filas = list(csv.DictReader(fh))
    pendientes = [r["id"] for r in filas if r.get("estado") != "OK"]
    if pendientes:
        raise ValueError(
            "El borrador tiene comprobantes 'a revisar' (" + ", ".join(pendientes) +
            "). Hay que corregirlos o que la persona decida qué hacer con ellos antes de aprobar."
        )
    recontrol = controlar(filas, borrador.name, tolerancia, respetar_categoria=True)
    no_pasan = [f"{r['id']}: {r['motivo']}" for r in recontrol if r["estado"] != "OK"]
    if no_pasan:
        raise ValueError(
            "El borrador dice OK pero no pasa el control de nuevo (" + " | ".join(no_pasan) +
            "). No se aprueba: volvé a correr el control sobre el lote corregido."
        )
    destino = salida_dir / (borrador.stem.replace("_borrador", "_final") + ".csv")
    if destino.exists():
        raise FileExistsError(f"Ya existe una planilla definitiva: {destino}")
    for r in filas:
        r["estado_planilla"] = MARCA_FINAL
    escribir_csv(filas, destino)
    return destino


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Controla un lote de comprobantes ficticios y genera una planilla en borrador.")
    p.add_argument("entrada", nargs="?", help="lote de entrada (.csv o .json)")
    p.add_argument("--salida", default=None,
                   help="carpeta donde escribir el borrador (por defecto: datos/salida junto al repo)")
    p.add_argument("--nombre", default=None,
                   help="nombre base del borrador (por defecto: nombre del archivo de entrada)")
    p.add_argument("--tolerancia", default="0.01",
                   help="diferencia máxima aceptada entre neto + IVA y total (por defecto 0.01)")
    p.add_argument("--aprobar", metavar="BORRADOR",
                   help="genera la planilla definitiva a partir de un borrador. "
                        "Usar SOLO después de la aprobación explícita de la persona.")
    args = p.parse_args(argv)

    raiz = Path(__file__).resolve().parent.parent
    salida_dir = Path(args.salida) if args.salida else raiz / "datos" / "salida"

    try:
        if args.aprobar:
            destino = aprobar(Path(args.aprobar), salida_dir, Decimal(args.tolerancia))
            print(json.dumps({"planilla_definitiva": str(destino), "estado_planilla": MARCA_FINAL},
                             ensure_ascii=False, indent=2))
            return 0

        if not args.entrada:
            p.error("falta el archivo de entrada (o usá --aprobar BORRADOR)")

        entrada = Path(args.entrada)
        tolerancia = Decimal(args.tolerancia)
        filas = leer_lote(entrada)
        if not filas:
            print(json.dumps({"error": "el lote está vacío", "archivo_origen": str(entrada)},
                             ensure_ascii=False, indent=2))
            return 2

        faltan = [c for c in CAMPOS_ENTRADA if c not in filas[0]]
        if faltan:
            print(json.dumps({"error": "faltan columnas en el archivo de entrada",
                              "columnas_faltantes": faltan,
                              "columnas_esperadas": CAMPOS_ENTRADA},
                             ensure_ascii=False, indent=2))
            return 2

        resultado = controlar(filas, entrada.name, tolerancia)
        base = args.nombre or entrada.stem
        destino = salida_dir / f"{base}_borrador.csv"
        if entrada.resolve() == destino.resolve():
            raise ValueError("La salida no puede pisar el archivo de entrada.")
        escribir_csv(resultado, destino)
        print(json.dumps(resumir(resultado, str(entrada), str(destino), tolerancia),
                         ensure_ascii=False, indent=2))
        return 0
    except (FileNotFoundError, FileExistsError, ValueError, json.JSONDecodeError) as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False, indent=2))
        return 1


if __name__ == "__main__":
    sys.exit(main())
