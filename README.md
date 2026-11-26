# Base Databricks project bundle

Plantilla reutilizable para crear bundles derivados de Databricks. Antes de desplegar, define un único **nombre de proyecto** (`project_name`): el bundle, el job de inicialización, los schemas y los volúmenes harán referencia a ese nombre.

## Qué crea

En un catálogo existente de Unity Catalog, la inicialización crea:

- Un schema raíz llamado `<project_name>`, con los volúmenes `landing`, `metadata` y `sandbox`.
- Los schemas `<project_name>_bronze`, `<project_name>_silver` y `<project_name>_gold`.
- Un job cuyo nombre incluye el target y el nombre del proyecto.
- El despliegue del bundle con `project_name` como nombre de bundle.

El catálogo debe existir previamente y la identidad de despliegue necesita permisos para crear schemas y volúmenes. Esta plantilla no crea catálogos ni configura permisos.

## Personalizar el nombre del proyecto

El nombre se define en `databricks.yml`, bajo `variables.project_name`. El valor predeterminado es `project_base`. Cámbialo para el proyecto derivado, o pásalo en cada comando CLI:

```yaml
variables:
  project_name:
    default: ventas
```

El identificador debe comenzar con una letra o `_` y contener solo letras, números y `_`. Usa el mismo valor en tus notebooks y recursos nuevos. Para mantener los despliegues consistentes, referencia `${var.project_name}` en los nombres de recursos y usa `<project_name>` como prefijo de schemas/paths donde corresponda.

## Despliegue con Databricks CLI

Instala y configura Databricks CLI con el workspace y la autenticación que usarás. Sustituye los valores de ejemplo por el proyecto, catálogo y SQL warehouse existentes:

```bash
databricks bundle validate \
  --var="project_name=ventas,catalog=workspace,warehouse_id=<SQL_WAREHOUSE_ID>"

databricks bundle deploy \
  --var="project_name=ventas,catalog=workspace,warehouse_id=<SQL_WAREHOUSE_ID>"

databricks bundle run initialize_foundation \
  --var="project_name=ventas,catalog=workspace,warehouse_id=<SQL_WAREHOUSE_ID>"
```

`deploy` publica la definición del job y `run` ejecuta la inicialización. La inicialización recibe el catálogo y el nombre mediante parámetros del notebook; no es necesario editar `src/initialize.py` para cada proyecto. El target `dev` está configurado como despliegue de desarrollo.

## Ejecución manual del notebook

También puedes importar `src/initialize.py` al workspace y ejecutarlo en compute disponible. Define los widgets `catalog` y `project_name` antes de correrlo; sus valores iniciales (`workspace` y `project_base`) sirven como ejemplo.

## Agregar recursos en un bundle derivado

- Define recursos nuevos bajo `resources/` para que se incluyan automáticamente.
- Usa `${var.project_name}` para nombres de jobs, pipelines y otros recursos que admitan interpolación de bundles. Incluye `${bundle.target}` cuando necesites separar recursos por entorno.
- Usa el catálogo `${var.catalog}` y construye schemas y paths a partir de `${var.project_name}`; los datos inicializados están bajo `/Volumes/<catalog>/<project_name>/`.
- Si un recurso requiere una variable adicional, declárala en `databricks.yml` y documenta su valor.
- Revisa permisos, rutas, cuotas y compatibilidad de cada workspace antes de desplegar.

`src/initialize.sql` es solo una referencia para ejecución manual: reemplaza `<catalog>` y `<project_name>` antes de ejecutarla. El job del bundle utiliza el notebook parametrizado, no ese SQL.

## Estructura

- `databricks.yml`: nombre y variables del bundle, más el target `dev`.
- `resources/init.yml`: job de inicialización.
- `src/initialize.py`: crea schemas y volúmenes usando los parámetros del proyecto.
- `src/initialize.sql`: equivalente de referencia para personalización/ejecución manual.
