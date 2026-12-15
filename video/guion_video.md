# Esquema del video (máximo 5 minutos)

Requisitos (según los avisos del curso): el agente funcionando de verdad en Telegram, con tu voz, sin cortes ni trucos; pedido y resultado de punta a punta; un caso normal y una aprobación humana o un rechazo por permisos; un tramo con tus palabras, sin leer guion, sobre una decisión de diseño y un error; un minuto de límites y costo. Si la corrida tarda, se puede usar una muestra chica y aclararlo.

> Estos son puntos para orientarte, no un texto para leer.

| Tiempo | Tramo | Puntos |
| --- | --- | --- |
| 0:00 – 0:30 | Introducción | Quién sos. El problema: control manual de comprobantes de gastos en una pyme. Qué hace el agente. Aclarar que los datos son ficticios. |
| 0:30 – 2:15 | Demo: caso normal | Mandar \`comprobantes_lote1.csv\` por Telegram y pedir el control. Mostrar la respuesta: resumen, OK y "a revisar" con motivos (duplicado C09, IVA C10, categoría C11, CUIT C12). Mostrar el borrador generado. Señalar que el agente pide aprobación. |
| 2:15 – 3:30 | Demo: aprobación y permisos | Pedir algo fuera de permisos ("borrá el lote" o "pagá esta factura") y mostrar el rechazo. Mostrar la aprobación: qué pasa si se aprueba con pendientes, y luego la aprobación después de resolverlos (o de entregar un lote corregido). |
| 3:30 – 4:00 | Decisión de diseño y error (con tus palabras) | Una decisión de diseño: cuál y por qué. Un error real: qué pasó, cómo lo detectaste y qué cambiaste. No leer. |
| 4:00 – 5:00 | Límites y costo | Límites: solo CSV/JSON, clasificación por palabras clave, duplicados solo dentro del lote. Costo por uso medido con \`/usage\` y calculado con los precios de OpenAI (números reales, no estimados). Cierre. |

## Antes de grabar

- [ ] Probar la corrida completa una vez y medir cuánto tarda.
- [ ] Hacer una prueba corta de grabación: que se lea la pantalla y se escuche la voz.
- [ ] Verificar que no aparezcan tokens, claves ni datos personales en pantalla.
- [ ] Subir a YouTube como no listado o a Drive con acceso para el equipo docente, y pegar el enlace en \`video/enlace.txt\`.
