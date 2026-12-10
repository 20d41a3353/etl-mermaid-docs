# test_tfs

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/test_tfs.py"]
    N1["common/constants.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/date_converter.py"]
    N5["common/dateUtil.py"]
    N6["common/fileUtil.py"]
    N7["common/log_etl_modified.py"]
    N8["common/logger.py"]
    N9["common/pattern.py"]
    N10["common/PPF_FCNB.py"]
    N11["common/processRun.py"]
    N12["common/properties.py"]
    N13["common/read_write_oracle.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N5
    N0 --> N6
    N0 --> N7
    N0 --> N8
    N0 --> N9
    N0 --> N10
    N0 --> N11
    N0 --> N12
    N0 --> N13
    N5 --> N12
    N6 --> N5
    N6 --> N12
    N7 --> N12
    N7 --> N13
    N10 --> N2
    N10 --> N3
    N10 --> N4
    N10 --> N5
    N10 --> N6
    N10 --> N12
    N10 --> N13
    N11 --> N12
    N13 --> N12
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 Import"]
    N4["L5 ImportFrom"]
    N5["L6 ImportFrom"]
    N6["L7 ImportFrom"]
    N7["L8 ImportFrom"]
    N8["L9 ImportFrom"]
    N9["L10 Import"]
    N10["L11 ImportFrom"]
    N11["L12 ImportFrom"]
    N12["L13 Import"]
    N13["L14 Import"]
    N14["L15 ImportFrom"]
    N15["L16 ImportFrom"]
    N16["L17 ImportFrom"]
    N17["L18 ImportFrom"]
    N18["L20 Import"]
    N19["L22 ImportFrom"]
    N20["L23 ImportFrom"]
    N21["L24 ImportFrom"]
    N22["L25 ImportFrom"]
    N23["L26 ImportFrom"]
    N24["L27 ImportFrom"]
    N25["L28 ImportFrom"]
    N26["L29 ImportFrom"]
    N27["L30 ImportFrom"]
    N28["L31 ImportFrom"]
    N29["L33 ImportFrom"]
    N30["L34 ImportFrom"]
    N31["L35 ImportFrom"]
    N32["L36 ImportFrom"]
    N33["L37 ImportFrom"]
    N34["L40 Assign get_hdfs_base"]
    N35["L41 Assign create_spark_session"]
    N36["L42 Expr spark.conf.set"]
    N37["L45 Assign "]
    N38["L46 Assign get_etl_date"]
    N39["L48 Expr trickel_feed_func"]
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
    N0 --> N24
    N0 --> N25
    N0 --> N26
    N0 --> N27
    N0 --> N28
    N0 --> N29
    N0 --> N30
    N0 --> N31
    N0 --> N32
    N0 --> N33
    N0 --> N34
    N0 --> N35
    N0 --> N36
    N0 --> N37
    N0 --> N38
    N0 --> N39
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
    P->>U: L40 get_hdfs_base
    P->>U: L41 create_spark_session
    P->>U: L42 spark.conf.set
    P->>U: L46 get_etl_date
    P->>U: L48 trickel_feed_func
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
    N0["test_tfs"]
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
    M0[src/Scripts/test_tfs.py]
    M1[common/constants.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/date_converter.py]
    M5[common/dateUtil.py]
    M6[common/fileUtil.py]
    M7[common/log_etl_modified.py]
    M8[common/logger.py]
    M9[common/pattern.py]
    M10[common/PPF_FCNB.py]
    M11[common/processRun.py]
    M12[common/properties.py]
    M13[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
