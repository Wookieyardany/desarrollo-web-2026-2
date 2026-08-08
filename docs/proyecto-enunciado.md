# Proyecto incremental — Sistema de Reservas de Salas de Estudio

Proyecto que atraviesa los 4 núcleos temáticos del módulo, construido en equipos de 3 a 4 integrantes.

## Descripción general

Sistema que permite a estudiantes reservar salas de estudio (o el recurso que el equipo defina: laboratorios, canchas, etc.), y a un administrador gestionar las salas y ver el histórico de reservas. Debe integrarse con al menos tres recursos externos a lo largo del semestre:

- API de días festivos de Colombia (sin autenticación)
- API de clima con autenticación por API Key
- API con autenticación por token (Bearer), tipo Hugging Face

## Entregas por corte

- **Corte 1 (Sesión 5):** diseño de la arquitectura REST del sistema — recursos, endpoints, verbos, contratos de entrada/salida. Sustentación del diseño (sin backend funcional todavía).
- **Corte 2 (Sesión 11):** backend funcional en Python (Flask o Django) que implementa los endpoints diseñados en el Corte 1. Sustentación con demo funcional.
- **Corte 3 (Sesión 17):** persistencia real vía ORM, base de datos relacional o NoSQL, autenticación/seguridad propia del sistema, integración de las tres APIs externas, frontend en JavaScript/TypeScript, y contenerización con Docker. Sustentación final con demo funcional completa.

## Condiciones de trabajo en equipo y uso de IA

Los equipos pueden apoyarse en herramientas de IA para investigar, generar borradores de código o resolver dudas puntuales. La condición no negociable es que en cada sustentación, cualquier integrante debe poder defender y modificar en vivo cualquier línea de su proyecto, sin importar de dónde salió. Para garantizarlo:

- **Demo funcional como condición de entrada**: si el proyecto no corre el día de la sustentación, no se sustenta.
- **Modificación de código en vivo**: durante la sustentación se pedirá un cambio pequeño, no anunciado previamente, sobre el código propio del equipo.
- **Bitácora de uso de IA**: registro obligatorio de qué se usó, para qué prompt, y qué se revisó o ajustó manualmente.
- **Commits distribuidos en GitHub**: el historial debe mostrar aportes reales de los 3-4 integrantes, no de una sola persona subiendo todo al final.
- **Criterios de aceptación** definidos antes de desarrollar cada entrega.

Cualquier integrante que no pueda explicar o modificar en vivo una parte de su código durante la sustentación verá afectada su nota individual, independientemente de la nota grupal del proyecto.

## Repositorio de cada equipo

Cada equipo debe crear su **propio repositorio** (separado de este, que es solo material de clase) para el desarrollo del proyecto, con acceso del profesor como colaborador desde la primera entrega.
