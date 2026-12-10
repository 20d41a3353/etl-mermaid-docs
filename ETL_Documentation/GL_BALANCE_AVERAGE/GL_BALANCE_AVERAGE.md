# ETL Pipeline: GL_BALANCE_AVERAGE

## 1. Overview
- Source file: `src/Scripts/GL_BALANCE_AVERAGE.py`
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
- `common.read_write_oracle`
- `common.sql_deletion`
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

## 4. Detected ETL operations
- **AGGREGATE**: `balance_df.count`
- **AGGREGATE**: `today_gl_df.count`
- **CACHE**: `balance_df.cache`
- **CACHE**: `today_gl_df.cache`
- **CACHE**: `yester_avg_gl.cache`
- **FILTER**: `filter`
- **JOIN**: `final_df.join`
- **JOIN**: `today_gl_df.join`
- **READ**: `load`
- **SELECT**: `df_converted.select`
- **SELECT**: `select`
- **SELECT**: `today_gl_df.select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/GL_BALANCE_AVERAGE.py`

## 6. Diagrams
- Flowchart: `GL_BALANCE_AVERAGE_flow.mmd`
- Dependencies: `GL_BALANCE_AVERAGE_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
