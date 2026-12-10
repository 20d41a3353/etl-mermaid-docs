# CNTR_summary

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/CNTR_summary.py"]
    N1["common/cgl_suspense_tracker.py"]
    N2["common/constants.py"]
    N3["common/createSpark.py"]
    N4["common/date_converter.py"]
    N5["common/dateUtil.py"]
    N6["common/fileUtil.py"]
    N7["common/log_etl_modified.py"]
    N8["common/processRun.py"]
    N9["common/properties.py"]
    N10["common/read_write_oracle.py"]
    N11["common/sql_deletion.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N5
    N0 --> N6
    N0 --> N7
    N0 --> N8
    N0 --> N9
    N0 --> N10
    N1 --> N2
    N1 --> N3
    N1 --> N4
    N1 --> N5
    N1 --> N6
    N1 --> N8
    N1 --> N10
    N1 --> N11
    N5 --> N9
    N6 --> N5
    N6 --> N9
    N7 --> N9
    N7 --> N10
    N8 --> N9
    N10 --> N9
    N11 --> N9
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 ImportFrom"]
    N2["L2 ImportFrom"]
    N3["L3 ImportFrom"]
    N4["L4 Import"]
    N5["L5 Import"]
    N6["L6 ImportFrom"]
    N7["L7 ImportFrom"]
    N8["L9 Import"]
    N9["L10 ImportFrom"]
    N10["L11 ImportFrom"]
    N11["L12 ImportFrom"]
    N12["L13 ImportFrom"]
    N13["L14 ImportFrom"]
    N14["L15 ImportFrom"]
    N15["L16 ImportFrom"]
    N16["L17 ImportFrom"]
    N17["L19 Assign "]
    N18["L20 Assign "]
    N19["L22 FunctionDef main"]
    N20["L24 Try"]
    N21["L25 Assign get_hdfs_base"]
    N22["L26 Assign SparkSession.builder.appName().getOrCreate_ SparkSession.builder.appName"]
    N23["L28 Assign get_oracle_properties"]
    N24["L30 Assign tables_to_read"]
    N25["L31 Assign "]
    N26["L32 Assign "]
    N27["L34 Assign get_etl_date"]
    N28["L35 Assign today.strftime"]
    N29["L36 Assign getattr"]
    N30["L37 Assign get_process_run_id_ len"]
    N31["L38 Expr print"]
    N32["L40 Expr print"]
    N33["L41 Expr print"]
    N34["L42 Expr log_etl"]
    N35["L44 Assign "]
    N36["L50 Assign get_jdbc_url"]
    N37["L51 Assign get_oracle_properties"]
    N38["L53 Assign read_oracle"]
    N39["L54 Assign result_df.select_ collect_list().alias_ collect_list_ struct"]
    N40["L58 Assign summary_df.select_ lit().alias_ lit().alias_ lit_ lit"]
    N41["L62 Assign final_df.selectExpr().first_ final_df.selectExpr"]
    N42["L64 Expr log_etl"]
    N43["L65 Expr log_etl"]
    N44["L66 Expr print"]
    N45["L67 Try"]
    N46["L68 Expr suspense_track"]
    N47["L69 Exception handler"]
    N48["L70 Expr print"]
    N49["L73 Expr spark.stop"]
    N50["L74 Expr sys.exit"]
    N51["L78 Exception handler"]
    N52["L79 Expr print"]
    N53["L80 Expr log_etl"]
    N54["L81 Expr log_etl"]
    N55["L82 Expr traceback.print_exc"]
    N56["L83 Try"]
    N57["L84 Expr spark.stop"]
    N58["L85 Exception handler"]
    N59["L86 Pass"]
    N60["L87 Expr sys.exit"]
    N61["L90 If condition (see source)"]
    N62["L91 Expr main"]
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
    N19 --> N20
    N20 --> N21
    N20 --> N22
    N20 --> N23
    N20 --> N24
    N20 --> N25
    N20 --> N26
    N20 --> N27
    N20 --> N28
    N20 --> N29
    N20 --> N30
    N20 --> N31
    N20 --> N32
    N20 --> N33
    N20 --> N34
    N20 --> N35
    N20 --> N36
    N20 --> N37
    N20 --> N38
    N20 --> N39
    N20 --> N40
    N20 --> N41
    N20 --> N42
    N20 --> N43
    N20 --> N44
    N20 --> N45
    N45 --> N46
    N20 --> N47
    N47 --> N48
    N20 --> N49
    N20 --> N50
    N19 --> N51
    N51 --> N52
    N51 --> N53
    N51 --> N54
    N51 --> N55
    N51 --> N56
    N56 --> N57
    N51 --> N58
    N58 --> N59
    N51 --> N60
    N0 --> N61
    N61 --> N62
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
    P->>U: L25 get_hdfs_base
    P->>U: L26 SparkSession.builder.appName
    P->>U: L26 SparkSession.builder.appName().getOrCreate
    P->>U: L28 get_oracle_properties
    P->>U: L30 tables_to_read
    P->>U: L34 get_etl_date
    P->>U: L35 today.strftime
    P->>U: L36 getattr
    P->>U: L37 get_process_run_id
    P->>U: L37 len
    P->>U: L38 print
    P->>U: L40 print
    P->>U: L41 print
    P->>U: L42 log_etl
    P->>U: L50 get_jdbc_url
    P->>U: L51 get_oracle_properties
    P->>U: L53 read_oracle
    P->>U: L54 collect_list
    P->>U: L54 collect_list().alias
    P->>U: L54 result_df.select
    P->>U: L55 struct
    P->>U: L58 lit
    P->>U: L58 lit().alias
    P->>U: L58 summary_df.select
    P->>U: L59 lit
    P->>U: L59 lit().alias
    P->>U: L62 final_df.selectExpr
    P->>U: L62 final_df.selectExpr().first
    P->>U: L64 log_etl
    P->>U: L65 log_etl
    P->>U: L66 print
    P->>U: L68 suspense_track
    P->>U: L70 print
    P->>U: L73 spark.stop
    P->>U: L74 sys.exit
    P->>U: L79 print
    P->>U: L80 log_etl
    P->>U: L81 log_etl
    P->>U: L82 traceback.print_exc
    P->>U: L84 spark.stop
    P->>U: L87 sys.exit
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
    N0["CNTR_summary"]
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
    M0[src/Scripts/CNTR_summary.py]
    M1[common/cgl_suspense_tracker.py]
    M2[common/constants.py]
    M3[common/createSpark.py]
    M4[common/date_converter.py]
    M5[common/dateUtil.py]
    M6[common/fileUtil.py]
    M7[common/log_etl_modified.py]
    M8[common/processRun.py]
    M9[common/properties.py]
    M10[common/read_write_oracle.py]
    M11[common/sql_deletion.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
