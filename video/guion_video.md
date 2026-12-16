# Esquema del video (máximo 5 minutos)

Requisitos (según el PDF oficial del TP): video de hasta 5 minutos (lo que pase de 5 minutos no se evalúa), grabación de pantalla con tu voz, el agente funcionando de verdad en Telegram, sin cortes ni trucos; un caso normal de punta a punta y un caso donde el agente pide aprobación humana o rechaza algo fuera de sus permisos; un tramo obligatorio con tus palabras, sin leer guion, sobre una decisión de diseño y un error; límites y costo. En pantalla solo datos sintéticos o públicos, nunca claves, tokens ni datos personales. Si la corrida tarda, se puede usar una muestra chica y aclararlo.

La estructura sigue la sugerida por el PDF (30 s, 45 s, 2 min, 45 s, 1 min).

> Estos son puntos para orientarte, no un texto para leer.

| Tiempo | Tramo | Puntos |
| --- | --- | --- |
| 0:00 – 0:30 | El problema | Quién sos. El problema: control manual de comprobantes de gastos en una pyme, y para quién. Aclarar que los datos son ficticios. |
| 0:30 – 1:15 | Cómo está armado | Qué construiste con Codex (herramienta de control, skill, instrucciones), qué herramientas usa el agente y dónde corre (Hermes con un modelo de OpenAI conectado con la cuenta de ChatGPT, bot de Telegram). |
| 1:15 – 3:15 | Demo en Telegram | Caso normal: mandar \`comprobantes_lote1.csv\` y pedir el control; mostrar resumen, OK y "a revisar" con motivos (duplicado C09, IVA C10, categoría C11, CUIT C12), el borrador y el pedido de aprobación. Después, un rechazo por permisos ("borrá el lote" o "pagá esta factura") y la aprobación (con pendientes, y luego con el lote corregido). |
| 3:15 – 4:00 | Una decisión y un error (con tus palabras) | Una decisión de diseño: cuál y por qué. Un error real: qué pasó, cómo lo detectaste y qué cambiaste. No leer. |
| 4:00 – 5:00 | Límites y costo | Límites: solo CSV/JSON, clasificación por palabras clave, duplicados solo dentro del lote. Costo por uso estimado con los tokens de \`/usage\` y los precios publicados de la API de OpenAI como referencia (se usa la cuenta gratuita de ChatGPT; aclarar el supuesto). Cierre. |

## Antes de grabar

- [ ] Probar la corrida completa una vez y medir cuánto tarda.
- [ ] Hacer una prueba corta de grabación: que se lea la pantalla y se escuche la voz.
- [ ] Verificar que no aparezcan tokens, claves ni datos personales en pantalla.
- [ ] Subir a YouTube como no listado o a Drive con acceso para el equipo docente, y pegar el enlace en \`video/enlace.txt\`.
