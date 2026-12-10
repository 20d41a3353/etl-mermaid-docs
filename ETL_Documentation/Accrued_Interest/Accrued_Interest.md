# ETL Pipeline: Accrued_Interest

## 1. Overview
- Source file: `src/Scripts/Accrued_Interest.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `common.constants`
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.processRun`
- `common.properties`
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
- Function: `read_oracle`

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `groupBy`
- **AGGREGATE**: `raw_df.count`
- **AGGREGATE**: `result_df.count`
- **CACHE**: `head_cgl_map.cache`
- **CACHE**: `head_df.cache`
- **CACHE**: `result_df.cache`
- **FILTER**: `filter`
- **FILTER**: `head_cgl_map.filter`
- **JOIN**: `head_cgl_map.join`
- **JOIN**: `head_df.join`
- **JOIN**: `interbank_memo_cgl_map.join`
- **JOIN**: `join`
- **JOIN**: `parsed_df.join`
- **JOIN**: `result_df.join`
- **READ**: `load`
- **SELECT**: `accr_int_interbank.select`
- **SELECT**: `final_summary_df.select`
- **SELECT**: `head_cgl_map.select`
- **SELECT**: `select`

## 5. Dependency files
- `src/Scripts/Accrued_Interest.py`

## 6. Diagrams
- Flowchart: `Accrued_Interest_flow.mmd`
- Dependencies: `Accrued_Interest_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
