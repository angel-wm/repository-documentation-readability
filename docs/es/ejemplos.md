# Ejemplos de legibilidad antes y después

[README en español](../../README.es.md) · [Guía de legibilidad](guia.md) · [Ejemplos originales en inglés](../../examples/before-after.md)

Estos casos ficticios muestran cómo aplicar la guía a un procedimiento, un diagrama y una página de recuperación.

## Ejemplo 1. Organizar una importación

**Antes.** Un mismo párrafo describe qué importa Data Relay, qué versión de Python necesita, dónde se configuran las credenciales, qué columnas exige, cómo se ejecuta y qué significan los códigos de salida.

**Después.** Data Relay valida un CSV de proveedor y escribe las filas aceptadas en el almacén analítico. Repetir la importación del mismo archivo conserva la unicidad por `vendor_id + recorded_at`.

Instala Python 3.12, configura las credenciales del almacén en el entorno y prepara un CSV con las columnas siguientes.

| Columna | Significado |
| --- | --- |
| `vendor_id` | Identificador del proveedor |
| `recorded_at` | Fecha y hora en la fuente |
| `amount` | Importe importado |

1. Ejecuta el comando del ejemplo.

   ```powershell
   python -m relay.import_file .\data\vendor.csv
   ```

2. Revisa el código de salida.
3. Si hay filas rechazadas, consulta `reports/rejected.csv`.

| Resultado | Código de salida | Efecto |
| --- | ---: | --- |
| Todas las filas se aceptaron | `0` | Las filas aceptadas se escriben. |
| Se rechazó al menos una fila | `2` | Las filas aceptadas se escriben y las rechazadas quedan en el informe. |

Separar la orientación, los requisitos, los pasos y los resultados permite consultar uno de ellos sin extraerlo del párrafo original.

## Ejemplo 2. Simplificar una secuencia de instalación

**Antes.** Un diagrama con varios nodos repite siete pasos lineales y solo se bifurca tras la comprobación de estado.

**Después.**

1. Clona el repositorio.
2. Instala las dependencias.
3. Copia el archivo de entorno.
4. Añade las credenciales requeridas.
5. Ejecuta la migración de la base de datos.
6. Inicia la aplicación.
7. Abre el endpoint de estado.

Si la comprobación pasa, comienza a desarrollar. Si falla, revisa el registro de arranque, corrige el entorno o las credenciales y vuelve a intentarlo.

La lista permite recorrer o copiar el procedimiento directamente. Un diagrama de decisión puede servir si aparecen varias rutas de recuperación diferenciadas.

## Ejemplo 3. Estructurar una recuperación

**Antes.** Un párrafo mezcla el significado del código de salida `2`, la corrección de filas rechazadas y la búsqueda del informe.

**Después.** Si Data Relay termina con el código `2`, las filas aceptadas ya están en el almacén. Repetir la importación conserva la unicidad de las claves `vendor_id + recorded_at` que no cambiaron.

| Síntoma | Causa probable | Acción | Cómo verificar |
| --- | --- | --- | --- |
| El informe muestra filas rechazadas | Valores de origen inválidos | Corrige el CSV según los motivos de `reports/rejected.csv` y repite la importación | El código `0` indica que se aceptaron todas las filas |
| No encuentras el informe | Estás en otro directorio | Localiza el directorio desde el que se ejecutó la importación | Abre `reports/rejected.csv` desde allí |

El lector sabe qué se guardó antes de reintentar y puede elegir el paso adecuado según encuentre o no el informe.
