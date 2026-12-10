# S-B_Interest_Payout

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/S-B_Interest_Payout.py"]
    N1["common/create_path_if_not_exists.py"]
    N2["common/createSpark.py"]
    N3["common/dateUtil.py"]
    N4["common/fileUtil.py"]
    N5["common/properties.py"]
    N6["common/read_write_oracle.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N6
    N3 --> N5
    N4 --> N3
    N4 --> N5
    N6 --> N5
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L6 ImportFrom"]
    N4["L7 ImportFrom"]
    N5["L8 ImportFrom"]
    N6["L9 ImportFrom"]
    N7["L10 ImportFrom"]
    N8["L11 ImportFrom"]
    N9["L15 FunctionDef main"]
    N10["L18 Assign etl_date.strftime"]
    N11["L19 Assign etl_date.strftime"]
    N12["L20 Expr print"]
    N13["L21 Assign datetime.strptime"]
    N14["L22 Expr print"]
    N15["L23 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N16["L24 Expr print"]
    N17["L28 Expr print"]
    N18["L30 Assign "]
    N19["L31 Assign "]
    N20["L88 Assign read_oracle"]
    N21["L89 Expr print"]
    N22["L90 Expr print_ records.count"]
    N23["L93 Assign etl_date.strftime"]
    N24["L94 Expr logging.info"]
    N25["L95 Expr create_path_if_not_exists"]
    N26["L96 Expr write_csv_with_filename"]
    N27["L100 If condition (see source)"]
    N28["L102 Assign get_hdfs_base"]
    N29["L104 Assign create_spark_session"]
    N30["L105 Assign get_etl_date"]
    N31["L107 Expr main"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N6
    N0 --> N7
    N0 --> N8
    N0 --> N9
    N9 --> N10
    N9 --> N11
    N9 --> N12
    N9 --> N13
    N9 --> N14
    N9 --> N15
    N9 --> N16
    N9 --> N17
    N9 --> N18
    N9 --> N19
    N9 --> N20
    N9 --> N21
    N9 --> N22
    N9 --> N23
    N9 --> N24
    N9 --> N25
    N9 --> N26
    N0 --> N27
    N27 --> N28
    N27 --> N29
    N27 --> N30
    N27 --> N31
```

## Class Diagram

```mermaid
classDiagram
    class NoClassesDetected
```

## Sequence Diagram

```mermaid
sequenceDiagram
    participant P as Pipeline source
    participant U as Call sites
    Note over P,U: Lexical order only - not runtime sequence
    P->>U: L18 etl_date.strftime
    P->>U: L19 etl_date.strftime
    P->>U: L20 print
    P->>U: L21 datetime.strptime
    P->>U: L22 print
    P->>U: L23 date_obj.strftime
    P->>U: L23 date_obj.strftime().upper
    P->>U: L24 print
    P->>U: L28 print
    P->>U: L88 read_oracle
    P->>U: L89 print
    P->>U: L90 print
    P->>U: L90 records.count
    P->>U: L93 etl_date.strftime
    P->>U: L94 logging.info
    P->>U: L95 create_path_if_not_exists
    P->>U: L96 write_csv_with_filename
    P->>U: L102 get_hdfs_base
    P->>U: L104 create_spark_session
    P->>U: L105 get_etl_date
    P->>U: L107 main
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
    N0["S-B_Interest_Payout"]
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
    M0[src/Scripts/S-B_Interest_Payout.py]
    M1[common/create_path_if_not_exists.py]
    M2[common/createSpark.py]
    M3[common/dateUtil.py]
    M4[common/fileUtil.py]
    M5[common/properties.py]
    M6[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
