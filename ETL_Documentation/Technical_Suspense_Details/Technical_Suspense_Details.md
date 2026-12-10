# ETL Pipeline: Technical_Suspense_Details

## 1. Overview
- Source file: `src/Scripts/Technical_Suspense_Details.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.processRun`
- `datetime`
- `pyspark.sql.functions`
- `sys`

## 3. Functions and classes
- Function: `generate_ciba_details_report`
- Function: `generate_technical_suspense_report`
- Function: `main`
- Function: `path_builder`

## 4. Detected ETL operations
- **AGGREGATE**: `agg`
- **AGGREGATE**: `batch_df.groupBy`
- **AGGREGATE**: `journal_df.groupBy`
- **AGGREGATE**: `unbalanced_journals.groupBy`
- **CACHE**: `base_df.cache`
- **CACHE**: `unbalanced_batches_df.cache`
- **CACHE**: `unbalanced_journals_df.cache`
- **FILTER**: `base_df.filter`
- **FILTER**: `filter`
- **FILTER**: `unbalanced_batches_df.filter`
- **FILTER**: `unbalanced_journals_df.filter`
- **JOIN**: `unbalanced_journals.join`
- **READ**: `load`
- **SELECT**: `select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/Technical_Suspense_Details.py`

## 6. Diagrams
- Flowchart: `Technical_Suspense_Details_flow.mmd`
- Dependencies: `Technical_Suspense_Details_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
