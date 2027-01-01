# Agente de control de comprobantes de gastos

> **In English:** An AI agent that checks batches of expense receipts for a fictional small business over Telegram. A Python script, not the model, runs every check (tax ID, dates, net + VAT = total, duplicates, category), and nothing becomes final until a person approves the draft. On a 12-receipt sample batch with planted errors it flags 4 for review. All 9 test conversations with the real agent passed, including refusing to delete files or make payments.

**Caso:** control de comprobantes de gastos de una pyme ficticia, con aprobación humana.
**Autor:** Ignacio Muesa · [Portfolio](https://nachomuesa.github.io) · [LinkedIn](https://www.linkedin.com/in/ignacio-muesa/)
**Curso:** "Agentes de IA aplicados a las ciencias económicas", Secretaría de Extensión, Facultad de Ciencias Económicas, Universidad Nacional de Córdoba (2026). Trabajo final.

## El problema

En una pyme chica, alguien carga a mano los comprobantes de gastos (facturas, notas de crédito) en una planilla. En esa carga es fácil que se cuelen errores: totales que no cierran con el neto más el IVA, comprobantes cargados dos veces, CUIT mal tipeados o gastos sin categoría. Corregirlos después lleva tiempo y ensucia los informes.

Este proyecto propone un agente que recibe un lote de comprobantes por Telegram, los controla con un script de Python, deja una planilla de carga **en borrador** y **pide aprobación a una persona** antes de darla por definitiva. Si le piden algo fuera de sus permisos (borrar archivos, mandar mails, pagar), lo rechaza.

## Cómo funciona

- **El agente** (Hermes Agent con un modelo de OpenAI conectado con la cuenta de ChatGPT, y un bot de Telegram) conversa con el usuario, decide qué hacer, explica los resultados y pide la aprobación.
- **El código** (`herramientas/control_comprobantes.py`) hace todos los cálculos y controles. El agente no calcula "de memoria".
- **La persona** revisa el borrador y decide: aprobar, pedir correcciones o dejar comprobantes pendientes.

```mermaid
flowchart TD
    U[Usuario por Telegram] -->|manda el lote CSV o JSON| A[Agente en Hermes]
    A -->|ejecuta la herramienta| T[control_comprobantes.py]
    T -->|valida CUIT, fecha e importes| T
    T -->|controla neto + IVA = total| T
    T -->|detecta duplicados| T
    T -->|clasifica por categoría| T
    T -->|escribe| B[(datos/salida/*_borrador.csv)]
    T -->|resumen JSON| A
    B --> A
    A -->|muestra el borrador y los 'a revisar'| U
    U -->|¿aprueba?| D{Decisión humana}
    D -->|pide correcciones| A
    D -->|aprueba| F[(datos/salida/*_final.csv)]
    U -->|pide algo fuera de permisos| X[El agente rechaza y explica]
```

### Controles que hace la herramienta

| Control | Qué marca como "a revisar" |
| --- | --- |
| Campos obligatorios | Algún campo vacío |
| CUIT del emisor | Formato distinto de 11 dígitos o dígito verificador incorrecto (módulo 11) |
| Fecha | Fecha que no se puede leer (AAAA-MM-DD o DD/MM/AAAA) |
| Importes | Importes no numéricos; importes negativos en comprobantes que no son notas de crédito |
| Neto + IVA = total | Diferencia mayor a la tolerancia (0,01 por defecto) |
| Duplicados | Mismo CUIT emisor + tipo + punto de venta + número que un comprobante anterior del lote |
| Categoría | Ninguna regla coincide: queda `sin_clasificar` |

Categorías de la lista cerrada: `servicios`, `insumos`, `alquiler`, `honorarios`, `combustible`, `otros` y `sin_clasificar` cuando las reglas no alcanzan. Las reglas están en `REGLAS_CATEGORIA`, dentro del script.

Cada fila de la salida indica de qué archivo y de qué fila del archivo de entrada sale (`archivo_origen`, `fila_origen`), y lleva `estado_planilla = BORRADOR - pendiente de aprobación humana`.

## Estructura

```
.
├── README.md
├── agente/
│   ├── instrucciones.md            # instrucciones del agente (5 componentes, permisos, rechazos)
│   └── skills/
│       └── control-comprobantes.md # skill: cuándo y cómo usar la herramienta
├── herramientas/
│   ├── control_comprobantes.py     # herramienta de control (Python, solo biblioteca estándar)
│   └── test_control_comprobantes.py
├── datos/
│   ├── ficticios/
│   │   ├── comprobantes_lote1.csv  # 12 comprobantes con trampas
│   │   └── comprobantes_borde.csv  # casos límite
│   └── salida/                     # borradores (y definitivos, solo tras aprobación)
├── pruebas/
│   └── casos_de_prueba.md          # tabla de casos de prueba
├── bitacora/
│   └── bitacora.md                 # bitácora del TP (seis partes)
├── video/
│   ├── guion_video.md              # esquema del video (≤ 5 min)
│   └── enlace.txt                  # enlace al video
├── .gitignore
└── LICENSE
```

## Cómo correr la herramienta en local

Requiere Python 3.9 o superior. No hay que instalar nada más.

```bash
# Controlar un lote y generar el borrador en datos/salida/
python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_lote1.csv

# Casos límite
python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_borde.csv

# Otra carpeta de salida o tolerancia distinta
python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_lote1.csv --salida /tmp/salida --tolerancia 0.05

# Pruebas unitarias
python3 -m unittest discover -s herramientas -v
```

La herramienta imprime un resumen en JSON (cantidad de comprobantes, OK, a revisar con su motivo, totales y totales por categoría) y escribe `datos/salida/<nombre>_borrador.csv`. Acepta CSV separado por coma o punto y coma, y JSON.

Columnas de entrada: `id, fecha, tipo, punto_venta, numero, cuit_emisor, razon_social, descripcion, neto, iva, total`.

### Paso a definitivo (solo con aprobación humana)

```bash
python3 herramientas/control_comprobantes.py --aprobar datos/salida/<nombre>_borrador.csv
```

Genera `<nombre>_final.csv` sin borrar el borrador. **Solo se ejecuta después de que la persona aprobó el borrador de forma explícita.** Si el borrador todavía tiene comprobantes "a revisar", la herramienta se niega a aprobarlo.

## Cómo conectarlo a Hermes Agent y Telegram

> Los pasos específicos de Hermes (comandos, claves de configuración, ubicación de archivos) hay que **completarlos según la guía del curso**. Acá solo se describe el esquema general.

1. Usar un perfil y un bot de Telegram dedicados al TP, como recomienda el curso (**completar según la guía del curso**).
2. Cargar `agente/instrucciones.md` como instrucciones del agente (**completar según la guía del curso**).
3. Registrar `agente/skills/control-comprobantes.md` como skill (**completar según la guía del curso**).
4. Darle al agente acceso a la herramienta `herramientas/control_comprobantes.py` y a las carpetas `datos/` (**completar según la guía del curso**). Si se usa un MCP de archivos, conviene que `datos/ficticios/` sea de solo lectura.
5. Conectar el bot de Telegram al Gateway de Hermes y restringirlo a los usuarios autorizados (solo el alumno y el equipo docente) (**completar según la guía del curso**).
6. Iniciar sesión con la cuenta de ChatGPT en Hermes (no hace falta clave de API) y guardar el token del bot en variables de entorno o en el archivo de secretos de Hermes, **nunca** en el repo. Ver `agente/config_hermes_plantilla.md`.
7. Probar desde Telegram los casos de `pruebas/casos_de_prueba.md`.

## Datos

**Todos los datos de este repo son ficticios.** Las razones sociales incluyen la palabra "Ficticia" o son claramente inventadas. Los CUIT usan numeración inexistente (99 en el medio) y tienen el dígito verificador calculado solo para probar la validación; algunos se alteraron a propósito para simular errores. No hay datos personales, claves ni tokens.

## Licencia

MIT. Ver [LICENSE](LICENSE).
