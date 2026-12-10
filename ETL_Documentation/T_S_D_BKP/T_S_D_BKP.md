# ETL Pipeline: T_S_D_BKP

## 1. Overview
- Source file: `src/Scripts/T_S_D_BKP.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.fileUtil`
- `common.processRun`
- `datetime`
- `pyspark.sql.functions`
- `sys`

## 3. Functions and classes
- Function: `generate_technical_suspense_report`
- Function: `main`
- Function: `path_builder`

## 4. Detected ETL operations
- **AGGREGATE**: `agg`
- **AGGREGATE**: `base_df.groupBy`
- **AGGREGATE**: `batch_df.groupBy`
- **AGGREGATE**: `batch_report_df.count`
- **AGGREGATE**: `journal_df.groupBy`
- **AGGREGATE**: `journal_report_df.count`
- **CACHE**: `cache`
- **FILTER**: `branch_df.filter`
- **FILTER**: `branch_ts_df.filter`
- **FILTER**: `filter`
- **FILTER**: `source_df.filter`
- **READ**: `load`
- **SELECT**: `select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/T_S_D_BKP.py`

## 6. Diagrams
- Flowchart: `T_S_D_BKP_flow.mmd`
- Dependencies: `T_S_D_BKP_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
