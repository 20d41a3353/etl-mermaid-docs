# ETL Pipeline: GLIF_data_transfer

## 1. Overview
- Source file: `src/Scripts/GLIF_data_transfer.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.PPF_FCNB`
- `common.batch_journal_id`
- `common.check_monthend`
- `common.constants`
- `common.createSpark`
- `common.dateUtil`
- `common.fileUtil`
- `common.log_etl_modified`
- `common.logger`
- `common.processRun`
- `common.properties`
- `common.provision`
- `common.read_write_oracle`
- `datetime`
- `delta.tables`
- `pyspark.sql`
- `pyspark.sql.functions`
- `pyspark.sql.types`
- `sys`

## 3. Functions and classes
- No functions detected

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `df_5_base.groupBy`
- **AGGREGATE**: `df_5_final.count`
- **AGGREGATE**: `opening_balance_df.groupBy`
- **AGGREGATE**: `sum`
- **CACHE**: `base_df.cache`
- **CACHE**: `closing_balance_df.cache`
- **CACHE**: `opening_balance_df.cache`
- **FILTER**: `base_df.filter`
- **FILTER**: `filter`
- **FILTER**: `fwd_base_df.filter`
- **FILTER**: `rule_78_base.filter`
- **JOIN**: `base_df.join`
- **JOIN**: `final_df.join`
- **JOIN**: `join`
- **READ**: `load`
- **SELECT**: `circle_profit.select`
- **SELECT**: `df_5_final.select`
- **SELECT**: `df_78_final.select`
- **SELECT**: `df_circle_final.select`
- **SELECT**: `df_converted.select`
- **SELECT**: `df_general_final.select`
- **SELECT**: `interest_date.select`
- **SELECT**: `opening_balance_df.select`
- **SELECT**: `select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/GLIF_data_transfer.py`

## 6. Diagrams
- Flowchart: `GLIF_data_transfer_flow.mmd`
- Dependencies: `GLIF_data_transfer_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
