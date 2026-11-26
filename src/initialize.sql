-- SQL reference template only; the bundle initialization job runs
-- src/initialize.py and passes project_name/catalog as task parameters.
-- Replace <catalog> and <project_name> before running this SQL manually.
CREATE SCHEMA IF NOT EXISTS `<catalog>`.`<project_name>`;
CREATE VOLUME IF NOT EXISTS `<catalog>`.`<project_name>`.landing;
CREATE VOLUME IF NOT EXISTS `<catalog>`.`<project_name>`.metadata;
CREATE VOLUME IF NOT EXISTS `<catalog>`.`<project_name>`.sandbox;
CREATE SCHEMA IF NOT EXISTS `<catalog>`.`<project_name>_bronze`;
CREATE SCHEMA IF NOT EXISTS `<catalog>`.`<project_name>_silver`;
CREATE SCHEMA IF NOT EXISTS `<catalog>`.`<project_name>_gold`;
