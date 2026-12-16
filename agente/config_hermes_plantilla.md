# Plantilla de configuración de Hermes Agent y Telegram (TP)

> **Importante:** esta es una plantilla **sin valores reales**. Todos los datos sensibles o dependientes del entorno están escritos como marcadores entre `< >`.
>
> **Aclaración sobre comandos y rutas de Hermes:** la guía oficial del curso (disponible en Moodle, tarea T01) todavía no se descargó al momento de armar esta plantilla. Todo comando, nombre de archivo interno o clave de configuración de Hermes marcado como ***(confirmar con la guía del curso)*** debe verificarse contra esa guía antes de ejecutarlo.

---

## 1. Resumen de parámetros de la plantilla

| Parámetro | Valor / Marcador | Notas |
| --- | --- | --- |
| Perfil de Hermes | `curso-tp` | Perfil dedicado al TP *(nombre de comando/carpeta de perfiles: confirmar con la guía del curso)* |
| Proveedor / Modelo | `<MODELO_OPENAI_A_ELEGIR>` | Modelo de la API de OpenAI a usar en el perfil (anotar el elegido en `pruebas/medicion_costo.md`) |
| Clave de API de OpenAI | `<OPENAI_API_KEY>` | Va en el archivo de secretos de Hermes *(confirmar con la guía del curso)* o en una variable de entorno. **Nunca** en el repo |
| Token del bot de Telegram | `<TELEGRAM_BOT_TOKEN>` | Generado con `@BotFather`. Va en el archivo de secretos de Hermes *(confirmar con la guía del curso)* o en una variable de entorno. **Nunca** en el repo |
| Instrucciones del agente | `agente/instrucciones.md` | Cargar en el perfil *(método exacto: confirmar con la guía del curso)* |
| Skill del procedimiento | `agente/skills/control-comprobantes.md` | Registrar como skill *(encabezado/metadatos y carpeta destino en Hermes: confirmar con la guía del curso)* |
| Carpeta de trabajo | `<RUTA_RAIZ_DEL_REPO>` | Raíz del repositorio `agente-control-comprobantes` |
| Python requerido | `Python >= 3.9` | `herramientas/control_comprobantes.py` usa solo la biblioteca estándar |

---

## 2. Requisitos previos

1. **Bot de Telegram dedicado (T07):** creado con `@BotFather` (`/newbot`), con el token guardado fuera del repo como `<TELEGRAM_BOT_TOKEN>`.
2. **Clave de OpenAI (T08):** `<OPENAI_API_KEY>` activa y con crédito disponible.
3. **Python 3.9 o superior** disponible en la máquina donde corre Hermes (verificar con `python3 --version` o `python --version`).
4. **Repositorio clonado en local** en `<RUTA_RAIZ_DEL_REPO>`, con las pruebas unitarias pasando:
   ```bash
   python3 -m unittest discover -s herramientas -v
   ```

---

## 3. Pasos de configuración (completar con la guía del curso)

### 3.1 Perfil dedicado
1. Crear o seleccionar un perfil dedicado al TP llamado `curso-tp` *(comando o ubicación del perfil en Hermes: confirmar con la guía del curso)*.
2. Configurar `<MODELO_OPENAI_A_ELEGIR>` como modelo del perfil *(clave de configuración o comando: confirmar con la guía del curso)*.

### 3.2 Secretos y variables (fuera del repo)
1. Cargar `<OPENAI_API_KEY>` en el archivo de secretos de Hermes *(nombre y ubicación del archivo de secretos: confirmar con la guía del curso)* o como variable de entorno del sistema.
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
2. *(Opcional)* Activar la vista de progreso de herramientas para ver en Telegram qué script ejecuta el agente (en `plan_proyecto.md` figura como referencia `hermes config set display.tool_progress_command true` o el comando de chat `/verbose` — **confirmar con la guía del curso**).

---

## 4. Plantilla de bloque de configuración de referencia

> Este bloque es **solo ilustrativo** para no olvidar qué valores completar fuera del repo. La sintaxis real (YAML, JSON, TOML o variables de entorno) se debe **confirmar con la guía del curso**.

```text
# Plantilla de referencia — NO copiar claves reales al repositorio
PERFIL=curso-tp
CARPETA_TRABAJO=<RUTA_RAIZ_DEL_REPO>
MODELO_OPENAI=<MODELO_OPENAI_A_ELEGIR>
OPENAI_API_KEY=<OPENAI_API_KEY>
TELEGRAM_BOT_TOKEN=<TELEGRAM_BOT_TOKEN>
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
