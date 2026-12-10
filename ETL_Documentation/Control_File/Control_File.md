# ETL Pipeline: Control_File

## 1. Overview
- Source file: `src/Scripts/Control_File.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.logger`
- `common.processRun`
- `common.properties`
- `common.read_write_oracle`
- `common.utilites`
- `confluent_kafka`
- `datetime`
- `math`
- `os`
- `os.path`
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `re`
- `sys`
- `threading`
- `time`
- `traceback`

## 3. Functions and classes
- Function: `controllFile`
- Function: `controllfilebase`
- Function: `main`
- Function: `process_file_path`

## 4. Detected ETL operations
- **AGGREGATE**: `df.count`
- **AGGREGATE**: `file_master_df.count`
- **AGGREGATE**: `final_df.count`
- **AGGREGATE**: `result.count`
- **AGGREGATE**: `result_df.count`
- **CACHE**: `df.cache`
- **FILTER**: `df_raw.filter`
- **FILTER**: `result_df.filter`
- **JOIN**: `df_final.join`
- **READ**: `load`
- **SELECT**: `batch_df.select`
- **SELECT**: `file_master_df.select`
- **SELECT**: `file_stream.select`
- **SELECT**: `select`

## 5. Dependency files
- `src/Scripts/Control_File.py`

## 6. Diagrams
- Flowchart: `Control_File_flow.mmd`
- Dependencies: `Control_File_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
