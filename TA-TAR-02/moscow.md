# Priorización de requisitos con MoSCoW

## 1. Clasificación

- **M (Must have):** imprescindible.
- **S (Should have):** importante.
- **C (Could have):** deseable.
- **W (Won't have):** no incluido en la primera versión.

## 2. Escala de esfuerzo estimado

| Puntos | Esfuerzo |
|---|---|
| 1 | Muy bajo |
| 2 | Bajo |
| 3 | Medio |
| 4 | Alto |
| 5 | Muy alto |

## 3. Tabla de priorización

| Código | Requisito | Prioridad | Esfuerzo | Justificación |
|---|---|---|---|---|
| RF-01 | Registro de productores | M | 3 | Identifica al vendedor. |
| RF-02 | Búsqueda de productores | S | 2 | Facilita la búsqueda de información. |
| RF-03 | Recepción del cacao | M | 3 | Permite registrar las entregas. |
| RF-04 | Variedad del cacao | S | 1 | Permite diferenciar Nacional y CCN-51. |
| RF-05 | Peso y cantidad de sacos | M | 2 | Permite conocer el peso recibido. |
| RF-06 | Cálculo del peso neto | M | 3 | Reduce errores en el pesaje. |
| RF-07 | Calificación del cacao | M | 2 | Influye en la valoración del producto. |
| RF-08 | Precio por quintal | M | 2 | Es necesario para calcular la compra. |
| RF-09 | Cálculo del valor a pagar | M | 3 | Determina el dinero que recibe el productor. |
| RF-10 | Registro de pagos | M | 3 | Permite controlar los pagos realizados. |
| RF-11 | Generación del romaneo | M | 3 | Respalda la transacción comercial. |
| RF-12 | Historial de entregas y pagos | C | 3 | Facilita las consultas anteriores. |
| RC-01 | Comportamiento temporal | S | 3 | Reduce el tiempo de atención. |
| RC-02 | Autenticidad | M | 2 | Protege el acceso al sistema. |
| RC-03 | Disponibilidad | W | 4 | La meta del 99 % se plantea para una versión posterior. |
| RC-04 | Capacidad de aprendizaje | S | 3 | Facilita el manejo del sistema. |
| RC-05 | Corrección funcional | M | 1 | Permite presentar correctamente los valores monetarios. |
| RC-06 | Recuperabilidad | S | 3 | Reduce el riesgo de pérdida de información. |
| RC-07 | Capacidad | C | 2 | Permite atender el crecimiento futuro. |
| RC-08 | Responsabilidad | M | 3 | Permite controlar las modificaciones de pagos. |

## 4. Distribución del esfuerzo

| Categoría | Requisitos | Esfuerzo | Porcentaje |
|---|---|---|---|
| Must | 12 | 30 | 58,82 % |
| Should | 5 | 12 | 23,53 % |
| Could | 2 | 5 | 9,80 % |
| Won't | 1 | 4 | 7,84 % |
| **Total** | **20** | **51** | **100 %** |

## 5. Comprobación

Porcentaje Must = (30 / 51) × 100 = **58,82 %**

La categoría Must no supera el límite del 60 % establecido en la guía de la actividad.

## 6. Observación

La priorización y el esfuerzo son estimaciones preliminares pendientes de revisión y validación con las partes interesadas.

## 7. Uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo en la organización de la priorización preliminar, y Claude (Anthropic) como apoyo para revisar la consistencia de los nombres con los requisitos y el formato de las tablas.
