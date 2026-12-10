# ETL Pipeline: test_tfs

## 1. Overview
- Source file: `src/Scripts/test_tfs.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `collections`
- `common.PPF_FCNB`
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
- No functions detected

## 4. Detected ETL operations
- No recognized ETL operations detected

## 5. Dependency files
- `src/Scripts/test_tfs.py`

## 6. Diagrams
- Flowchart: `test_tfs_flow.mmd`
- Dependencies: `test_tfs_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
