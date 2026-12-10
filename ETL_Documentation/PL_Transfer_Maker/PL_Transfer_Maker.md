# ETL Pipeline: PL_Transfer_Maker

## 1. Overview
- Source file: `src/Scripts/PL_Transfer_Maker.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `common.Precheck`
- `common.check_monthend`
- `common.constants`
- `common.createSpark`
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
- `py4j.java_gateway`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `re`
- `sys`

## 3. Functions and classes
- Function: `main`
- Function: `transfer`

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `df_with_all_branches.groupBy`
- **AGGREGATE**: `df_with_circle.groupBy`
- **AGGREGATE**: `df_without_circle.groupBy`
- **AGGREGATE**: `transaction_balance.groupBy`
- **CACHE**: `df_gl_balance_final.cache`
- **FILTER**: `df_gl.filter`
- **FILTER**: `filter`
- **JOIN**: `df_gl_balance_final.join`
- **READ**: `load`
- **SELECT**: `df_gl.select`
- **SELECT**: `df_with_all_PL.select`
- **SELECT**: `df_with_circle.select`
- **SELECT**: `df_without_circle.select`
- **SELECT**: `res.select`
- **SELECT**: `select`

## 5. Dependency files
- `src/Scripts/PL_Transfer_Maker.py`

## 6. Diagrams
- Flowchart: `PL_Transfer_Maker_flow.mmd`
- Dependencies: `PL_Transfer_Maker_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
