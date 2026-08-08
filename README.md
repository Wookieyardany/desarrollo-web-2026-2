# Desarrollo Web — TIC41452 (2026-2)

Politécnico Grancolombiano · Tecnología en Desarrollo de Software
Sesiones sincrónicas: 12:30 – 14:50

Repositorio de material de clase: código base, diagramas, guías de taller y enunciados, organizado por sesión.

## Índice de sesiones

| Sesión | Fechas | Tema | Núcleo | Tipo |
|---|---|---|---|---|
| [01](./sesion-01) | 3-9 ago | Arquitectura SOA | N1 · Arquitectura | Contenido |
| [02](./sesion-02) | 10-16 ago | REST API | N1 · Arquitectura | Contenido |
| [03](./sesion-03) | 17-23 ago | RESTful web services | N1 · Arquitectura | Contenido |
| [04](./sesion-04) | 24-30 ago | Cierre Núcleo 1 | N1 · Arquitectura | Contenido |
| [05](./sesion-05) | 31 ago-6 sep | **Parcial + sustentación Corte 1** | Evaluación | Parcial |
| [06](./sesion-06) | 7-13 sep | Identificación de frameworks backend | N2 · Backend | Contenido |
| [07](./sesion-07) | 14-20 sep | Características de frameworks backend | N2 · Backend | Contenido |
| [08](./sesion-08) | 21-27 sep | Construcción de app desde el servidor | N2 · Backend | Contenido |
| [09](./sesion-09) | 28 sep-4 oct | Cierre Núcleo 2 | N2 · Backend | Contenido |
| [10](./sesion-10) | 5-11 oct | Receso | — | Receso |
| [11](./sesion-11) | 12-18 oct | **Parcial + sustentación Corte 2** | Evaluación | Parcial |
| [12](./sesion-12) | 19-25 oct | ORM | N3 · Librerías | Contenido |
| [13](./sesion-13) | 26 oct-1 nov | BD relacional/NoSQL + APIs externas (festivos, clima) | N3 · Librerías | Contenido |
| [14](./sesion-14) | 2-8 nov | Seguridad, correo/SMS + API con IA (token) | N3 · Librerías | Contenido |
| [15](./sesion-15) | 9-15 nov | Frameworks frontend, JS/TS | N4 · Frontend | Contenido |
| [16](./sesion-16) | 16-22 nov | Construcción cliente + integración + Docker | N4 · Frontend | Contenido |
| [17](./sesion-17) | 23-29 nov | **Parcial + sustentación final Corte 3** | Evaluación | Parcial |

## Evaluación

3 cortes sobre la nota final: **30% / 30% / 40%**. Cada corte se compone internamente de:

| Componente | Peso dentro del corte |
|---|---|
| Proyecto (con sustentación) | 40% |
| Parcial | 40% |
| Kahoot | 20% |

Los retos semanales en clase son **formativos** — no califican de forma directa, pero alimentan el Kahoot de cierre y el banco de preguntas del parcial de cada corte.

## Proyecto incremental

**Sistema de Reservas de Salas de Estudio**, construido en equipos de 3-4 integrantes, atravesando los 4 núcleos temáticos del sílabo. Stack: Python (Flask/Django) para backend, JavaScript/TypeScript para frontend, con integración de 3 APIs externas (días festivos de Colombia, clima con API Key, IA con token Bearer) y contenerización con Docker en el cierre.

Condiciones de trabajo en equipo (incluye mecanismos anti-delegación de IA): ver `docs/proyecto-enunciado.md`.

## Estructura del repositorio

```
desarrollo-web-2026-2/
├── README.md                  ← este archivo
├── docs/                      ← sílabo, evaluación y enunciado del proyecto
├── sesion-01/ .. sesion-17/   ← una carpeta por sesión
│   ├── README.md              ← tema, fechas y contenido de la sesión
│   ├── codigo/                ← código base y soluciones de referencia
│   └── material/               ← diagramas, guías de taller, enunciados
```

## Herramientas del curso

VS Code, navegador (DevTools), Postman, terminal/consola, Git/GitHub, Docker.
