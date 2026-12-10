# INTR_summary

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/INTR_summary.py"]
    N1["common/constants.py"]
    N2["common/dateUtil.py"]
    N3["common/fileUtil.py"]
    N4["common/log_etl_modified.py"]
    N5["common/processRun.py"]
    N6["common/properties.py"]
    N7["common/read_write_oracle.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N6
    N2 --> N6
    N3 --> N2
    N3 --> N6
    N4 --> N6
    N4 --> N7
    N5 --> N6
    N7 --> N6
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
    N14["L19 Assign "]
    N15["L20 Assign "]
    N16["L23 FunctionDef main"]
    N17["L25 Try"]
    N18["L27 Assign SparkSession.builder.appName().getOrCreate_ SparkSession.builder.appName"]
    N19["L29 Assign get_oracle_properties"]
    N20["L32 Assign get_etl_date"]
    N21["L33 Assign today.strftime"]
    N22["L34 Assign getattr"]
    N23["L35 Assign get_process_run_id_ len"]
    N24["L36 Assign tables_to_read"]
    N25["L38 Assign "]
    N26["L39 Assign "]
    N27["L42 Expr log_etl"]
    N28["L61 Assign "]
    N29["L78 Assign get_jdbc_url"]
    N30["L79 Assign get_oracle_properties"]
    N31["L80 Assign spark.read.jdbc"]
    N32["L83 Assign result_df.select_ collect_list().alias_ collect_list_ struct"]
    N33["L88 Assign summary_df.select_ lit().alias_ lit().alias_ lit_ lit"]
    N34["L93 Assign final_df.selectExpr().first_ final_df.selectExpr"]
    N35["L96 Expr log_etl"]
    N36["L97 Expr log_etl"]
    N37["L98 Expr print"]
    N38["L99 Expr spark.stop"]
    N39["L100 Expr sys.exit"]
    N40["L102 Exception handler"]
    N41["L103 Expr print"]
    N42["L104 Expr log_etl"]
    N43["L105 Expr log_etl"]
    N44["L106 Expr traceback.print_exc"]
    N45["L107 Try"]
    N46["L108 Expr spark.stop"]
    N47["L109 Exception handler"]
    N48["L110 Pass"]
    N49["L111 Expr sys.exit"]
    N50["L114 If condition (see source)"]
    N51["L115 Expr main"]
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
    N16 --> N17
    N17 --> N18
    N17 --> N19
    N17 --> N20
    N17 --> N21
    N17 --> N22
    N17 --> N23
    N17 --> N24
    N17 --> N25
    N17 --> N26
    N17 --> N27
    N17 --> N28
    N17 --> N29
    N17 --> N30
    N17 --> N31
    N17 --> N32
    N17 --> N33
    N17 --> N34
    N17 --> N35
    N17 --> N36
    N17 --> N37
    N17 --> N38
    N17 --> N39
    N16 --> N40
    N40 --> N41
    N40 --> N42
    N40 --> N43
    N40 --> N44
    N40 --> N45
    N45 --> N46
    N40 --> N47
    N47 --> N48
    N40 --> N49
    N0 --> N50
    N50 --> N51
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
    P->>U: L27 SparkSession.builder.appName
    P->>U: L27 SparkSession.builder.appName().getOrCreate
    P->>U: L29 get_oracle_properties
    P->>U: L32 get_etl_date
    P->>U: L33 today.strftime
    P->>U: L34 getattr
    P->>U: L35 get_process_run_id
    P->>U: L35 len
    P->>U: L36 tables_to_read
    P->>U: L42 log_etl
    P->>U: L78 get_jdbc_url
    P->>U: L79 get_oracle_properties
    P->>U: L80 spark.read.jdbc
    P->>U: L83 result_df.select
    P->>U: L84 collect_list
    P->>U: L84 collect_list().alias
    P->>U: L85 struct
    P->>U: L88 summary_df.select
    P->>U: L89 lit
    P->>U: L89 lit().alias
    P->>U: L90 lit
    P->>U: L90 lit().alias
    P->>U: L93 final_df.selectExpr
    P->>U: L93 final_df.selectExpr().first
    P->>U: L96 log_etl
    P->>U: L97 log_etl
    P->>U: L98 print
    P->>U: L99 spark.stop
    P->>U: L100 sys.exit
    P->>U: L103 print
    P->>U: L104 log_etl
    P->>U: L105 log_etl
    P->>U: L106 traceback.print_exc
    P->>U: L108 spark.stop
    P->>U: L111 sys.exit
    P->>U: L115 main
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
    N0["INTR_summary"]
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
    M0[src/Scripts/INTR_summary.py]
    M1[common/constants.py]
    M2[common/dateUtil.py]
    M3[common/fileUtil.py]
    M4[common/log_etl_modified.py]
    M5[common/processRun.py]
    M6[common/properties.py]
    M7[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
