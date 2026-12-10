# GLIF_EXTRACT

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/GLIF_EXTRACT.py"]
    N1["common/constants.py"]
    N2["common/createSpark.py"]
    N3["common/dateUtil.py"]
    N4["common/fileUtil.py"]
    N5["common/processRun.py"]
    N6["common/properties.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N3 --> N6
    N4 --> N3
    N4 --> N6
    N5 --> N6
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 ImportFrom"]
    N4["L4 ImportFrom"]
    N5["L5 Import"]
    N6["L6 ImportFrom"]
    N7["L7 ImportFrom"]
    N8["L8 ImportFrom"]
    N9["L9 ImportFrom"]
    N10["L10 ImportFrom"]
    N11["L11 Assign "]
    N12["L12 Assign "]
    N13["L13 Assign "]
    N14["L14 Assign "]
    N15["L15 Assign "]
    N16["L16 Assign "]
    N17["L17 Assign "]
    N18["L18 Assign "]
    N19["L19 Assign "]
    N20["L20 Assign "]
    N21["L21 Assign get_hdfs_base"]
    N22["L22 Assign "]
    N23["L40 FunctionDef path_builder"]
    N24["L41 Assign etl_date.strftime().upper_ etl_date.strftime"]
    N25["L42 Assign "]
    N26["L47 Assign etl_date.strftime"]
    N27["L48 Assign etl_date.strftime"]
    N28["L49 Assign "]
    N29["L53 Return "]
    N30["L56 FunctionDef generate_technical_suspense_report"]
    N31["L57 Assign path_builder"]
    N32["L58 Expr print"]
    N33["L59 Assign etl_date.strftime"]
    N34["L63 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N35["L69 Expr source_df.coalesce().write.csv_ source_df.coalesce"]
    N36["L72 Expr print"]
    N37["L77 FunctionDef main"]
    N38["L78 Assign create_spark_session"]
    N39["L79 Assign "]
    N40["L80 Expr gateway.org.apache.poi.util.IOUtils.setByteArrayMaxOverride"]
    N41["L81 Assign datetime"]
    N42["L82 Assign get_etl_date"]
    N43["L83 Assign "]
    N44["L85 Assign "]
    N45["L86 Assign etl_date.strftime"]
    N46["L87 Assign get_process_run_id_ len"]
    N47["L88 Expr print"]
    N48["L89 Expr generate_technical_suspense_report"]
    N49["L90 If condition (see source)"]
    N50["L91 Expr main"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N6
    N0 --> N7
    N0 --> N8
    N0 --> N9
    N0 --> N10
    N0 --> N11
    N0 --> N12
    N0 --> N13
    N0 --> N14
    N0 --> N15
    N0 --> N16
    N0 --> N17
    N0 --> N18
    N0 --> N19
    N0 --> N20
    N0 --> N21
    N0 --> N22
    N0 --> N23
    N23 --> N24
    N23 --> N25
    N23 --> N26
    N23 --> N27
    N23 --> N28
    N23 --> N29
    N0 --> N30
    N30 --> N31
    N30 --> N32
    N30 --> N33
    N30 --> N34
    N30 --> N35
    N30 --> N36
    N0 --> N37
    N37 --> N38
    N37 --> N39
    N37 --> N40
    N37 --> N41
    N37 --> N42
    N37 --> N43
    N37 --> N44
    N37 --> N45
    N37 --> N46
    N37 --> N47
    N37 --> N48
    N0 --> N49
    N49 --> N50
```

## Class Diagram

```mermaid
classDiagram
    class C0["Process"]
```

## Sequence Diagram

```mermaid
sequenceDiagram
    participant P as Pipeline source
    participant U as Call sites
    Note over P,U: Lexical order only - not runtime sequence
    P->>U: L21 get_hdfs_base
    P->>U: L41 etl_date.strftime
    P->>U: L41 etl_date.strftime().upper
    P->>U: L47 etl_date.strftime
    P->>U: L48 etl_date.strftime
    P->>U: L57 path_builder
    P->>U: L58 print
    P->>U: L59 etl_date.strftime
    P->>U: L64 spark.read.format
    P->>U: L64 spark.read.format().load
    P->>U: L64 spark.read.format().load().filter
    P->>U: L67 col
    P->>U: L69 source_df.coalesce
    P->>U: L69 source_df.coalesce().write.csv
    P->>U: L72 print
    P->>U: L78 create_spark_session
    P->>U: L80 gateway.org.apache.poi.util.IOUtils.setByteArrayMaxOverride
    P->>U: L81 datetime
    P->>U: L82 get_etl_date
    P->>U: L86 etl_date.strftime
    P->>U: L87 get_process_run_id
    P->>U: L87 len
    P->>U: L88 print
    P->>U: L89 generate_technical_suspense_report
    P->>U: L91 main
```

## State Diagram

```mermaid
stateDiagram-v2
    state "No explicit states detected" as S0
```

## Er Diagram

```mermaid
erDiagram
    E0["No literal tables detected"]
```

## Architecture

```mermaid
flowchart LR
    N0["GLIF_EXTRACT"]
    N1["Spark (reference)"]
    N2["Oracle (reference)"]
    N3["Kafka (reference)"]
    N4["HDFS (reference)"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
```

## Mindmap

```mermaid
mindmap
  root((Pipeline))
    M0[src/Scripts/GLIF_EXTRACT.py]
    M1[common/constants.py]
    M2[common/createSpark.py]
    M3[common/dateUtil.py]
    M4[common/fileUtil.py]
    M5[common/processRun.py]
    M6[common/properties.py]
```

## Block Diagram

```mermaid
block-beta
  columns 2
  B0["Read"]
  B1["Transform"]
```
