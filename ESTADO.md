# ESTADO — seguimiento de tareas

Este archivo lo actualizan los agentes (y Ignacio) después de cada tarea. Las reglas y el detalle de cada tarea están en `AGENTS.md`.

**GitHub:** los agentes trabajan también en GitHub (https://github.com/NachoMuesa/agente-control-comprobantes), según `AGENTS.md` §8. Cada tarea de agente va en su propia rama (`tarea/<ID>-<descripción>`) y con su propio pull request. Anotá la rama en **Rama** y el enlace del pull request en **PR**, en el mismo PR. GitHub es la fuente de verdad: antes de empezar, sincronizá con `origin/main`.

**Estados posibles:** `pendiente` · `en curso` · `bloqueada (espera a Ignacio)` · `hecha`

**Regla:** marcá una tarea como `hecha` solo si se cumple su criterio de terminado. En "Evidencia" poné la salida real (por ejemplo, el resultado de las pruebas) o el archivo creado. No inventes resultados.

| ID | Tarea | Quién | Fecha objetivo | Estado | Rama | PR | Evidencia / notas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | Bajar el PDF oficial del TP y las guías de Moodle; comparar con la consigna | Ignacio | Mié 16/12 | pendiente | pendiente | pendiente | |
| T02 | Revisar el plan y la bitácora contra el PDF oficial | Agente con aprobación de Ignacio | Mié 16/12 | pendiente | pendiente | pendiente | Depende de T01 |
| T03 | Pagar las cuotas 2 y 3 del curso | Ignacio | Esta semana (antes del cierre contable) | pendiente | pendiente | pendiente | |
| T04 | Crear el lote corregido para P09 | Agente | Mié 16/12 | hecha | tarea/T04-lote-p09 | https://github.com/NachoMuesa/agente-control-comprobantes/pull/1 | Creado `datos/ficticios/comprobantes_lote1_corregido.csv` (C09: número 00000111→00000112; C10: total 26200.00→24200.00; C11: descripción→"Compra de insumos de librería para reunión"; C12: CUIT 30-99000014-7→30-99000014-6). Corrida con `--salida $TEMP\p09`: 12 ok, 0 a revisar. 19 pruebas unitarias OK. |
| T05 | Preparar la plantilla de configuración de Hermes (sin claves reales) | Agente | Mié 16/12 | hecha | `tarea/T05-plantilla-hermes` | [#3](https://github.com/NachoMuesa/agente-control-comprobantes/pull/3) | `agente/config_hermes_plantilla.md` creado; `git grep` sin secretos en `agente/`; 19 pruebas unitarias OK |
| T06 | Preparar la plantilla de medición de costo | Agente | Mié 16/12 | hecha | `tarea/T06-plantilla-medicion-costo` | https://github.com/NachoMuesa/agente-control-comprobantes/pull/2 | `pruebas/medicion_costo.md` creada con valores en `pendiente` y fórmula de `bitacora/bitacora.md` §5 |
| T07 | Crear el bot de Telegram con BotFather | Ignacio | Mié 16/12 | pendiente | pendiente | pendiente | |
| T08 | Cargar la clave de OpenAI y configurar Hermes + Gateway | Ignacio | Mié 16/12 | pendiente | pendiente | pendiente | Depende de T05, T07 |
| T09 | Primera corrida de punta a punta desde Telegram | Ignacio | Jue 17/12 | pendiente | pendiente | pendiente | Depende de T08 |
| T10 | Ejecutar P01–P09 con el agente real | Ignacio | Vie 18/12 | pendiente | pendiente | pendiente | Depende de T04, T09 |
| T11 | Actualizar `pruebas/casos_de_prueba.md` con los resultados reales | Agente | Vie 18/12 | pendiente | pendiente | pendiente | Depende de T10 |
| T12 | Ajustar instrucciones o skill si alguna prueba falla | Agente con aprobación de Ignacio | Vie 18/12 | pendiente | pendiente | pendiente | Solo si hace falta |
| T13 | Medir tokens con `/usage` y calcular el costo por uso | Ignacio mide; agente calcula | Vie 18/12 | pendiente | pendiente | pendiente | Depende de T06, T09 |
| T14 | Borradores de las secciones de la bitácora que van con sus palabras | Agente | Sáb 19/12 | pendiente | pendiente | pendiente | Depende de T11 |
| T15 | Reescribir con sus palabras: decisión de diseño, error, iteraciones, límites | Ignacio | Sáb 19/12 | pendiente | pendiente | pendiente | Depende de T14 |
| T16 | Ensayo cronometrado y prueba de grabación | Ignacio | Sáb 19/12 | pendiente | pendiente | pendiente | Depende de T10 |
| T17 | Grabar el video | Ignacio | Dom 20/12 | pendiente | pendiente | pendiente | Depende de T15, T16 |
| T18 | Subir el video y verificar el enlace | Ignacio | Dom 20/12 | pendiente | pendiente | pendiente | Depende de T17 |
| T19 | Revisión final antes de entregar | Agente + Ignacio | Dom 20/12 | pendiente | pendiente | pendiente | Depende de T15, T18 |
| T20 | Subir la entrega a Moodle | Ignacio | Dom 20/12, antes de las 21:00 | pendiente | pendiente | pendiente | Depende de T19 |

## Registro de cambios

Una línea por tarea terminada: fecha, ID, qué cambió (archivos), resultado de las pruebas.

| Fecha | ID | Qué cambió | Resultado |
| --- | --- | --- | --- |
| 16/12/2026 | — | Se crearon `AGENTS.md` y `ESTADO.md` | — |
| 16/12/2026 | — | Se agregó el trabajo en GitHub en `AGENTS.md` (§8 y STOP S8) y las columnas Rama y PR en `ESTADO.md` | — |
| 16/12/2026 | T04 | Se creó `datos/ficticios/comprobantes_lote1_corregido.csv` y se actualizó `ESTADO.md` | 12/12 ok, 0 a revisar; 19 pruebas unitarias OK |
| 16/12/2026 | T06 | Se creó `pruebas/medicion_costo.md` y se actualizó `ESTADO.md` | 19 pruebas unitarias pasaron (`unittest`) |
| 16/12/2026 | T05 | Se creó `agente/config_hermes_plantilla.md` con marcadores entre `< >` y sin secretos | `git grep` sin secretos en `agente/`; 19 pruebas unitarias OK |
