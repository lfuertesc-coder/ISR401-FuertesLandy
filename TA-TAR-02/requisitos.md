# Identificación preliminar de requisitos

**Dominio 6:** Asociación de productores de cacao: acopio y pagos

## 1. Descripción del proceso

Los productores entregan cacao seco a la asociación para su comercialización. En cada
recepción se registran la cantidad de sacos, el peso bruto en libras, la variedad, la
calificación y el precio por quintal. El peso neto se obtiene descontando la tara de los
sacos y un porcentaje por calidad o humedad. El pago se realiza en efectivo o cheque
[confirmar si también se paga por depósito].

## 2. Requisitos funcionales

| Código | Requisito |
|---|---|
| RF-01 | El sistema deberá registrar a cada productor con cédula, nombres, apellidos, comunidad y teléfono. |
| RF-02 | El sistema deberá permitir buscar productores por cédula o por apellido. |
| RF-03 | El sistema deberá registrar cada recepción de cacao seco con el productor, la fecha y la hora. |
| RF-04 | El sistema deberá permitir seleccionar la variedad de cacao entre Nacional y CCN-51. |
| RF-05 | El sistema deberá registrar el peso bruto en libras y la cantidad de sacos de cada recepción. |
| RF-06 | El sistema deberá calcular el peso neto en quintales como (peso bruto − tara por saco × número de sacos) × (1 − porcentaje de descuento) ÷ 100. [confirmar fórmula] |
| RF-07 | El sistema deberá registrar la calificación del cacao recibido según la escala de la asociación: [confirmar escala]. |
| RF-08 | El sistema deberá registrar el precio por quintal vigente en la fecha de la recepción. |
| RF-09 | El sistema deberá calcular el valor de la compra multiplicando el peso neto en quintales por el precio por quintal. |
| RF-10 | El sistema deberá registrar el valor pagado y el método de pago de cada compra: efectivo o cheque [confirmar]. |
| RF-11 | El sistema deberá generar un romaneo con número único y secuencial por cada recepción de cacao. |
| RF-12 | El sistema deberá mostrar el historial de entregas y pagos de un productor en un rango de fechas. |

## 3. Requisitos de calidad (ISO/IEC 25010:2023)

| Código | Característica (subcaracterística) | Requisito |
|---|---|---|
| RC-01 | Eficiencia de desempeño (comportamiento temporal) | El sistema deberá guardar una recepción en un máximo de 3 segundos después de que el usuario confirme los datos. |
| RC-02 | Seguridad (autenticidad) | El sistema deberá exigir contraseñas de al menos 8 caracteres que combinen letras y números. |
| RC-03 | Fiabilidad (disponibilidad) | El sistema deberá estar disponible al menos el 99 % del horario de acopio, de lunes a sábado de 07:00 a 17:00 [confirmar horario], medido cada mes. |
| RC-04 | Capacidad de interacción (capacidad de aprendizaje) | Un usuario nuevo deberá registrar una compra sin errores en menos de 5 minutos después de 30 minutos de capacitación. |
| RC-05 | Adecuación funcional (corrección funcional) | El sistema deberá mostrar los valores monetarios en dólares con exactamente 2 decimales. |
| RC-06 | Fiabilidad (recuperabilidad) | El sistema deberá permitir restaurar los datos en menos de 2 horas, con una pérdida máxima de 24 horas de información. |
| RC-07 | Eficiencia de desempeño (capacidad) | El sistema deberá almacenar al menos 10 000 recepciones sin superar el tiempo de RC-01. |
| RC-08 | Seguridad (responsabilidad) | El sistema deberá registrar el usuario, la fecha y la hora del 100 % de las modificaciones de pagos. |

## 4. Fuentes de información

- Conocimiento inicial del proceso de comercialización de cacao.
- Observación de un romaneo usado en la compra de cacao.

## 5. Estado de los requisitos

Los requisitos son preliminares y deben validarse con los participantes. Los puntos
marcados con [confirmar] se completarán con la información de la asociación.

## 6. Uso de inteligencia artificial

Se usó ChatGPT como apoyo .
