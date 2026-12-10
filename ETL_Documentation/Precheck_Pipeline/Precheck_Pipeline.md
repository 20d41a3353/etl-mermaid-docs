# ETL Pipeline: Precheck_Pipeline

## 1. Overview
- Source file: `src/Scripts/Precheck_Pipeline.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.check_monthend`
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.difference__migration`
- `common.fileUtil`
- `common.glif_balance_migration`
- `common.log_etl_modified`
- `common.logger`
- `common.processRun`
- `common.properties`
- `common.utilites`
- `datetime`
- `logging`
- `os`
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `sys`

## 3. Functions and classes
- Function: `create_manifest`
- Function: `delta_table_exists`
- Function: `main`
- Function: `run_currency_precheck_monthend`
- Function: `run_pipeline_precheck`

## 4. Detected ETL operations
- **FILTER**: `delta_df.filter`
- **READ**: `load`
- **SELECT**: `select`
- **WRITE**: `f.write`

## 5. Dependency files
- `src/Scripts/Precheck_Pipeline.py`

## 6. Diagrams
- Flowchart: `Precheck_Pipeline_flow.mmd`
- Dependencies: `Precheck_Pipeline_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
