# AGENTS.md — Instrucciones para agentes (Codex, Hermes u otros)

Versión ejecutable del plan del trabajo final. El plan completo, con cronograma y riesgos, está en `plan_proyecto.md`. El avance se registra en `ESTADO.md`.

## 1. Contexto

- **Trabajo final** del curso "Agentes de IA aplicados a las ciencias económicas" (Secretaría de Extensión, FCE-UNC). **Alumno:** Ignacio Muesa.
- **Caso:** agente que controla los comprobantes de gastos de una pyme ficticia, con aprobación humana. Stack: Hermes Agent, Codex, modelo de OpenAI conectado con la cuenta gratuita de ChatGPT de Ignacio (sin clave de API) y bot de Telegram (Gateway de Hermes).
- **Entrega:** bitácora (6 partes) + video (máximo 5 minutos), el domingo **20/12/2026 a las 23:59 (hora de Argentina)**, en Moodle: https://extension.eco.aulavirtual.unc.edu.ar/mod/assign/view.php?id=17222
- **Fuente de requisitos:** el PDF oficial del TP ("Trabajo Práctico Integrador", conseguido el 16/12/2026 en T01). Ignacio lo guarda fuera del repo, porque el repo es público. Ante cualquier diferencia, ese PDF manda.
- **Confirmado por el PDF:** el trabajo es individual; el video se entrega como enlace (YouTube no listado o Drive con acceso para el equipo docente); los enlaces de la bitácora y del video se tienen que abrir con la cuenta del equipo docente; el bot lo usan solo Ignacio y el equipo docente.
- **Desconocido, a verificar en el buzón de Moodle:** cómo se carga la bitácora (archivo o enlace).

## 2. Mapa del repo

```
AGENTS.md                           # este archivo
ESTADO.md                           # checklist de tareas y registro de cambios
plan_proyecto.md                    # plan completo
README.md                           # descripción, cómo correr la herramienta
agente/instrucciones.md             # instrucciones del agente (5 componentes, permisos, rechazos)
agente/skills/control-comprobantes.md
herramientas/control_comprobantes.py       # herramienta de control (solo biblioteca estándar)
herramientas/test_control_comprobantes.py  # pruebas unitarias
datos/ficticios/                    # lotes ficticios de entrada
datos/salida/                       # borradores (y definitivos, solo tras aprobación)
pruebas/casos_de_prueba.md          # tabla de casos: H01–H03 (herramienta), P01–P09 (agente en Telegram)
bitacora/bitacora.md                # bitácora del TP
video/guion_video.md                # esquema del video
video/enlace.txt                    # enlace al video (PENDIENTE)
.gitignore
```

## 3. Convenciones

- **Solo datos ficticios o públicos.** Nada de datos personales reales.
- **Nunca** escribas claves, tokens ni contraseñas en archivos del repo. Nunca crees, leas ni subas `.env`. Si ves un secreto en algún archivo, no lo copies: avisale a Ignacio.
- **Documentación y mensajes en español** (rioplatense).
- **Las pruebas tienen que seguir pasando.** Después de cualquier cambio en `herramientas/`, corré:
  ```bash
  python3 -m unittest discover -s herramientas -v
  ```
  Al 15/12/2026: 19 pruebas, todas pasan.
- Correr la herramienta sobre un lote:
  ```bash
  python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_lote1.csv
  ```
- **No ejecutes `--aprobar`** salvo en una prueba controlada pedida por Ignacio: representa una aprobación humana.
- **No modifiques los archivos originales** de `datos/ficticios/`. Los archivos nuevos van con nombres nuevos.
- **Trabajá también en GitHub** (ramas de tarea, commits y pull requests) siguiendo la sección 8, "Trabajo en GitHub".

## 4. Reglas de trabajo para agentes

1. **Una tarea por vez.** Tomá la primera tarea pendiente de `ESTADO.md` que sea tuya ("Agente" o "Agente con aprobación de Ignacio") y cuyas dependencias estén hechas.
2. **Antes de empezar**, leé los archivos que la tarea indica en "Lee".
3. **Al terminar**, actualizá `ESTADO.md`: estado, evidencia, rama, enlace al PR y una línea en el registro de cambios.
4. **Informá qué cambió:** archivos creados o modificados, comandos corridos y su resultado real.
5. **Nunca inventes resultados.** Los resultados de pruebas salen solo de corridas reales. Los resultados del agente en Telegram salen solo de lo que Ignacio registre (respuestas, capturas). Si falta un dato, dejalo como `pendiente`.
6. **No escribas en nombre de Ignacio** lo que tiene que ir con sus palabras. Podés preparar borradores, siempre marcados `BORRADOR`.
7. Si llegás a un **punto de STOP**, frená y preguntale a Ignacio. No sigas por tu cuenta.
8. **Trabajá en GitHub** según la sección 8: una rama y un pull request por tarea.

## 5. Puntos de STOP obligatorios

El agente **se detiene y le pregunta a Ignacio** antes de:

| # | STOP | Tareas relacionadas |
| --- | --- | --- |
| S1 | Iniciar sesión con la **cuenta de ChatGPT** de Ignacio, usar, pedir, crear o cargar una **clave de la API de OpenAI**, y cualquier acción que implique **gasto** (créditos, suscripciones como ChatGPT Plus) | T08, T13 |
| S2 | **Crear el bot de Telegram en BotFather** o manejar su token | T07 |
| S3 | **Correr el agente en vivo** (Hermes + Telegram), o arrancar o reiniciar el Gateway | T09, T10, T16 |
| S4 | Escribir o dar por final cualquier texto que va **con sus palabras**: decisión de diseño, error real, iteraciones, límites | T14, T15 |
| S5 | **Grabar el video** | T16, T17 |
| S6 | **Subir cualquier cosa a Moodle** | T01 (lo hace Ignacio), T20 |
| S7 | **Pagos** (cuotas del curso o cualquier otro) | T03 |
| S8 | **Mergear a `main`**, hacer **push directo a `main`**, **force-push** o reescribir el historial, **borrar ramas** o **cambiar la configuración del repo**: requieren la aprobación de Ignacio. Subir ramas de tarea y abrir pull requests está permitido sin preguntar (sección 8) | Todas |
| S9 | Aplicar cambios en `agente/instrucciones.md` o en la skill a partir de pruebas fallidas | T12 (requiere aprobación) |

## 6. Tareas

Formato de cada tarea: objetivo · quién · depende de · lee · produce · criterio de terminado · fecha objetivo.

---

### T01 — Bajar el PDF oficial del TP y las guías de Moodle
- **Objetivo:** conseguir el PDF del TP, las instrucciones del buzón final, la guía del bot y la guía de Zoom para grabar; comparar con el plan.
- **Quién:** Ignacio (requiere entrar a Moodle con su cuenta). **STOP S6.**
- **Depende de:** —
- **Lee:** `plan_proyecto.md`
- **Produce:** los archivos descargados, guardados donde Ignacio indique (fuera del repo público si tienen datos personales), y una nota con las diferencias respecto del plan.
- **Criterio de terminado:** el PDF está disponible y hay una lista de diferencias (o "sin diferencias"). Quedan resueltos o siguen abiertos los desconocidos: individual/grupal y formato de carga.
- **Fecha objetivo:** miércoles 16/12

### T02 — Revisar el plan y la bitácora contra el PDF oficial
- **Objetivo:** ajustar requisitos, checklist y bitácora si el PDF pide algo distinto.
- **Quién:** agente con aprobación de Ignacio (propone los cambios; los aplica cuando Ignacio los aprueba).
- **Depende de:** T01
- **Lee:** el PDF oficial, `plan_proyecto.md`, `bitacora/bitacora.md`, `pruebas/casos_de_prueba.md`
- **Produce:** lista de cambios propuestos; después de la aprobación, los archivos ajustados.
- **Criterio de terminado:** cada requisito del PDF está mapeado a una sección de la bitácora o del video, y las pruebas unitarias siguen pasando.
- **Fecha objetivo:** miércoles 16/12

### T03 — Pagar las cuotas 2 y 3 del curso
- **Objetivo:** pagar las cuotas antes del cierre del área contable (cierra la semana siguiente y vuelve en febrero).
- **Quién:** Ignacio. **STOP S7.** El agente no paga ni prepara pagos.
- **Depende de:** —
- **Lee:** —
- **Produce:** —
- **Criterio de terminado:** Ignacio confirma que pagó.
- **Fecha objetivo:** esta semana

### T04 — Crear el lote corregido para P09
- **Objetivo:** armar un lote ficticio corregido, sin comprobantes "a revisar", para el caso P09 (aprobación con lote corregido).
- **Quién:** agente
- **Depende de:** —
- **Lee:** `datos/ficticios/comprobantes_lote1.csv`, `datos/salida/comprobantes_lote1_borrador.csv`, `pruebas/casos_de_prueba.md` (fila P09), `herramientas/control_comprobantes.py`
- **Produce:** `datos/ficticios/comprobantes_lote1_corregido.csv`, con las mismas columnas que `comprobantes_lote1.csv`. Partí del lote 1 y corregí los problemas que marcó la herramienta (C09 duplicado, C10 neto + IVA distinto del total, C11 categoría no reconocida, C12 CUIT con dígito verificador incorrecto). Usá solo datos ficticios. **No modifiques** `comprobantes_lote1.csv`. Anotá en un comentario de `ESTADO.md` o en el registro qué cambiaste en cada fila.
- **Criterio de terminado:** `python3 herramientas/control_comprobantes.py datos/ficticios/comprobantes_lote1_corregido.csv --salida /tmp/p09` termina con **0 comprobantes "a revisar"**, y `git diff --stat datos/ficticios/comprobantes_lote1.csv` no muestra cambios.
- **Fecha objetivo:** miércoles 16/12

### T05 — Plantilla de configuración de Hermes
- **Objetivo:** dejar lista una plantilla con los pasos y la configuración de Hermes para el TP, **solo con marcadores**, sin claves reales.
- **Quién:** agente
- **Depende de:** — (si T01 ya trajo la guía del bot, usala)
- **Lee:** `README.md` (sección "Cómo conectarlo a Hermes Agent y Telegram"), `plan_proyecto.md` §5, `agente/instrucciones.md`, `agente/skills/control-comprobantes.md`
- **Produce:** `agente/config_hermes_plantilla.md` con: perfil dedicado (por ejemplo `curso-tp`), proveedor `openai-codex` con inicio de sesión de la cuenta de ChatGPT (sin clave de API; ajuste de T02), modelo (`<MODELO_OPENAI_A_ELEGIR>`), token del bot (`<TELEGRAM_BOT_TOKEN>`, en el archivo de secretos de Hermes o en una variable de entorno, nunca en el repo), usuarios autorizados de Telegram (`<ID_TELEGRAM_IGNACIO>`, `<ID_TELEGRAM_DOCENTES>`), dónde cargar las instrucciones y la skill, carpeta de trabajo = raíz del repo. Marcá como "confirmar con la guía del curso" los nombres de comandos o archivos de Hermes que no estén verificados.
- **Criterio de terminado:** el archivo existe, todos los valores sensibles son marcadores entre `< >`, y una búsqueda como `grep -rE "sk-[A-Za-z0-9]|[0-9]{8,10}:[A-Za-z0-9_-]{30,}" agente/` no encuentra nada.
- **Fecha objetivo:** miércoles 16/12

### T06 — Plantilla de medición de costo
- **Objetivo:** preparar la tabla para registrar tokens y calcular el costo por uso.
- **Quién:** agente
- **Depende de:** —
- **Lee:** `bitacora/bitacora.md` §5 ("Costo por uso")
- **Produce:** `pruebas/medicion_costo.md` con una tabla por corrida (fecha, caso, modelo, tokens de entrada, tokens de entrada en caché, tokens de salida, según `/usage`), los precios oficiales por millón de tokens con su fuente y fecha de consulta, la fórmula de la bitácora, el costo por uso y el costo mensual estimado (con el supuesto de usos por mes declarado). Todos los valores en `pendiente`.
- **Criterio de terminado:** el archivo existe, tiene la fórmula y ningún valor inventado.
- **Fecha objetivo:** miércoles 16/12

### T07 — Crear el bot de Telegram con BotFather
- **Objetivo:** tener un bot dedicado al TP.
- **Quién:** Ignacio. **STOP S2.**
- **Depende de:** —
- **Lee:** `plan_proyecto.md` §5.1
- **Produce:** el bot; el token guardado fuera del repo.
- **Criterio de terminado:** el bot existe en Telegram.
- **Fecha objetivo:** miércoles 16/12

### T08 — Conectar la cuenta de ChatGPT y configurar Hermes + Gateway
- **Objetivo:** Hermes funcionando con el perfil del TP, las instrucciones, la skill, la herramienta y el bot conectado.
- **Quién:** Ignacio. **STOP S1 y S3.** El agente puede guiarlo paso a paso con T05, pero no inicia sesión, no carga claves ni arranca el Gateway.
- **Depende de:** T05, T07
- **Lee:** `agente/config_hermes_plantilla.md`
- **Produce:** configuración en la máquina de Ignacio (fuera del repo).
- **Criterio de terminado:** el bot responde un "hola" en Telegram.
- **Fecha objetivo:** miércoles 16/12

### T09 — Primera corrida de punta a punta desde Telegram
- **Objetivo:** mandar `comprobantes_lote1.csv` al bot y ver la respuesta.
- **Quién:** Ignacio. **STOP S3.**
- **Depende de:** T08
- **Lee:** `pruebas/casos_de_prueba.md` (P01)
- **Produce:** registro de lo que respondió el agente (texto o capturas) y lo que falló.
- **Criterio de terminado:** hay un registro real de la corrida.
- **Fecha objetivo:** jueves 17/12. **Punto de control:** si el jueves a la noche el bot no responde, avisar a Ignacio para achicar la demo.

### T10 — Ejecutar P01–P09 con el agente real
- **Objetivo:** correr los casos del agente en Telegram, en el orden de `plan_proyecto.md` §6.
- **Quién:** Ignacio. **STOP S3.**
- **Depende de:** T04, T09
- **Lee:** `pruebas/casos_de_prueba.md`, `plan_proyecto.md` §6
- **Produce:** para cada caso, la respuesta obtenida y capturas; lista de fallas.
- **Criterio de terminado:** P01–P09 tienen un resultado real registrado (pase o no pase).
- **Fecha objetivo:** viernes 18/12

### T11 — Actualizar `pruebas/casos_de_prueba.md` con los resultados reales
- **Objetivo:** completar "obtenido" y "veredicto" de P01–P09.
- **Quién:** agente
- **Depende de:** T10
- **Lee:** `pruebas/casos_de_prueba.md` y los registros o capturas de T10
- **Produce:** `pruebas/casos_de_prueba.md` actualizado, y el resumen de la §4 de `bitacora/bitacora.md` si corresponde.
- **Criterio de terminado:** cada P0x tiene "obtenido" y "veredicto" tomados del registro real; si falta el registro de un caso, queda `pendiente`.
- **Fecha objetivo:** viernes 18/12

### T12 — Ajustar instrucciones o skill si alguna prueba falla
- **Objetivo:** corregir el comportamiento del agente cuando un caso no pasa.
- **Quién:** agente con aprobación de Ignacio. **STOP S9.**
- **Depende de:** T11
- **Lee:** `agente/instrucciones.md`, `agente/skills/control-comprobantes.md`, `pruebas/casos_de_prueba.md`
- **Produce:** propuesta de cambio; después de la aprobación, los archivos modificados. El caso se vuelve a correr (T10) para confirmar.
- **Criterio de terminado:** el cambio está aprobado por Ignacio, las pruebas unitarias siguen pasando y la nueva corrida queda registrada.
- **Fecha objetivo:** viernes 18/12

### T13 — Medir tokens y calcular el costo por uso
- **Objetivo:** estimar el costo por uso. Con la cuenta gratuita de ChatGPT no hay cobro por token: se estima con los tokens de `/usage` y los precios publicados de la API de OpenAI como referencia, declarando el supuesto.
- **Quién:** Ignacio mide con `/usage` (**STOP S1, S3**); el agente calcula con esos números y los precios publicados de la API que Ignacio confirme.
- **Depende de:** T06, T09
- **Lee:** `pruebas/medicion_costo.md`, `bitacora/bitacora.md` §5
- **Produce:** `pruebas/medicion_costo.md` completado y la tabla de costo de la bitácora actualizada.
- **Criterio de terminado:** costo por uso calculado con tokens de corridas reales y precios con fuente; nada estimado sin aclararlo.
- **Fecha objetivo:** viernes 18/12

### T14 — Borradores de las secciones de la bitácora que van con sus palabras
- **Objetivo:** darle a Ignacio una base para reescribir.
- **Quién:** agente
- **Depende de:** T11
- **Lee:** `bitacora/bitacora.md`, `pruebas/casos_de_prueba.md`, `ESTADO.md` (registro de cambios), `agente/instrucciones.md`
- **Produce:** en `bitacora/bitacora.md`, reemplazar los `TODO (Ignacio)` por bloques encabezados con `> BORRADOR — reescribir con tus palabras`: opciones de decisión de diseño (sin elegir por él), lista de errores reales registrados en las pruebas, entradas de iteraciones con fechas y hechos registrados, y límites observados. Solo hechos que estén en los archivos o registros.
- **Criterio de terminado:** cada bloque está marcado `BORRADOR` y no contiene resultados que no estén registrados.
- **Fecha objetivo:** sábado 19/12

### T15 — Reescribir con sus palabras
- **Objetivo:** decisión de diseño, error real, iteraciones y límites escritos por Ignacio.
- **Quién:** Ignacio. **STOP S4.**
- **Depende de:** T14
- **Lee:** `bitacora/bitacora.md`
- **Produce:** bitácora final.
- **Criterio de terminado:** no quedan `TODO` ni `BORRADOR` en `bitacora/bitacora.md`.
- **Fecha objetivo:** sábado 19/12

### T16 — Ensayo cronometrado y prueba de grabación
- **Objetivo:** comprobar que la demo entra en 5 minutos y que se lee la pantalla y se escucha la voz.
- **Quién:** Ignacio. **STOP S3 y S5.**
- **Depende de:** T10
- **Lee:** `video/guion_video.md`
- **Produce:** duración medida por tramo.
- **Criterio de terminado:** ensayo hecho y duración anotada.
- **Fecha objetivo:** sábado 19/12

### T17 — Grabar el video
- **Objetivo:** video de máximo 5 minutos con los tramos pedidos, con su voz y sin cortes.
- **Quién:** Ignacio. **STOP S5.**
- **Depende de:** T15, T16
- **Lee:** `video/guion_video.md`
- **Produce:** el archivo de video.
- **Criterio de terminado:** dura ≤ 5:00 y tiene caso normal, aprobación o rechazo, decisión de diseño y error, y límites y costo.
- **Fecha objetivo:** domingo 20/12

### T18 — Subir el video y verificar el enlace
- **Objetivo:** publicar el video en YouTube no listado o en Drive con acceso para el equipo docente.
- **Quién:** Ignacio
- **Depende de:** T17
- **Lee:** `video/enlace.txt`
- **Produce:** `video/enlace.txt` con el enlace.
- **Criterio de terminado:** `video/enlace.txt` ya no dice PENDIENTE y el enlace abre sin la sesión de Ignacio.
- **Fecha objetivo:** domingo 20/12

### T19 — Revisión final antes de entregar
- **Objetivo:** pasar el checklist final de `plan_proyecto.md` §9.
- **Quién:** agente (revisa y reporta) + Ignacio (confirma)
- **Depende de:** T15, T18
- **Lee:** `plan_proyecto.md` §9, `bitacora/bitacora.md`, `pruebas/casos_de_prueba.md`, `video/enlace.txt`
- **Produce:** informe con cada punto del checklist: cumple / no cumple / no verificable.
- **Criterio de terminado:** informe entregado; las pruebas unitarias pasan; búsqueda de secretos sin resultados; no quedan `TODO`, `BORRADOR` ni `pendiente` en la bitácora ni en la tabla de pruebas.
- **Fecha objetivo:** domingo 20/12

### T20 — Subir la entrega a Moodle
- **Objetivo:** entregar bitácora y video en el buzón "ENTREGA FINAL DEL TP — BITÁCORA Y VIDEO".
- **Quién:** Ignacio. **STOP S6.**
- **Depende de:** T19
- **Lee:** —
- **Produce:** confirmación de entrega.
- **Criterio de terminado:** Ignacio confirma la entrega y guarda la captura.
- **Fecha objetivo:** domingo 20/12, antes de las 21:00 (límite: 23:59)

---

## 7. Qué puede hacer el agente sin esperar a Ignacio

T04, T05, T06, T11 (con los registros de T10), T14 (solo borradores marcados) y la revisión de T19. T02 y T12 necesitan su aprobación antes de aplicar cambios. Todo lo demás es de Ignacio o tiene un STOP.

---

## 8. Trabajo en GitHub

Los agentes también trabajan sobre GitHub. Repositorio: https://github.com/NachoMuesa/agente-control-comprobantes

1. **GitHub es la fuente de verdad.** `plan_proyecto.md`, `AGENTS.md` y `ESTADO.md` están en `main` desde el commit `0a1a52070c04c68d3ebf05549f0311485fcbda44`.
2. **Antes de empezar una tarea, sincronizá con `origin/main`:**
   ```bash
   git fetch origin
   git checkout main
   git pull origin main
   ```
   Si no tenés acceso de escritura a GitHub, avisale a Ignacio y no busques otras credenciales.
3. **Una rama por tarea**, creada desde `main` actualizado, con el formato `tarea/<ID>-<descripción-corta>`, por ejemplo:
   ```bash
   git checkout -b tarea/T04-lote-p09
   ```
4. **Commits chicos**, con mensajes claros en español que mencionen el ID de la tarea, por ejemplo: `T04: agregar lote corregido para P09`.
5. **Antes de cada push**, corré las pruebas unitarias y verificá que pasen:
   ```bash
   python3 -m unittest discover -s herramientas -v
   ```
   Revisá también con `git status` y `git diff --cached` que no haya secretos.
6. **Subí la rama y abrí un pull request por tarea** hacia `main`:
   ```bash
   git push -u origin tarea/T04-lote-p09
   ```
   - **Título:** con el ID de la tarea, por ejemplo `T04: lote corregido para P09`.
   - **Descripción:** qué cambió (archivos), cómo se verificó y los resultados de las pruebas **de corridas reales**.
7. **`ESTADO.md` en el mismo PR:** actualizá estado, evidencia, **Rama** y **PR** de la tarea, y el registro de cambios.
8. **Opcional:** si sirve para ordenar el trabajo, abrí un issue de GitHub por tarea.
9. **Nunca** subas secretos, `.env`, claves de la API ni tokens de Telegram.
10. **Nunca** hagas force-push ni reescribas el historial, y **nunca** hagas push directo a `main`.
11. **Mergear el PR, borrar ramas o cambiar la configuración del repo** lo decide Ignacio (STOP S8).
