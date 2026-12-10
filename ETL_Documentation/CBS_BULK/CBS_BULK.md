# ETL Pipeline: CBS_BULK

## 1. Overview
- Source file: `src/Scripts/CBS_BULK.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `collections`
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
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `re`
- `sys`

## 3. Functions and classes
- Function: `main`
- Function: `parse_financial_amount`

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `count`
- **AGGREGATE**: `df_raw_datalake.groupBy`
- **AGGREGATE**: `file_count_df.agg`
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
- `src/Scripts/CBS_BULK.py`

## 6. Diagrams
- Flowchart: `CBS_BULK_flow.mmd`
- Dependencies: `CBS_BULK_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
