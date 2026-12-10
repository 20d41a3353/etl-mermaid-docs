# ETL Pipeline: Product_wise

## 1. Overview
- Source file: `src/Scripts/Product_wise.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.branch_util`
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `common.report_generation_mapping`
- `datetime`
- `pyspark.sql`
- `pyspark.sql.functions`
- `sys`

## 3. Functions and classes
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `agg`
- **AGGREGATE**: `filtered_df.groupBy`
- **CACHE**: `BOR_data.cache`
- **CACHE**: `INV_data.cache`
- **CACHE**: `filtered_df.cache`
- **CACHE**: `final_df.cache`
- **JOIN**: `circle_mapped_df.join`
- **JOIN**: `transformed_df.join`
- **READ**: `load`
- **SELECT**: `cgl_dict.select`
- **SELECT**: `select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/Product_wise.py`

## 6. Diagrams
- Flowchart: `Product_wise_flow.mmd`
- Dependencies: `Product_wise_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
