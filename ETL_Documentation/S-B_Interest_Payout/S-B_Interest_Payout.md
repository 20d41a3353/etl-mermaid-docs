# ETL Pipeline: S-B_Interest_Payout

## 1. Overview
- Source file: `src/Scripts/S-B_Interest_Payout.py`
- Analyzed files: 1
- Analysis type: Static Python AST analysis

## 2. Python imports
- `common.createSpark`
- `common.create_path_if_not_exists`
- `common.dateUtil`
- `common.fileUtil`
- `common.read_write_oracle`
- `datetime`
- `logging`

## 3. Functions and classes
- Function: `main`

## 4. Detected ETL operations
- **AGGREGATE**: `records.count`

## 5. Dependency files
- `src/Scripts/S-B_Interest_Payout.py`

## 6. Diagrams
- Flowchart: `S-B_Interest_Payout_flow.mmd`
- Dependencies: `S-B_Interest_Payout_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
