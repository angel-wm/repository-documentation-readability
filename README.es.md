# Repository Documentation Readability (RDR)

[English](README.md) · **Español**

[![Última versión publicada](https://img.shields.io/github/v/release/angel-wm/repository-documentation-readability?logo=github)](https://github.com/angel-wm/repository-documentation-readability/releases/latest) [![Licencia CC0-1.0](https://img.shields.io/badge/Licencia-CC0--1.0-blue)](LICENSE) [![Skill de RDR para agentes](https://img.shields.io/badge/Agent_Skill-RDR-6E56CF)](skills/repository-documentation-readability/SKILL.md)

Guía práctica para que la documentación de un repositorio sea clara, fácil de recorrer y cómoda de leer también desde un teléfono.

El proyecto se centra en la presentación de la documentación técnica. Explica cómo presentar ideas difíciles con precisión, organizar un README para que el lector avance por niveles de detalle y elegir entre prosa, tablas, procedimientos, bloques de código, árboles de archivos y diagramas Mermaid.

Está dirigida a quienes mantienen repositorios, desarrollan software, redactan documentación técnica o trabajan con asistentes de IA. Las especificaciones, las fuentes autorizadas y las estructuras requeridas por cada proyecto tienen prioridad.

## Documentación en español

| Qué quieres hacer | Documento |
| --- | --- |
| Redactar, reorganizar o revisar documentación técnica | [Guía de legibilidad](docs/es/guia.md) |
| Ver cómo reorganizar un procedimiento, simplificar un diagrama o documentar una recuperación | [Ejemplos de antes y después](docs/es/ejemplos.md) |

La guía aborda la intención del lector, los requisitos previos, la selección del formato, los enlaces y la navegación, la accesibilidad y la verificación de ejemplos. Incluye una [lista de revisión](docs/es/guia.md#lista-de-revisión) para comprobar el resultado. El [original en inglés](GUIDE.md) y sus [ejemplos](examples/before-after.md) son las referencias canónicas del repositorio.

## Skill para asistentes de IA

El repositorio incluye una [skill instalable](skills/repository-documentation-readability/) para tareas recurrentes de documentación asistida por IA. Sus recursos están en inglés y se consultan de forma progresiva.

- `SKILL.md` contiene las reglas operativas que se aplican a las tareas habituales.
- `references/GUIDE.md` permite consultar secciones concretas o toda la guía cuando una tarea lo requiere.
- `references/before-after.md` incluye ejemplos resueltos para las tareas en las que aportan contexto.

### Instalarla en otro repositorio

Para que Codex use la skill dentro de un repositorio, copia el **directorio completo** `skills/repository-documentation-readability/` de este proyecto a `.agents/skills/repository-documentation-readability/` en el repositorio de destino.

```text
tu-repositorio/
└── .agents/
    └── skills/
        └── repository-documentation-readability/
            ├── SKILL.md
            └── references/
                ├── GUIDE.md
                └── before-after.md
```

Copia también `references/`. Esos archivos permiten que la skill instalada se use por sí sola cuando haga falta consultar la guía o los ejemplos.

Una vez instalada, prueba «Aplica RDR para revisar este README». La descripción de la skill incluye la sigla RDR. Para invocarla de forma explícita usa `$repository-documentation-readability`.

## Usar la guía desde otro repositorio

Para una tarea puntual sin instalación, basta indicar al lector qué guía debe usar. Una instrucción breve permite indicar el alcance.

> Lee y aplica la Guía de legibilidad de la documentación del repositorio para orientar la presentación en esta tarea. Conserva los significados, las especificaciones y las estructuras requeridas por el proyecto.

Puedes enlazar a la [guía en español](docs/es/guia.md) o al [original en inglés](https://github.com/angel-wm/repository-documentation-readability/blob/main/GUIDE.md). Usa `main` para seguir la versión en desarrollo. Cuando necesites una referencia reproducible, usa la etiqueta de una release que contenga el documento que vas a citar. Mantén la guía en su repositorio de origen salvo que otro proyecto necesite una copia local.

## Relación con otras prácticas de documentación

La guía reúne prácticas compatibles de Diátaxis, Standard Readme, The Good Docs Project y otras referencias de redacción técnica. Su alcance es la presentación de información técnica para que se pueda entender, recorrer y usar con el mismo rigor en pantallas estrechas y anchas. Consulta las [influencias y límites](docs/es/guia.md#influencias-y-límites).

## Mantenimiento de la skill

Para mantener la skill, edita la guía y los ejemplos originales en inglés. Con Python 3.10 o posterior, ejecuta `python scripts/validate.py --sync` para regenerar las copias con sus rutas locales. Antes de publicar, ejecuta `python scripts/validate.py` para detectar diferencias, enlaces locales en línea rotos, secciones ausentes y bloques de código sin cerrar. La comprobación funciona sin conexión y sin modificar archivos. Usar la skill no requiere Python.

## Estado

La guía define la versión **0.3** en `main`. Las etiquetas Git y las releases identifican versiones fijas. La rama `main` puede seguir cambiando después de publicar una release.

Para sugerir una corrección o mejora, [abre un issue en GitHub](https://github.com/angel-wm/repository-documentation-readability/issues).

## Licencia

El material original de este repositorio se dedica al dominio público mediante [CC0-1.0](LICENSE). Las referencias externas conservan sus propios términos.
