# ETL Pipeline: BGL_pipeline

## 1. Overview
- Source file: `src/Scripts/BGL_pipeline.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.constants`
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `common.pattern`
- `common.processRun`
- `common.read_write_oracle`
- `datetime`
- `delta.tables`
- `os`
- `pathlib`
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `re`
- `sys`

## 3. Functions and classes
- Function: `get_last_processed_date`
- Function: `is_processed`
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `agg`
- **AGGREGATE**: `groupBy`
- **AGGREGATE**: `parsed_df.count`
- **AGGREGATE**: `sum`
- **CACHE**: `parsed_df.cache`
- **CACHE**: `summary_df.cache`
- **READ**: `load`
- **SELECT**: `file_df.select`
- **SELECT**: `select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/BGL_pipeline.py`

## 6. Diagrams
- Flowchart: `BGL_pipeline_flow.mmd`
- Dependencies: `BGL_pipeline_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
