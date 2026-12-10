# ETL Pipeline: GLIF_BULK

## 1. Overview
- Source file: `src/Scripts/GLIF_BULK.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `collections`
- `common.check_monthend`
- `common.constants`
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.logger`
- `common.pattern`
- `common.processRun`
- `common.properties`
- `common.read_write_oracle`
- `concurrent.futures`
- `datetime`
- `delta.tables`
- `functools`
- `os`
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `re`
- `sys`

## 3. Functions and classes
- Function: `decode_signed_amount`
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `agg`
- **AGGREGATE**: `count`
- **AGGREGATE**: `df_raw.groupBy`
- **AGGREGATE**: `unmatched_files.count`
- **FILTER**: `comparison_df.filter`
- **JOIN**: `join`
- **READ**: `load`
- **SELECT**: `control_file_master_df.select`
- **SELECT**: `select`
- **SELECT**: `transformed_df.select`
- **WRITE**: `out_stream.write`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/GLIF_BULK.py`

## 6. Diagrams
- Flowchart: `GLIF_BULK_flow.mmd`
- Dependencies: `GLIF_BULK_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
