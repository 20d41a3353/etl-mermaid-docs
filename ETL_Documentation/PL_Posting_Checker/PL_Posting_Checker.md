# ETL Pipeline: PL_Posting_Checker

## 1. Overview
- Source file: `src/Scripts/PL_Posting_Checker.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `common.Precheck`
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.logger`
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

## 4. Detected ETL operations
- **READ**: `load`
- **SELECT**: `source_df.select`

## 5. Dependency files
- `src/Scripts/PL_Posting_Checker.py`

## 6. Diagrams
- Flowchart: `PL_Posting_Checker_flow.mmd`
- Dependencies: `PL_Posting_Checker_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
