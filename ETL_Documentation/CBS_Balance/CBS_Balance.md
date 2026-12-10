# ETL Pipeline: CBS_Balance

## 1. Overview
- Source file: `src/Scripts/CBS_Balance.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.constants`
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `common.logger`
- `common.processRun`
- `common.properties`
- `common.utilites`
- `concurrent.futures`
- `datetime`
- `delta.tables`
- `logging`
- `os`
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `pyspark.storagelevel`
- `sys`

## 3. Functions and classes
- Function: `bortogl`
- Function: `glcccta`
- Function: `glccgen`
- Function: `glccinv`
- Function: `invtogl`
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `F.count`
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `final_df.groupBy`
- **READ**: `load`
- **SELECT**: `df_mapped.select`
- **SELECT**: `final_result_df.select`
- **SELECT**: `select`
- **WRITE**: `out_stream.write`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/CBS_Balance.py`

## 6. Diagrams
- Flowchart: `CBS_Balance_flow.mmd`
- Dependencies: `CBS_Balance_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
