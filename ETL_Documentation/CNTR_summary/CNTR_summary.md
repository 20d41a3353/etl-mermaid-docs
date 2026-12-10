# ETL Pipeline: CNTR_summary

## 1. Overview
- Source file: `src/Scripts/CNTR_summary.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.cgl_suspense_tracker`
- `common.constants`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.processRun`
- `common.properties`
- `common.read_write_oracle`
- `datetime`
- `pyspark.sql`
- `pyspark.sql.functions`
- `sys`
- `traceback`

## 3. Functions and classes
- Function: `main`

## 4. Detected ETL operations
- **SELECT**: `result_df.select`
- **SELECT**: `summary_df.select`

## 5. Dependency files
- `src/Scripts/CNTR_summary.py`

## 6. Diagrams
- Flowchart: `CNTR_summary_flow.mmd`
- Dependencies: `CNTR_summary_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
