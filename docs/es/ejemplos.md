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

**Antes.** El texto menciona Redis, los registros y la carga de variables sin indicar qué síntoma justifica cada acción.

**Después.**

| Síntoma | Causa probable | Acción | Cómo verificar |
| --- | --- | --- | --- |
| El worker termina con un error de conexión a Redis | Redis está detenido | Inicia el servicio Redis configurado | Reintenta y comprueba que el error de conexión desapareció |
| El worker intenta conectarse al host equivocado | `REDIS_URL` es incorrecta | Corrige `REDIS_URL` en el entorno | Revisa el host activo sin exponer credenciales y reintenta |
| Los cambios del entorno se ignoran | La terminal conserva valores anteriores | Recarga el entorno o abre otra terminal | Inicia el worker y verifica que usa el valor actualizado |

Si el síntoma no coincide con ningún caso, revisa los registros de arranque antes de modificar más variables. Un worker saludable muestra el siguiente texto.

```text
ready
```

Al encadenar un síntoma observable, una corrección y una comprobación, el lector puede determinar si recuperó el servicio.
