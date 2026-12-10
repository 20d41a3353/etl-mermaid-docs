# ETL Pipeline: Transactions_wise

## 1. Overview
- Source file: `src/Scripts/Transactions_wise.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `datetime`
- `pyspark.sql`
- `pyspark.sql.functions`
- `sys`

## 3. Functions and classes
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `F.sum`
- **AGGREGATE**: `GLIF_TXNS.groupBy`
- **AGGREGATE**: `agg`
- **READ**: `load`
- **SELECT**: `select`
- **WRITE**: `save`

## 5. Dependency files
- `src/Scripts/Transactions_wise.py`

## 6. Diagrams
- Flowchart: `Transactions_wise_flow.mmd`
- Dependencies: `Transactions_wise_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
