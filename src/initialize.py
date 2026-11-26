# Databricks notebook source
# Project-specific initialization notebook. Values are supplied by the bundle
# task parameters, and can also be edited before running this notebook manually.
import re

dbutils.widgets.text('catalog', 'workspace', 'Unity Catalog catalog')
dbutils.widgets.text('project_name', 'project_base', 'Project name')

CATALOG = dbutils.widgets.get('catalog').strip()
PROJECT_NAME = dbutils.widgets.get('project_name').strip()

# Keep identifiers safe for SQL interpolation and portable across workspaces.
for label, value in (('catalog', CATALOG), ('project_name', PROJECT_NAME)):
    if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', value):
        raise ValueError(
            f'Invalid {label} {value!r}. Use letters, numbers and underscores, '
            'and start with a letter or underscore.'
        )

schemas = (
    PROJECT_NAME,
    f'{PROJECT_NAME}_bronze',
    f'{PROJECT_NAME}_silver',
    f'{PROJECT_NAME}_gold',
)
for schema in schemas:
    spark.sql(f'CREATE SCHEMA IF NOT EXISTS `{CATALOG}`.`{schema}`')

for volume in ('landing', 'metadata', 'sandbox'):
    spark.sql(
        f'CREATE VOLUME IF NOT EXISTS `{CATALOG}`.`{PROJECT_NAME}`.`{volume}`'
    )

print(f'Project: {PROJECT_NAME}')
print(f'Landing: /Volumes/{CATALOG}/{PROJECT_NAME}/landing/')
print(f'Metadata: /Volumes/{CATALOG}/{PROJECT_NAME}/metadata/')
print(f'Sandbox: /Volumes/{CATALOG}/{PROJECT_NAME}/sandbox/')
print(f'Schemas: {", ".join(f"{CATALOG}.{schema}" for schema in schemas)}')
