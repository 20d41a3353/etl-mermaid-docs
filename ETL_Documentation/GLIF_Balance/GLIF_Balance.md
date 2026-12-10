# ETL Pipeline: GLIF_Balance

## 1. Overview
- Source file: `src/Scripts/GLIF_Balance.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `builtins`
- `common.PPF_FCNB`
- `common.Precheck`
- `common.batch_journal_id`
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
- `common.provision`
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
- **AGGREGATE**: `agg`
- **AGGREGATE**: `combined_df.groupBy`
- **AGGREGATE**: `count`
- **AGGREGATE**: `df_validated.groupBy`
- **AGGREGATE**: `df_with_signed_amount.groupBy`
- **AGGREGATE**: `dl_df.groupBy`
- **AGGREGATE**: `groupBy`
- **AGGREGATE**: `result_net1.groupBy`
- **AGGREGATE**: `sum`
- **CACHE**: `df_final_schema.cache`
- **CACHE**: `df_gl_balance_final.cache`
- **FILTER**: `df_raw.filter`
- **FILTER**: `df_validated_branch.filter`
- **FILTER**: `df_validated_currency.where`
- **FILTER**: `filter`
- **FILTER**: `new_result.filter`
- **JOIN**: `df_final_schema.join`
- **JOIN**: `df_gl_balance_final.join`
- **JOIN**: `df_valid_branches.join`
- **JOIN**: `df_valid_currency.join`
- **JOIN**: `join`
- **READ**: `load`
- **SELECT**: `balance_df.select`
- **SELECT**: `branch_list.select`
- **SELECT**: `currency_list.select`
- **SELECT**: `df_converted.select`
- **SELECT**: `df_gl.select`
- **SELECT**: `df_mapped.select`
- **SELECT**: `final_aggregated_df.select`
- **SELECT**: `gl_yesterday.select`
- **SELECT**: `master_cgl_list.select`
- **SELECT**: `processed_df.select`
- **SELECT**: `provision_file_type.select`
- **SELECT**: `select`
- **WRITE**: `out_stream.write`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/GLIF_Balance.py`

## 6. Diagrams
- Flowchart: `GLIF_Balance_flow.mmd`
- Dependencies: `GLIF_Balance_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
