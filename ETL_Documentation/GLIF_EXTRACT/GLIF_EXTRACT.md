# ETL Pipeline: GLIF_EXTRACT

## 1. Overview
- Source file: `src/Scripts/GLIF_EXTRACT.py`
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
- **FILTER**: `filter`
- **READ**: `load`

## 5. Dependency files
- `src/Scripts/GLIF_EXTRACT.py`

## 6. Diagrams
- Flowchart: `GLIF_EXTRACT_flow.mmd`
- Dependencies: `GLIF_EXTRACT_dependencies.mmd`

## 7. Limitations
- Static analysis does not execute ETL code.
- Dynamic imports and runtime-generated calls may not be detected.
- Detected operations are indicators, not proof of execution order.
- Business rules require further code-level interpretation.
