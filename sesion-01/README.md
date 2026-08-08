# Sesión 01 — Arquitectura SOA

**Fechas:** 3-9 ago
**Núcleo temático:** Núcleo 1 - Arquitectura de aplicaciones web
**Tipo de sesión:** contenido

## Contenido

- Teoría breve: características de SOA (bajo acoplamiento, reutilización, interoperabilidad, contratos bien definidos), con ejemplo técnico y cotidiano cada una.
- SOA como concepto general vs. microservicios y otros estilos (SOA clásica, microservicios, monolito) — tabla comparativa y ejemplos reales (Netflix, banca con ESB, Amazon Prime Video).
- Caso práctico: refactorizar `codigo/codigo_base_reservas.py` (funciones acopladas por estado global) en 4 clases independientes.
- Retos en clase (formativos, no califican directo).
- Puente hacia REST (S2): mapeo de cada clase a un posible verbo/ruta HTTP.

## Estructura de esta carpeta
- `codigo/codigo_base_reservas.py` — código base monolítico entregado a los estudiantes (punto de partida del reto).
- `material/diagrama_monolito_vs_soa.png` — diagrama comparativo monolito vs. arquitectura orientada a servicios.
- `material/Taller_S1_Monolito_vs_Servicios.docx` — guía completa del taller: contexto real, diagrama, enunciado del reto, tabla puente a REST.

---
[⬅ Volver al índice del curso](../README.md)
