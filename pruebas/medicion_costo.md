# Medición de costo por uso

Plantilla para registrar el consumo de tokens observado con `/usage` en corridas reales del agente y calcular el costo por uso y el costo mensual estimado. Todos los valores permanecen en `pendiente` hasta realizar las mediciones reales (T13).

## 1. Registro por corrida (`/usage`)

| Fecha | Caso | Modelo | Tokens de entrada | Tokens de entrada en caché | Tokens de salida | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

## 2. Precios oficiales de OpenAI por millón de tokens

| Modelo | Entrada (USD / 1M) | Entrada en caché (USD / 1M) | Salida (USD / 1M) | Fuente | Fecha de consulta |
| --- | --- | --- | --- | --- | --- |
| pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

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
| Modelo usado | pendiente |
| Tokens de entrada por uso (de `/usage`) | pendiente |
| Tokens de entrada en caché por uso | pendiente |
| Tokens de salida por uso | pendiente |
| **Costo por uso (USD)** | pendiente |
| Supuesto de usos por mes | pendiente |
| **Costo mensual estimado (USD)** | pendiente |
