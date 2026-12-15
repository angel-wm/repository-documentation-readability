# Guía de legibilidad de la documentación del repositorio

[README en español](../../README.es.md) · [Guía completa en inglés](../../GUIDE.md)

**Versión de la guía: 0.3.** Esta adaptación en español recoge los criterios de presentación y revisión del documento original. Aplica primero las especificaciones, las estructuras requeridas y las fuentes autorizadas del proyecto. Luego organiza el texto para facilitar la tarea del lector.

- [Intención y audiencia](#intención-y-audiencia)
- [Precisión técnica](#precisión-técnica)
- [Formato y niveles de detalle](#formato-y-niveles-de-detalle)
- [Navegación y accesibilidad](#navegación-y-accesibilidad)
- [Procedimientos y recuperación](#procedimientos-y-recuperación)
- [Diagramas Mermaid](#diagramas-mermaid)
- [README y documentación del repositorio](#readme-y-documentación-del-repositorio)
- [Lista de revisión](#lista-de-revisión)

## Intención y audiencia

Antes de elegir un formato, identifica la tarea que motivó la consulta. El modelo de [Diátaxis](https://diataxis.fr/) permite distinguir cuatro necesidades y puedes aplicarlo sin reorganizar todo el repositorio.

| Si el lector quiere… | Prepara… | Dale prioridad a… |
| --- | --- | --- |
| Aprender haciendo | Un tutorial | Secuencia guiada, ejemplo concreto y progreso visible |
| Completar una tarea | Un procedimiento | Requisitos previos, pasos y verificación |
| Consultar datos exactos | Una referencia | Campos, estados, comandos y valores localizables |
| Entender cómo o por qué funciona | Una explicación | Relaciones, decisiones y ejemplos |

Un documento puede resolver necesidades distintas en secciones diferenciadas. Presenta el estado, la compatibilidad, la evidencia y las releases donde ayuden a la tarea correspondiente. Por ejemplo, pon una compatibilidad obligatoria antes del primer paso que dependa de ella.

Explica para quién sirve la documentación, qué problema aborda, qué herramientas o permisos requiere y dónde seguir si el caso queda fuera del alcance. Adapta esta información al punto en el que evita dudas. En un tutorial, aclara qué conocimientos se presuponen y qué aprenderá el usuario.

## Precisión técnica

Conserva contratos, esquemas, nombres, valores y estructuras exigidas por el proyecto. Distingue una fuente autorizada de un resumen, un ejemplo y una propuesta. Si una especificación requiere una tabla de cuatro columnas, mantén las cuatro y mejora el texto de sus celdas o la explicación cercana.

Introduce primero el propósito y un ejemplo mínimo. Define los términos cerca de su primer uso y explica las relaciones que necesita entender el lector. Añade después detalles de implementación y casos límite. Una explicación didáctica conserva las condiciones que cambian el resultado.

Trata cada comando, fragmento de configuración, ejemplo y salida como una afirmación técnica. Si el ejemplo es ejecutable, verifica la sintaxis, las rutas, los requisitos y el resultado cuando sea posible. Identifica el material ilustrativo y las comprobaciones que no se ejecutaron. Conserva la versión y el entorno cuando sean relevantes para interpretar un resultado.

## Formato y niveles de detalle

Elige la representación más sencilla que exprese la información necesaria.

| Información | Formato sugerido |
| --- | --- |
| Concepto, limitación o justificación | Prosa breve |
| Alternativas, propiedades, valores repetidos o correspondencias | Tabla Markdown |
| Pasos en orden | Lista numerada |
| Comandos, código, configuración o salida literal | Bloque de código |
| Directorios y archivos | Árbol de texto |
| Decisiones, dependencias o rutas alternativas | Diagrama de flujo |
| Estados y transiciones | Diagrama de estados |
| Interacciones entre participantes a lo largo del tiempo | Diagrama de secuencia |

Empieza con la orientación y el ejemplo más pequeño que sirva. Continúa con los conceptos necesarios y los detalles específicos de la tarea. Enlaza a la referencia completa, las decisiones o la evidencia cuando el lector las necesite. Mantén los requisitos, las limitaciones y los estados no admitidos antes de cualquier acción a la que afecten.

Usa tablas cuando permitan comparar o buscar información. Da a cada columna una función clara y reserva los párrafos para razonamientos que necesitan continuidad. Mantén celdas cortas y evita que información opcional alargue la tabla hasta volverla difícil de usar en el teléfono.

## Navegación y accesibilidad

Usa un encabezado de nivel uno para el título y niveles inferiores para secciones y subsecciones. Los encabezados deben anticipar la respuesta y servir como referencias estables. Un índice compensa su espacio cuando un documento largo ofrece varias rutas válidas de lectura.

Escribe enlaces descriptivos, por ejemplo «Parámetros del informe», para que su destino se entienda fuera de la frase. Usa enlaces relativos para archivos del repositorio cuando sea práctico y revisa los fragmentos de sección al renombrar encabezados. Comprueba que el documento siga siendo comprensible en Markdown plano.

- Da a cada imagen informativa un texto alternativo que explique qué aporta.
- Conserva en texto los resultados, pasos o relaciones esenciales que también aparezcan en una imagen.
- Usa etiquetas visibles junto con el color para comunicar estados.
- Publica los comandos y el código como texto que se pueda copiar.
- Usa términos constantes, define siglas cerca de su primer uso y señala si una instrucción presupone un sistema operativo, idioma o entorno.

En pantallas estrechas, revisa especialmente las tablas anchas, los diagramas horizontales, los bloques extensos y los encabezados que obligan a recorrer demasiado texto. En escritorio puedes aprovechar el espacio para comparar valores o representar relaciones. Comprueba que el resultado conserve su sentido en ambos casos.

## Procedimientos y recuperación

Pon primero el objetivo y los requisitos previos. Ordena los pasos según sus dependencias. Explica desde dónde se ejecuta cada comando cuando importe e indica cómo verificar el resultado. Si hay distintos caminos según el entorno o el resultado de un paso, separa las instrucciones para que se pueda elegir el camino correcto.

Distingue los comandos de su salida. Identifica los valores que el lector debe reemplazar. Usa el lenguaje del bloque de código que corresponda y coloca una nota de configuración cerca del paso en que se aplica.

Para documentar un fallo, parte de algo observable. Identifica una causa probable, da una acción concreta y explica cómo comprobar la recuperación. Si el fallo sigue sin corresponder a un caso conocido, indica qué evidencia consultar antes de probar otros cambios. El [ejemplo de una importación con filas rechazadas](ejemplos.md#ejemplo-3-estructurar-una-recuperación) muestra cómo hacerlo.

## Diagramas Mermaid

Usa un diagrama cuando ayude a entender relaciones que costaría explicar con una lista. Elige un tipo según la pregunta y dedica cada diagrama a una idea. Usa etiquetas cortas y deja los párrafos, condiciones complejas y limitaciones en el texto cercano.

- Un flujo con decisiones o dependencias puede usar un diagrama de flujo.
- Un ciclo de vida puede usar un diagrama de estados que muestre las transiciones.
- Un intercambio entre componentes puede usar un diagrama de secuencia que muestre quién actúa y en qué orden.
- Un procedimiento fundamentalmente lineal se puede seguir como lista numerada.

Elige la orientación que preserve el orden y la legibilidad del contenido. Una representación vertical suele funcionar bien en pantallas estrechas. Reserva una vista horizontal para relaciones cuyo sentido dependa de esa disposición. Si hay que explicar más de una pregunta, divide el diagrama o enlaza a una página más específica.

## README y documentación del repositorio

En la primera pantalla, explica qué es el proyecto, para quién sirve y cómo empezar. Incluye el ejemplo mínimo que permita evaluar su utilidad si el lector lo necesita. Un resumen de estado o una insignia puede ayudar cuando informa una comprobación o enlaza un recurso relevante.

Usa el README para orientar y dirigir a guías, referencias y evidencia por tarea. Asigna a cada documento una responsabilidad y enlaza a la fuente autorizada desde los resúmenes. Las afirmaciones que cambian con el tiempo son más fáciles de mantener cuando tienen un solo lugar de referencia.

Publica las instrucciones extensas, la arquitectura detallada y los registros de validación en sus propios documentos si desplazan la orientación inicial. Comprueba que las secciones importantes se puedan enlazar directamente y que cada documento cubra el alcance que anuncia.

## Problemas habituales y cómo corregirlos

| Si encuentras… | Prueba… |
| --- | --- |
| Un diagrama grande que enumera pasos | Una lista y un párrafo sobre la única bifurcación |
| Una imagen que contiene comandos | Un bloque de código copiable |
| Una tabla muy ancha con metadatos opcionales | Una tabla más enfocada y un enlace a la referencia |
| Un apartado que mezcla procedimiento, explicación y referencia | Encabezados por tarea o documentos enlazados |
| Mucha arquitectura antes de describir el problema | Una introducción breve y el ejemplo mínimo |
| Un enlace genérico o una instrucción comprensible solo al renderizar | Un enlace descriptivo y un equivalente en texto |
| Un ejemplo sin comprobar o una estructura que altera el contrato | Verificar el ejemplo y conservar los campos requeridos |

Los [ejemplos de antes y después](ejemplos.md) ilustran cómo cambiar la presentación sin perder significado.

## Lista de revisión

Conserva el idioma, el tono y las convenciones que ya funcionan. Si el texto cumple su propósito, déjalo intacto. Ordena los hallazgos por impacto y separa errores de sugerencias. Indica ubicación, consecuencia para el lector y corrección mínima.

Contrasta las afirmaciones con las fuentes pertinentes del proyecto. Distingue lo implementado de los planes y ejemplos. Señala qué datos importantes quedaron sin verificar y evita exponer credenciales.

- ¿Se entiende a quién le sirve el documento y qué puede hacer con él?
- ¿El significado técnico, los requisitos y las fuentes autorizadas siguen siendo correctos?
- ¿Están los requisitos previos y los límites antes de la acción que afectan?
- ¿Se distinguen explicación, pasos, valores de referencia y recuperación?
- ¿Se verificaron los enlaces, rutas, comandos y resultados que el texto afirma? ¿Quedó claro qué es ilustrativo?
- ¿El diagrama responde una pregunta concreta y mantiene la información esencial disponible en texto?
- ¿Se puede encontrar la respuesta desde el README y seguirla tanto en móvil como en escritorio?
- ¿Las afirmaciones que cambian remiten a la fuente que las mantiene?

## Influencias y límites

El original toma ideas de [Diátaxis](https://diataxis.fr/) para diagnosticar la intención, de [Write the Docs](https://www.writethedocs.org/guide/writing/docs-principles/) para evaluar el conjunto documental y de prácticas de README, redacción técnica, plantillas y accesibilidad para mejorar la presentación. Consulta la [relación completa de influencias en inglés](../../GUIDE.md#influences-and-boundaries). Los requisitos y las reglas de cada repositorio conservan su autoridad.
