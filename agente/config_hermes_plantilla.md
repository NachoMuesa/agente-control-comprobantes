# Plantilla de configuración de Hermes Agent y Telegram (TP)

> **Importante:** esta es una plantilla **sin valores reales**. Todos los datos sensibles o dependientes del entorno están escritos como marcadores entre `< >`.
>
> **Aclaración sobre comandos y rutas de Hermes:** el PDF oficial del TP (T01) confirma que el modelo se conecta con la cuenta de ChatGPT y que la instalación se ve en clase, pero no trae comandos de Hermes. Todo comando, nombre de archivo interno o clave de configuración de Hermes marcado como ***(confirmar con la guía del curso)*** debe verificarse contra esa guía antes de ejecutarlo.

---

## 1. Resumen de parámetros de la plantilla

| Parámetro | Valor / Marcador | Notas |
| --- | --- | --- |
| Perfil de Hermes | `curso-tp` | Perfil dedicado al TP *(nombre de comando/carpeta de perfiles: confirmar con la guía del curso)* |
| Proveedor | `openai-codex` (cuenta de ChatGPT) | Según la consigna oficial, el modelo de OpenAI se conecta con la cuenta de ChatGPT; no hace falta clave de API. Se usa la cuenta gratuita *(nombre del proveedor y comando de inicio de sesión: confirmar con la guía del curso)* |
| Modelo | `<MODELO_OPENAI_A_ELEGIR>` | Modelo disponible con la cuenta de ChatGPT (anotar el elegido en `pruebas/medicion_costo.md`) |
| Sesión de ChatGPT | *(inicio de sesión interactivo)* | Las credenciales que guarda Hermes quedan fuera del repo. **Nunca** se copian al repo ni se muestran en pantalla |
| Usuarios autorizados de Telegram | `<ID_TELEGRAM_IGNACIO>`, `<ID_TELEGRAM_DOCENTES>` | La consigna pide que el bot lo usen solo el alumno y el equipo docente *(clave de configuración de la lista de usuarios permitidos: confirmar con la guía del curso)* |
| Token del bot de Telegram | `<TELEGRAM_BOT_TOKEN>` | Generado con `@BotFather`. Va en el archivo de secretos de Hermes *(confirmar con la guía del curso)* o en una variable de entorno. **Nunca** en el repo |
| Instrucciones del agente | `agente/instrucciones.md` | Cargar en el perfil *(método exacto: confirmar con la guía del curso)* |
| Skill del procedimiento | `agente/skills/control-comprobantes.md` | Registrar como skill *(encabezado/metadatos y carpeta destino en Hermes: confirmar con la guía del curso)* |
| Carpeta de trabajo | `<RUTA_RAIZ_DEL_REPO>` | Raíz del repositorio `agente-control-comprobantes` |
| Python requerido | `Python >= 3.9` | `herramientas/control_comprobantes.py` usa solo la biblioteca estándar |

---

## 2. Requisitos previos

1. **Bot de Telegram dedicado (T07):** creado con `@BotFather` (`/newbot`), con el token guardado fuera del repo como `<TELEGRAM_BOT_TOKEN>`.
2. **Cuenta de ChatGPT (T08):** cuenta gratuita activa. El uso depende de los límites del plan: conviene no repetir corridas de más. Plan B si el inicio de sesión falla o se agota el uso: un mes de ChatGPT Plus o saldo en la API de OpenAI (decisión de Ignacio, STOP S1).
3. **ID numérico de Telegram** de Ignacio (se obtiene, por ejemplo, con `@userinfobot`) para la lista de usuarios autorizados.
4. **Python 3.9 o superior** disponible en la máquina donde corre Hermes (verificar con `python3 --version` o `python --version`).
5. **Repositorio clonado en local** en `<RUTA_RAIZ_DEL_REPO>`, con las pruebas unitarias pasando:
   ```bash
   python3 -m unittest discover -s herramientas -v
   ```

---

## 3. Pasos de configuración (completar con la guía del curso)

### 3.1 Perfil dedicado
1. Crear o seleccionar un perfil dedicado al TP llamado `curso-tp` *(comando o ubicación del perfil en Hermes: confirmar con la guía del curso)*.
2. Iniciar sesión con la cuenta de ChatGPT usando el proveedor `openai-codex` *(comando exacto, por ejemplo `hermes auth add openai-codex`: confirmar con la guía del curso)*.
3. Configurar `<MODELO_OPENAI_A_ELEGIR>` como modelo del perfil *(clave de configuración o comando: confirmar con la guía del curso)*.

### 3.2 Secretos y variables (fuera del repo)
1. Las credenciales de la sesión de ChatGPT las guarda Hermes en su propia carpeta, fuera del repo *(ubicación: confirmar con la guía del curso)*. No copiarlas a ningún archivo del proyecto.
2. Cargar `<TELEGRAM_BOT_TOKEN>` en el archivo de secretos o configuración del Gateway de Hermes *(confirmar con la guía del curso)* o como variable de entorno.
3. **Regla de seguridad:** no guardar claves ni tokens en ningún archivo del repositorio, ni en `.env` dentro del repo, ni mostrarlos en pantalla durante las pruebas o la grabación del video. El `.gitignore` ya excluye `.env`, `*.key`, `*token*`, `*secret*` y `auth.json`.

### 3.3 Carpeta de trabajo, herramientas y permisos
1. Configurar la **carpeta de trabajo** del agente apuntando a la raíz del repo (`<RUTA_RAIZ_DEL_REPO>`), para que pueda ejecutar:
   ```bash
   python3 herramientas/control_comprobantes.py <ruta_del_lote>
   ```
2. Habilitar el acceso a las carpetas `datos/` y `herramientas/` *(forma de configurar rutas/herramientas en Hermes: confirmar con la guía del curso)*.
3. Si se utiliza un MCP de archivos, configurar `datos/ficticios/` como **solo lectura** para evitar modificaciones accidentales sobre los lotes de entrada.

### 3.4 Instrucciones y skill
1. **Instrucciones:** cargar el contenido de `agente/instrucciones.md` como instrucciones del agente en el perfil `curso-tp` *(archivo o comando donde Hermes lee las instrucciones del sistema: confirmar con la guía del curso)*.
2. **Skill:** registrar `agente/skills/control-comprobantes.md` como skill del agente *(carpeta de skills de Hermes y encabezado/frontmatter requerido: confirmar con la guía del curso)*.

### 3.5 Gateway de Telegram y opciones útiles
1. Vincular el bot (`<TELEGRAM_BOT_TOKEN>`) con el **Gateway de Hermes** y arrancarlo *(comandos de configuración y arranque del Gateway: confirmar con la guía del curso)*.
2. Restringir el bot a los usuarios autorizados (`<ID_TELEGRAM_IGNACIO>` y los del equipo docente): la consigna pide que el bot lo usen solo el alumno y el equipo docente *(clave de configuración: confirmar con la guía del curso)*.
3. *(Opcional)* Activar la vista de progreso de herramientas para ver en Telegram qué script ejecuta el agente (en `plan_proyecto.md` figura como referencia `hermes config set display.tool_progress_command true` o el comando de chat `/verbose` — **confirmar con la guía del curso**).

---

## 4. Plantilla de bloque de configuración de referencia

> Este bloque es **solo ilustrativo** para no olvidar qué valores completar fuera del repo. La sintaxis real (YAML, JSON, TOML o variables de entorno) se debe **confirmar con la guía del curso**.

```text
# Plantilla de referencia — NO copiar claves reales al repositorio
PERFIL=curso-tp
CARPETA_TRABAJO=<RUTA_RAIZ_DEL_REPO>
PROVEEDOR=openai-codex   # sesión de ChatGPT, sin clave de API
MODELO_OPENAI=<MODELO_OPENAI_A_ELEGIR>
TELEGRAM_BOT_TOKEN=<TELEGRAM_BOT_TOKEN>
USUARIOS_TELEGRAM_PERMITIDOS=<ID_TELEGRAM_IGNACIO>,<ID_TELEGRAM_DOCENTES>
INSTRUCCIONES=agente/instrucciones.md
SKILL=agente/skills/control-comprobantes.md
```

---

## 5. Verificación inicial (después de configurar en T08)

1. Con el Gateway corriendo, abrir el chat del bot en Telegram y mandar `hola` (criterio de terminado de T08).
2. Antes de empezar una prueba limpia, usar `/new` en Telegram *(confirmar con la guía del curso)* para no arrastrar contexto previo.
3. Verificar en el repo que no se haya filtrado ningún secreto antes de hacer commits:
   ```bash
   grep -rE "sk-[A-Za-z0-9]|[0-9]{8,10}:[A-Za-z0-9_-]{30,}" agente/
   ```
