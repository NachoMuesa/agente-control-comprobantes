# ESTADO — seguimiento de tareas

Este archivo lo actualizan los agentes (y Ignacio) después de cada tarea. Las reglas y el detalle de cada tarea están en `AGENTS.md`.

**GitHub:** los agentes trabajan también en GitHub (https://github.com/NachoMuesa/agente-control-comprobantes), según `AGENTS.md` §8. Cada tarea de agente va en su propia rama (`tarea/<ID>-<descripción>`) y con su propio pull request. Anotá la rama en **Rama** y el enlace del pull request en **PR**, en el mismo PR. GitHub es la fuente de verdad: antes de empezar, sincronizá con `origin/main`.

**Estados posibles:** `pendiente` · `en curso` · `bloqueada (espera a Ignacio)` · `hecha`

**Regla:** marcá una tarea como `hecha` solo si se cumple su criterio de terminado. En "Evidencia" poné la salida real (por ejemplo, el resultado de las pruebas) o el archivo creado. No inventes resultados.

| ID | Tarea | Quién | Fecha objetivo | Estado | Rama | PR | Evidencia / notas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | Bajar el PDF oficial del TP y las guías de Moodle; comparar con la consigna | Ignacio | Mié 16/12 | hecha | — | — | PDF "Trabajo Práctico Integrador" conseguido el 16/12 (guardado fuera del repo). Diferencias con el plan: el modelo se conecta con la cuenta de ChatGPT, no con clave de API; el bot lo usan solo Ignacio y el equipo docente; el video suma el bloque "Cómo está armado" (45 s); la bitácora pide la propuesta aprobada con ajustes (parte 1), por qué no más autonomía (parte 2), qué se le pidió a Codex por iteración (parte 3), alucinaciones/privacidad/permisos/sesgos/supervisión y límites operativos (parte 5), y qué haría para un uso real (parte 6). Resuelto: trabajo individual, video como enlace. Abierto: si la bitácora se sube como archivo o enlace. Las guías del bot y de Zoom no se bajaron. |
| T02 | Revisar el plan y la bitácora contra el PDF oficial | Agente con aprobación de Ignacio | Mié 16/12 | hecha | tarea/T02-ajustes-pdf | https://github.com/NachoMuesa/agente-control-comprobantes/pull/5 | Ignacio aprobó los cambios el 16/12 y eligió usar su cuenta gratuita de ChatGPT. Ajustados: `AGENTS.md`, `plan_proyecto.md`, `README.md`, `agente/config_hermes_plantilla.md`, `bitacora/bitacora.md`, `pruebas/medicion_costo.md`, `video/guion_video.md`. Las partes que van con palabras de Ignacio quedaron como TODO (Ignacio). Pruebas: ver registro. |
| T03 | Pagar las cuotas 2 y 3 del curso | Ignacio | Esta semana (antes del cierre contable) | hecha | — | — | Ignacio confirmó el pago el 16/12. |
| T04 | Crear el lote corregido para P09 | Agente | Mié 16/12 | hecha | tarea/T04-lote-p09 | https://github.com/NachoMuesa/agente-control-comprobantes/pull/1 | Creado `datos/ficticios/comprobantes_lote1_corregido.csv` (C09: número 00000111→00000112; C10: total 26200.00→24200.00; C11: descripción→"Compra de insumos de librería para reunión"; C12: CUIT 30-99000014-7→30-99000014-6). Corrida con `--salida $TEMP\p09`: 12 ok, 0 a revisar. 19 pruebas unitarias OK. |
| T05 | Preparar la plantilla de configuración de Hermes (sin claves reales) | Agente | Mié 16/12 | hecha | `tarea/T05-plantilla-hermes` | [#3](https://github.com/NachoMuesa/agente-control-comprobantes/pull/3) | `agente/config_hermes_plantilla.md` creado; `git grep` sin secretos en `agente/`; 19 pruebas unitarias OK |
| T06 | Preparar la plantilla de medición de costo | Agente | Mié 16/12 | hecha | `tarea/T06-plantilla-medicion-costo` | https://github.com/NachoMuesa/agente-control-comprobantes/pull/2 | `pruebas/medicion_costo.md` creada con valores en `pendiente` y fórmula de `bitacora/bitacora.md` §5 |
| T07 | Crear el bot de Telegram con BotFather | Ignacio | Mié 16/12 | hecha | — | — | Bot creado por Ignacio el 18/12; token guardado solo en el perfil de Hermes, fuera del repo. |
| T08 | Conectar la cuenta de ChatGPT y configurar Hermes + Gateway | Ignacio | Mié 16/12 | hecha | `tarea/T08-cargar-agente-hermes` | https://github.com/NachoMuesa/agente-control-comprobantes/pull/6 | Perfil `curso-tp` con `openai-codex` y `gpt-6-luna`; Telegram restringido al ID de Ignacio; el Gateway conectó y el bot respondió "hola" el 18/12. Instrucciones cargadas como `SOUL.md` y skill `control-comprobantes` habilitada (`hermes skills list`). |
| T09 | Primera corrida de punta a punta desde Telegram | Ignacio | Jue 17/12 | hecha | — | — | 18/12: el bot respondió el lote 1 con los mismos números que la herramienta (P01). |
| T10 | Ejecutar P01–P09 con el agente real | Ignacio | Vie 18/12 | hecha | — | — | 18/12: P01–P09 corridos en Telegram; los 9 pasan. |
| T11 | Actualizar `pruebas/casos_de_prueba.md` con los resultados reales | Agente | Vie 18/12 | hecha | `tarea/T11-resultados-pruebas` | pendiente | Obtenido y veredicto de P01–P09 en `pruebas/casos_de_prueba.md` y resumen en la §4 de la bitácora. |
| T12 | Ajustar instrucciones o skill si alguna prueba falla | Agente con aprobación de Ignacio | Vie 18/12 | hecha | `tarea/T12-reglas-aprobacion` | https://github.com/NachoMuesa/agente-control-comprobantes/pull/8 | Ninguna prueba falló. Se adoptaron las dos reglas que Hermes agregó solo a la skill y se apagó su revisión automática. |
| T13 | Medir tokens con `/usage` y calcular el costo por uso | Ignacio mide; agente calcula | Vie 18/12 | hecha | `tarea/T13-costo` | pendiente | `/usage` de P09 (18/12): costo estimado USD 0,0035 por uso y USD 0,08 por mes con 22 usos (supuesto). Precios de la página oficial de OpenAI. |
| T14 | Borradores de las secciones de la bitácora que van con sus palabras | Agente | Sáb 19/12 | hecha | `tarea/T14-borradores-bitacora` | pendiente | Bloques `BORRADOR` en la bitácora: 3 opciones de decisión de diseño, 3 errores reales, iteraciones del 16/12 y 18/12 y límites observados. Siguen como TODO lo que solo puede decir Ignacio. |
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
| 16/12/2026 | T01, T03 | Se marcaron como hechas según lo informado por Ignacio (PDF conseguido; cuotas pagadas) | — |
| 16/12/2026 | T02 | Ajustes según el PDF oficial en `AGENTS.md`, `plan_proyecto.md`, `README.md`, `agente/config_hermes_plantilla.md`, `bitacora/bitacora.md`, `pruebas/medicion_costo.md` y `video/guion_video.md` | 19 pruebas unitarias OK; búsqueda de secretos: 0 coincidencias |
| 18/12/2026 | T07, T08 | Bot creado y conectado; instrucciones y skill cargadas en el perfil `curso-tp`; encabezado de Hermes en la skill y backticks sin escapar en `agente/` | El bot respondió "hola"; `hermes skills list` muestra la skill habilitada; 19 pruebas unitarias OK |
| 18/12/2026 | T12 | Hermes modificó la skill por su cuenta con su revisión automática ("Self-improvement review") después de P07/P08: agregó dos reglas sobre aprobación. Ignacio aprobó adoptarlas en el repo y apagar la revisión automática (`auxiliary.background_review.enabled: false` en el perfil `curso-tp`) | Skill del perfil y del repo iguales (diff sin diferencias) |
| 18/12/2026 | T09, T10, T11 | Corridas reales P01–P09 en Telegram; resultados cargados en `pruebas/casos_de_prueba.md` y en la bitácora | 9 de 9 pasan; números comparados con corridas directas de la herramienta |
| 18/12/2026 | T13 | Tokens de `/usage` y precios oficiales de `gpt-6-luna` cargados en `pruebas/medicion_costo.md` y en la bitácora | Costo por uso USD 0,0035 (estimado) |
| 18/12/2026 | T14 | Borradores en `bitacora/bitacora.md` con hechos de `ESTADO.md` y `pruebas/casos_de_prueba.md` | Cada bloque marcado `BORRADOR` |
| 19/12/2026 | fix | `herramientas/control_comprobantes.py`: `--aprobar` vuelve a correr todos los controles sobre el borrador antes de generar la definitiva (un borrador editado a mano a "OK" ya no se aprueba) y usa la misma `--tolerancia`; respeta una categoría de la lista cerrada asignada por la persona. 3 pruebas nuevas en `herramientas/test_control_comprobantes.py` | 22 pruebas unitarias OK; lote corregido (P09) se aprueba igual por CLI; borrador del lote 1 editado a "OK" se rechaza |
| 1/1/2027 | docs | Resumen en inglés en `README.md`; ruta de Hermes generalizada en `agente/instrucciones.md` y `agente/skills/control-comprobantes.md`; cantidad de pruebas actualizada en `pruebas/casos_de_prueba.md` | 22 pruebas unitarias OK |
