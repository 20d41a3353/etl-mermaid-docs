# Transactions_wise

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Transactions_wise.py"]
    N1["common/create_path_if_not_exists.py"]
    N2["common/createSpark.py"]
    N3["common/dateUtil.py"]
    N4["common/fileUtil.py"]
    N5["common/properties.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N3 --> N5
    N4 --> N3
    N4 --> N5
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 Import"]
    N4["L4 ImportFrom"]
    N5["L5 ImportFrom"]
    N6["L11 ImportFrom"]
    N7["L12 ImportFrom"]
    N8["L13 ImportFrom"]
    N9["L14 ImportFrom"]
    N10["L17 FunctionDef main"]
    N11["L18 Expr print"]
    N12["L20 Assign "]
    N13["L22 Assign datetime.strptime"]
    N14["L23 Assign date_obj.strftime"]
    N15["L24 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N16["L25 Assign date_obj.strftime"]
    N17["L27 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N18["L29 Expr print"]
    N19["L34 Assign "]
    N20["L36 Assign "]
    N21["L38 Assign "]
    N22["L39 Assign spark.read.format().load().select().withColumn_ concat_ spark.read.format().load().select_ col_ col_ col_ spark.read.format().load_ spark.r"]
    N23["L43 Assign GLIF_TXNS.groupBy().agg().withColumn().select_ GLIF_TXNS.groupBy().agg().withColumn_ F.lit_ GLIF_TXNS.groupBy().agg_ F.sum().alias_ GLIF_TX"]
    N24["L46 Assign "]
    N25["L47 Assign create_path_if_not_exists"]
    N26["L48 Expr print"]
    N27["L49 Expr print"]
    N28["L51 Expr transformed_df.write.format().mode().option().save_ transformed_df.write.format().mode().option_ transformed_df.write.format().mode_ transfor"]
    N29["L54 Expr print"]
    N30["L56 If condition (see source)"]
    N31["L58 Assign get_hdfs_base"]
    N32["L59 Assign create_spark_session"]
    N33["L60 Assign get_etl_date"]
    N34["L61 Assign today.strftime"]
    N35["L62 Assign "]
    N36["L64 Assign "]
    N37["L66 Assign datetime.strptime"]
    N38["L67 Assign datetime.strptime"]
    N39["L69 Assign "]
    N40["L71 Assign "]
    N41["L73 While condition (see source)"]
    N42["L74 Expr generated_dates.append_ current_date.strftime"]
    N43["L75 AugAssign"]
    N44["L77 Expr print"]
    N45["L79 Try"]
    N46["L80 For"]
    N47["L81 Expr main"]
    N48["L83 Expr spark.stop"]
    N49["L84 Expr sys.exit"]
    N50["L85 Exception handler"]
    N51["L86 Expr spark.stop"]
    N52["L87 Expr sys.exit"]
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
    N10 --> N11
    N10 --> N12
    N10 --> N13
    N10 --> N14
    N10 --> N15
    N10 --> N16
    N10 --> N17
    N10 --> N18
    N10 --> N19
    N10 --> N20
    N10 --> N21
    N10 --> N22
    N10 --> N23
    N10 --> N24
    N10 --> N25
    N10 --> N26
    N10 --> N27
    N10 --> N28
    N10 --> N29
    N0 --> N30
    N30 --> N31
    N30 --> N32
    N30 --> N33
    N30 --> N34
    N30 --> N35
    N30 --> N36
    N30 --> N37
    N30 --> N38
    N30 --> N39
    N30 --> N40
    N30 --> N41
    N41 --> N42
    N41 --> N43
    N30 --> N44
    N30 --> N45
    N45 --> N46
    N46 --> N47
    N45 --> N48
    N45 --> N49
    N30 --> N50
    N50 --> N51
    N50 --> N52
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
    P->>U: L18 print
    P->>U: L22 datetime.strptime
    P->>U: L23 date_obj.strftime
    P->>U: L24 date_obj.strftime
    P->>U: L24 date_obj.strftime().upper
    P->>U: L25 date_obj.strftime
    P->>U: L27 date_obj.strftime
    P->>U: L27 date_obj.strftime().upper
    P->>U: L29 print
    P->>U: L39 col
    P->>U: L39 col
    P->>U: L39 col
    P->>U: L39 concat
    P->>U: L39 spark.read.format
    P->>U: L39 spark.read.format().load
    P->>U: L39 spark.read.format().load().select
    P->>U: L39 spark.read.format().load().select().withColumn
    P->>U: L43 GLIF_TXNS.groupBy
    P->>U: L43 GLIF_TXNS.groupBy().agg
    P->>U: L43 GLIF_TXNS.groupBy().agg().withColumn
    P->>U: L43 GLIF_TXNS.groupBy().agg().withColumn().select
    P->>U: L44 F.sum
    P->>U: L44 F.sum().alias
    P->>U: L44 col
    P->>U: L45 F.lit
    P->>U: L47 create_path_if_not_exists
    P->>U: L48 print
    P->>U: L49 print
    P->>U: L51 transformed_df.write.format
    P->>U: L51 transformed_df.write.format().mode
    P->>U: L51 transformed_df.write.format().mode().option
    P->>U: L51 transformed_df.write.format().mode().option().save
    P->>U: L54 print
    P->>U: L58 get_hdfs_base
    P->>U: L59 create_spark_session
    P->>U: L60 get_etl_date
    P->>U: L61 today.strftime
    P->>U: L66 datetime.strptime
    P->>U: L67 datetime.strptime
    P->>U: L74 current_date.strftime
    P->>U: L74 generated_dates.append
    P->>U: L75 timedelta
    P->>U: L77 print
    P->>U: L81 main
    P->>U: L83 spark.stop
    P->>U: L84 sys.exit
    P->>U: L86 spark.stop
    P->>U: L87 sys.exit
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
    N0["Transactions_wise"]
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
    M0[src/Scripts/Transactions_wise.py]
    M1[common/create_path_if_not_exists.py]
    M2[common/createSpark.py]
    M3[common/dateUtil.py]
    M4[common/fileUtil.py]
    M5[common/properties.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
