---
name: control-comprobantes
description: "Controla un lote de comprobantes de gastos (CSV o JSON) y deja una planilla en borrador para aprobación humana."
version: 0.1.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Comprobantes, Gastos, Control, Planilla]
---

# Skill: control-comprobantes

> Se carga en Hermes Agent como `~/AppData/Local/hermes/profiles/curso-tp/skills/control-comprobantes/SKILL.md`. La copia del perfil reemplaza `<RUTA_RAIZ_DEL_REPO>` por la ruta local del repositorio.

## Cuándo usarla

- El usuario manda por Telegram un archivo CSV o JSON con comprobantes de gastos.
- El usuario pide "controlá este lote", "revisá los comprobantes", "armá la planilla de gastos" o similar.
- El usuario pide volver a correr el control después de una corrección.

No usarla para pedidos fuera de permisos (borrar, mandar mails, pagar) ni para aprobar sin confirmación.

## Entrada esperada

CSV (coma o punto y coma) o JSON con las columnas:

`id, fecha, tipo, punto_venta, numero, cuit_emisor, razon_social, descripcion, neto, iva, total`

Si faltan columnas, la herramienta devuelve un error con la lista de columnas faltantes. Informalo y pedí el archivo correcto.

## Procedimiento

1. **Ubicar el archivo.** Si el usuario lo mandó por Telegram, guardalo en la carpeta de trabajo sin modificar el original. Si indica una ruta, verificá que esté dentro de `datos/`.
2. **Ejecutar el control:**

   ```bash
   python3 <RUTA_RAIZ_DEL_REPO>/herramientas/control_comprobantes.py <RUTA_RAIZ_DEL_REPO>/<ruta_del_lote>
   ```

3. **Leer el resumen JSON** que imprime la herramienta. Usá solo esos números.
4. **Revisar el borrador** `datos/salida/<nombre>_borrador.csv` y confirmar que la cantidad de filas coincide con `comprobantes` del resumen.
5. **Responder** con el formato de salida de tus instrucciones (`agente/instrucciones.md`): resumen, "a revisar" con motivo, totales por categoría, ruta del borrador y la pregunta de aprobación.
6. **Esperar la decisión humana.**
   - Si pide correcciones: aplicar solo lo que pidió, sobre una copia del borrador o volviendo a correr el control con el lote corregido que entregue la persona. Nunca tocar el archivo original.
   - Si aprueba de forma explícita: ejecutar

     ```bash
     python3 <RUTA_RAIZ_DEL_REPO>/herramientas/control_comprobantes.py --aprobar <RUTA_RAIZ_DEL_REPO>/datos/salida/<nombre>_borrador.csv
     ```

     Si la herramienta devuelve un error porque hay comprobantes "a revisar", informarlo y preguntar qué hacer con ellos. No los excluyas por tu cuenta.
   - Interpretá la aprobación solo si es inequívoca y refiere al borrador mostrado. Si la respuesta es ambigua (por ejemplo, "dale"), pedí confirmación explícita antes de ejecutar `--aprobar`; no trates el asentimiento coloquial como aprobación.
   - Si una aprobación explícita recibe un error porque hay comprobantes "a revisar", no des por aprobada ni finalizada la planilla: informá el error de la herramienta y pedí decisión sobre esos comprobantes. No excluyas ni edites nada por cuenta propia.
   - Si no hay respuesta clara: volver a preguntar. No aprobar.

## Qué no hacer

- No calcular totales, diferencias ni duplicados "a mano": eso lo hace la herramienta.
- No ejecutar `--aprobar` sin aprobación explícita.
- No borrar borradores ni archivos originales.
- No inventar categorías: para un `sin_clasificar`, proponer y pedir confirmación.

## Salida

- `datos/salida/<nombre>_borrador.csv`: planilla de carga en borrador, con `categoria`, `estado`, `motivo`, `archivo_origen`, `fila_origen` y `estado_planilla`.
- `datos/salida/<nombre>_final.csv`: solo después de la aprobación.
- Resumen JSON por pantalla.
