# ETL Pipeline: Difference

## 1. Overview
- Source file: `src/Scripts/Difference.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.cgl_suspense_report`
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.logger`
- `common.processRun`
- `common.properties`
- `common.read_write_oracle`
- `confluent_kafka`
- `datetime`
- `delta.tables`
- `math`
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `sys`
- `traceback`

## 3. Functions and classes
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `count`
- **AGGREGATE**: `final_df.groupBy`
- **AGGREGATE**: `nested_summary.groupBy`
- **AGGREGATE**: `sum`
- **AGGREGATE**: `union_df.groupBy`
- **CACHE**: `df_split.cache`
- **CACHE**: `final_df.cache`
- **FILTER**: `df_validated_branch.filter`
- **FILTER**: `filter`
- **JOIN**: `df_raw.join`
- **JOIN**: `final_df.join`
- **READ**: `load`
- **SELECT**: `cgl_list.select`
- **SELECT**: `df_cbs.select`
- **SELECT**: `df_gl.select`
- **SELECT**: `df_prev.select`
- **SELECT**: `final_df.select`
- **SELECT**: `select`
- **SELECT**: `summary.select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/Difference.py`

## 6. Diagrams
- Flowchart: `Difference_flow.mmd`
- Dependencies: `Difference_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
