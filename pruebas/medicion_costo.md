# Medición de costo por uso

Plantilla para registrar el consumo de tokens observado con `/usage` en corridas reales del agente y calcular el costo por uso y el costo mensual estimado. Todos los valores permanecen en `pendiente` hasta realizar las mediciones reales (T13).

> **Supuesto:** el modelo se usa con la cuenta gratuita de ChatGPT (según el PDF oficial del TP), así que no hay cobro por token. El costo por uso se **estima** con los tokens de `/usage` y los precios publicados de la API de OpenAI para el mismo modelo, como referencia de lo que costaría en un uso real. El costo real de suscripción con el plan gratuito es 0.

## 1. Registro por corrida (`/usage`)

| Fecha | Caso | Modelo | Tokens de entrada | Tokens de entrada en caché | Tokens de salida | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 18/12/2026 | P09 completo (`/new`, controlar el lote corregido y aprobar el borrador) | `gpt-6-luna` (razonamiento medio) | 16.273 | 134.202 (calculado: total 151.528 − entrada 16.273 − salida 1.053) | 1.053 | 8 llamadas a la API; contexto 19.964 / 272.000. `/usage` no muestra el caché por separado: se supone que la diferencia del total son lecturas de caché. Uso de la cuenta: 8 % del límite de la sesión del plan gratuito. |

## 2. Precios publicados de la API de OpenAI por millón de tokens (referencia)

| Modelo | Entrada (USD / 1M) | Entrada en caché (USD / 1M) | Salida (USD / 1M) | Fuente | Fecha de consulta |
| --- | --- | --- | --- | --- | --- |
| `gpt-6-luna` (contexto corto, hasta 272K) | 0,10 | 0,01 | 0,50 | https://developers.openai.com/api/docs/pricing | 18/12/2026 |

## 3. Fórmula de costo por uso

Tomada de `bitacora/bitacora.md` (§5 "Costo por uso"):

```
costo_por_uso = (tokens_entrada / 1.000.000) × precio_entrada
             + (tokens_entrada_en_caché / 1.000.000) × precio_entrada_en_caché
             + (tokens_salida / 1.000.000) × precio_salida
```

## 4. Resumen de costo por uso y costo mensual estimado

| Concepto | Valor |
| --- | --- |
| Modelo usado | `gpt-6-luna` |
| Tokens de entrada por uso (de `/usage`) | 16.273 |
| Tokens de entrada en caché por uso | 134.202 (calculado) |
| Tokens de salida por uso | 1.053 |
| **Costo por uso estimado (USD, a precios de la API)** | 0,0016 + 0,0013 + 0,0005 = **0,0035** |
| Costo real de suscripción | 0 (plan gratuito de ChatGPT); actualizar si se pasa a ChatGPT Plus o a la API |
| Supuesto de usos por mes | 22 (un lote por día hábil; supuesto a confirmar por Ignacio) |
| **Costo mensual estimado (USD)** | 22 × 0,0035 = **0,08** |
