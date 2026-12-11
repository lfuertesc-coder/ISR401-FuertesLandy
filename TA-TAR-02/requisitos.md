# Identificación preliminar de requisitos

## Dominio 6: Asociación de productores de cacao: acopio y pagos

## 1. Descripción del proceso

Los productores entregan cacao seco para su comercialización.
Se registra la cantidad de sacos, el peso en libras,
la variedad, la calificación y el precio por quintal.

Para determinar el peso final se descuenta la tara de
los sacos y el porcentaje correspondiente a la calidad
o humedad del cacao. Los pagos pueden realizarse en
efectivo o cheque.

## 2. Requisitos funcionales

| Código | Requisito |
|---|---|
| RF-01 | El sistema deberá permitir registrar a los productores de cacao. |
| RF-02 | El sistema deberá permitir consultar los productores registrados. |
| RF-03 | El sistema deberá registrar cada recepción de cacao seco, indicando el productor y la fecha. |
| RF-04 | El sistema deberá permitir seleccionar la variedad de cacao entre Nacional y CCN-51. |
| RF-05 | El sistema deberá registrar el peso bruto en libras y la cantidad de sacos recibidos. |
| RF-06 | El sistema deberá calcular el peso neto aplicando la tara de los sacos y el porcentaje de descuento correspondiente, y convertirlo a quintales. |
| RF-07 | El sistema deberá registrar la calificación del cacao recibido. |
| RF-08 | El sistema deberá registrar el precio por quintal de cacao. |
| RF-09 | El sistema deberá calcular el valor de la compra multiplicando el peso neto en quintales por el precio unitario. |
| RF-10 | El sistema deberá registrar el valor y método de pago de cada compra: efectivo, cheque o depósito. |
| RF-11 | El sistema deberá generar un romaneo con un número único por cada recepción de cacao. |
| RF-12 | El sistema deberá permitir consultar el historial de entregas y pagos de cada productor. |

## 3. Requisitos de calidad

| Código | Característica | Requisito |
|---|---|---|
| RC-01 | Rendimiento | El sistema deberá registrar una entrega en un máximo de 3 segundos después de confirmar los datos. |
| RC-02 | Seguridad | El sistema deberá exigir contraseñas de al menos 8 caracteres. |
| RC-03 | Disponibilidad | El sistema deberá mantener una disponibilidad mínima del 99 % durante el horario laboral mensual. |
| RC-04 | Usabilidad | Un usuario nuevo deberá poder registrar una compra después de un máximo de 30 minutos de capacitación. |
| RC-05 | Precisión | El sistema deberá presentar los valores monetarios redondeados a 2 decimales. |
| RC-06 | Recuperación | El sistema deberá realizar una copia de seguridad cada 24 horas. |
| RC-07 | Capacidad | El sistema deberá almacenar al menos 10000 registros de entregas de cacao. |
| RC-08 | Trazabilidad | El sistema deberá registrar el usuario, la fecha y la hora del 100 % de las modificaciones de pagos. |

## 4. Fuente de información

- Conocimiento inicial del proceso de comercialización de cacao.
- Observación de un romaneo utilizado en la compra de cacao.

## 5. Estado de los requisitos

Los requisitos son preliminares y están pendientes de
validación con los participantes. Los valores cuantitativos
de calidad son propuestas iniciales. Se deberá confirmar
la fórmula exacta de los descuentos del pesaje.

## 6. Uso de inteligencia artificial

Se utilizó ChatGPT ,como herramienta de apoyo
en la organización y formulación preliminar de requisitos.
