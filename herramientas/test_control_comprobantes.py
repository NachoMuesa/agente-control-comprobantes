"""Pruebas unitarias de herramientas/control_comprobantes.py (solo biblioteca estándar).

Ejecutar desde la raíz del repo:
    python3 -m unittest discover -s herramientas -v
"""

import csv
import json
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import control_comprobantes as cc  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
LOTE1 = RAIZ / "datos" / "ficticios" / "comprobantes_lote1.csv"
BORDE = RAIZ / "datos" / "ficticios" / "comprobantes_borde.csv"

BASE = {
    "id": "T01", "fecha": "2026-11-02", "tipo": "Factura A", "punto_venta": "0001",
    "numero": "00000001", "cuit_emisor": "30-99000001-4", "razon_social": "Proveedor Ficticio SRL",
    "descripcion": "Resmas de papel", "neto": "100.00", "iva": "21.00", "total": "121.00",
}


def fila(**cambios):
    f = dict(BASE)
    f.update(cambios)
    return f


class TestCuit(unittest.TestCase):
    def test_cuit_valido_con_y_sin_guiones(self):
        self.assertTrue(cc.validar_cuit("30-99000001-4")[0])
        self.assertTrue(cc.validar_cuit("30990000014")[0])

    def test_cuit_digito_incorrecto(self):
        ok, motivo = cc.validar_cuit("30-99000014-7")
        self.assertFalse(ok)
        self.assertIn("dígito verificador", motivo)

    def test_cuit_formato_invalido(self):
        self.assertFalse(cc.validar_cuit("1234")[0])


class TestControles(unittest.TestCase):
    def test_comprobante_ok(self):
        r = cc.controlar([fila()], "prueba.csv")[0]
        self.assertEqual(r["estado"], "OK")
        self.assertEqual(r["categoria"], "insumos")
        self.assertEqual(r["motivo"], "")

    def test_iva_no_coincide(self):
        r = cc.controlar([fila(total="131.00")], "prueba.csv")[0]
        self.assertEqual(r["estado"], "a revisar")
        self.assertIn("no coincide con el total", r["motivo"])

    def test_tolerancia_de_un_centavo(self):
        r = cc.controlar([fila(total="121.01")], "prueba.csv")[0]
        self.assertEqual(r["estado"], "OK")

    def test_duplicado(self):
        res = cc.controlar([fila(id="A"), fila(id="B", numero="1")], "prueba.csv")
        self.assertEqual(res[0]["estado"], "OK")
        self.assertEqual(res[1]["estado"], "a revisar")
        self.assertIn("duplicado de A", res[1]["motivo"])

    def test_cuit_invalido(self):
        r = cc.controlar([fila(cuit_emisor="30-99000001-5")], "prueba.csv")[0]
        self.assertEqual(r["estado"], "a revisar")
        self.assertIn("CUIT", r["motivo"])

    def test_categoria_desconocida(self):
        r = cc.controlar([fila(descripcion="Compra de golosinas", razon_social="Kiosco Ficticio")], "prueba.csv")[0]
        self.assertEqual(r["categoria"], "sin_clasificar")
        self.assertEqual(r["estado"], "a revisar")
        self.assertIn("categoría no reconocida", r["motivo"])

    def test_campo_vacio(self):
        r = cc.controlar([fila(descripcion="")], "prueba.csv")[0]
        self.assertIn("campo vacío: descripcion", r["motivo"])

    def test_negativo_en_factura(self):
        r = cc.controlar([fila(neto="-100.00", iva="-21.00", total="-121.00")], "prueba.csv")[0]
        self.assertIn("importe negativo", r["motivo"])

    def test_nota_de_credito_negativa_es_valida(self):
        r = cc.controlar([fila(tipo="Nota de crédito A", neto="-100.00", iva="-21.00", total="-121.00")],
                         "prueba.csv")[0]
        self.assertEqual(r["estado"], "OK")

    def test_formato_argentino_de_importes(self):
        self.assertEqual(cc.parse_importe("1.234,50"), Decimal("1234.50"))
        self.assertEqual(cc.parse_importe("$ 12.000,00"), Decimal("12000.00"))


class TestLotesFicticios(unittest.TestCase):
    def test_lote1(self):
        res = cc.controlar(cc.leer_lote(LOTE1), LOTE1.name)
        self.assertEqual(len(res), 12)
        por_id = {r["id"]: r for r in res}
        self.assertEqual(por_id["C01"]["estado"], "OK")
        self.assertIn("duplicado de C06", por_id["C09"]["motivo"])
        self.assertIn("diferencia 2000.00", por_id["C10"]["motivo"])
        self.assertEqual(por_id["C11"]["categoria"], "sin_clasificar")
        self.assertIn("dígito verificador", por_id["C12"]["motivo"])
        self.assertEqual(sum(r["estado"] == "a revisar" for r in res), 4)

    def test_borde(self):
        res = cc.controlar(cc.leer_lote(BORDE), BORDE.name)
        por_id = {r["id"]: r for r in res}
        self.assertIn("campo vacío", por_id["B01"]["motivo"])
        self.assertIn("importe negativo", por_id["B02"]["motivo"])
        self.assertEqual(por_id["B03"]["estado"], "OK")  # nota de crédito con signo negativo
        self.assertIn("cuit_emisor", por_id["B04"]["motivo"])
        self.assertIn("no numérico", por_id["B05"]["motivo"])


class TestCLI(unittest.TestCase):
    def test_genera_borrador_y_no_toca_la_entrada(self):
        antes = LOTE1.read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            rc = cc.main([str(LOTE1), "--salida", tmp])
            self.assertEqual(rc, 0)
            borrador = Path(tmp) / "comprobantes_lote1_borrador.csv"
            self.assertTrue(borrador.exists())
            with borrador.open(encoding="utf-8") as fh:
                filas = list(csv.DictReader(fh))
            self.assertEqual(len(filas), 12)
            self.assertTrue(all(f["estado_planilla"].startswith("BORRADOR") for f in filas))
            self.assertFalse(list(Path(tmp).glob("*_final.csv")))
        self.assertEqual(LOTE1.read_bytes(), antes)

    def test_entrada_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            entrada = Path(tmp) / "lote.json"
            entrada.write_text(json.dumps([fila()]), encoding="utf-8")
            self.assertEqual(cc.main([str(entrada), "--salida", tmp]), 0)
            self.assertTrue((Path(tmp) / "lote_borrador.csv").exists())

    def test_aprobar_rechaza_borrador_con_pendientes(self):
        with tempfile.TemporaryDirectory() as tmp:
            cc.main([str(LOTE1), "--salida", tmp])
            rc = cc.main(["--aprobar", str(Path(tmp) / "comprobantes_lote1_borrador.csv"), "--salida", tmp])
            self.assertEqual(rc, 1)
            self.assertFalse(list(Path(tmp).glob("*_final.csv")))

    def test_aprobar_borrador_sin_pendientes(self):
        with tempfile.TemporaryDirectory() as tmp:
            borrador = Path(tmp) / "limpio_borrador.csv"
            cc.escribir_csv(cc.controlar([fila()], "prueba.csv"), borrador)
            self.assertEqual(cc.main(["--aprobar", str(borrador), "--salida", tmp]), 0)
            final = Path(tmp) / "limpio_final.csv"
            self.assertTrue(final.exists())
            with final.open(encoding="utf-8") as fh:
                self.assertEqual(list(csv.DictReader(fh))[0]["estado_planilla"], "FINAL - aprobado")
            self.assertTrue(borrador.exists())  # el borrador no se borra

    def test_aprobar_rechaza_borrador_editado_a_mano(self):
        # Alguien cambia "a revisar" por "OK" en el borrador: los totales siguen mal.
        with tempfile.TemporaryDirectory() as tmp:
            cc.main([str(LOTE1), "--salida", tmp])
            original = Path(tmp) / "comprobantes_lote1_borrador.csv"
            with original.open(encoding="utf-8") as fh:
                filas = list(csv.DictReader(fh))
            for f in filas:
                f["estado"], f["motivo"] = "OK", ""
            editado = Path(tmp) / "editado_borrador.csv"
            cc.escribir_csv(filas, editado)
            with self.assertRaises(ValueError) as ctx:
                cc.aprobar(editado, Path(tmp))
            self.assertIn("C10", str(ctx.exception))
            self.assertFalse((Path(tmp) / "editado_final.csv").exists())

    def test_aprobar_respeta_categoria_asignada_por_la_persona(self):
        with tempfile.TemporaryDirectory() as tmp:
            filas = cc.controlar([fila(descripcion="Compra de golosinas",
                                       razon_social="Kiosco Ficticio")], "prueba.csv")
            filas[0].update(categoria="otros", estado="OK", motivo="")
            borrador = Path(tmp) / "categoria_borrador.csv"
            cc.escribir_csv(filas, borrador)
            destino = cc.aprobar(borrador, Path(tmp))
            with destino.open(encoding="utf-8") as fh:
                self.assertEqual(list(csv.DictReader(fh))[0]["categoria"], "otros")

    def test_aprobar_no_acepta_sin_clasificar_editado_a_ok(self):
        with tempfile.TemporaryDirectory() as tmp:
            filas = cc.controlar([fila(descripcion="Compra de golosinas",
                                       razon_social="Kiosco Ficticio")], "prueba.csv")
            filas[0].update(estado="OK", motivo="")  # sigue sin_clasificar
            borrador = Path(tmp) / "sincat_borrador.csv"
            cc.escribir_csv(filas, borrador)
            with self.assertRaises(ValueError):
                cc.aprobar(borrador, Path(tmp))


if __name__ == "__main__":
    unittest.main()
