# ETL Pipeline: INTR_summary

## 1. Overview
- Source file: `src/Scripts/INTR_summary.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.constants`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.processRun`
- `common.properties`
- `datetime`
- `pyspark.sql`
- `pyspark.sql.functions`
- `sys`
- `traceback`

## 3. Functions and classes
- Function: `main`

## 4. Detected ETL operations
- **READ**: `spark.read.jdbc`
- **SELECT**: `result_df.select`
- **SELECT**: `summary_df.select`

## 5. Dependency files
- `src/Scripts/INTR_summary.py`

## 6. Diagrams
- Flowchart: `INTR_summary_flow.mmd`
- Dependencies: `INTR_summary_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
