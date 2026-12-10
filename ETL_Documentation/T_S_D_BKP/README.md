# T_S_D_BKP

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/T_S_D_BKP.py"]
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
    N23["L39 Assign "]
    N24["L40 FunctionDef path_builder"]
    N25["L41 Assign etl_date.strftime().upper_ etl_date.strftime"]
    N26["L42 Assign "]
    N27["L46 Assign etl_date.strftime"]
    N28["L47 Assign etl_date.strftime"]
    N29["L48 Assign "]
    N30["L52 Return "]
    N31["L55 FunctionDef generate_technical_suspense_report"]
    N32["L56 Assign path_builder"]
    N33["L57 Expr print"]
    N34["L58 Assign etl_date.strftime"]
    N35["L62 Assign spark.read.format().load_ spark.read.format"]
    N36["L70 Assign source_df.filter().cache_ source_df.filter_ col"]
    N37["L79 Assign base_df.groupBy().agg().filter().select().distinct_ base_df.groupBy().agg().filter().select_ base_df.groupBy().agg().filter_ base_df.groupB"]
    N38["L89 Assign sorted_ unbalanced_branches.collect"]
    N39["L93 Assign "]
    N40["L94 Expr print_ len"]
    N41["L98 For"]
    N42["L99 Expr print"]
    N43["L103 Assign source_df.filter().cache_ source_df.filter_ col"]
    N44["L112 Assign branch_df.filter_ col"]
    N45["L117 Assign branch_ts_df.filter_ col().rlike_ col"]
    N46["L122 Assign branch_ts_df.filter_ col().rlike_ col"]
    N47["L135 Assign batch_df.groupBy().agg().filter().select().distinct_ batch_df.groupBy().agg().filter().select_ batch_df.groupBy().agg().filter_ batch_df.g"]
    N48["L161 Assign getattr_ unbalanced_batches.collect"]
    N49["L164 Assign journal_df.groupBy().agg().filter().select().distinct_ journal_df.groupBy().agg().filter().select_ journal_df.groupBy().agg().filter_ jour"]
    N50["L205 Assign getattr_ unbalanced_journals.collect"]
    N51["L207 Assign branch_df.filter_ col().isin_ col"]
    N52["L208 Assign branch_df.filter_ col().isin_ col"]
    N53["L211 Expr print_ batch_report_df.count_ journal_report_df.count"]
    N54["L221 Assign "]
    N55["L231 Expr print"]
    N56["L233 Expr batch_report_df.write.format().option().option().option().mode().save_ batch_report_df.write.format().option().option().option().mode_ batch"]
    N57["L251 Expr journal_report_df.write.format().option().option().option().mode().save_ journal_report_df.write.format().option().option().option().mode_ j"]
    N58["L269 Expr branch_df.unpersist"]
    N59["L271 Expr base_df.unpersist"]
    N60["L273 Expr print"]
    N61["L280 FunctionDef main"]
    N62["L281 Assign create_spark_session"]
    N63["L282 Assign "]
    N64["L283 Expr gateway.org.apache.poi.util.IOUtils.setByteArrayMaxOverride"]
    N65["L284 Assign get_etl_date"]
    N66["L286 Assign datetime"]
    N67["L288 Assign "]
    N68["L289 Assign "]
    N69["L290 Assign etl_date.strftime"]
    N70["L291 Assign get_process_run_id_ len"]
    N71["L292 Expr print"]
    N72["L293 Expr generate_technical_suspense_report"]
    N73["L294 If condition (see source)"]
    N74["L295 Expr main"]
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
    N24 --> N25
    N24 --> N26
    N24 --> N27
    N24 --> N28
    N24 --> N29
    N24 --> N30
    N0 --> N31
    N31 --> N32
    N31 --> N33
    N31 --> N34
    N31 --> N35
    N31 --> N36
    N31 --> N37
    N31 --> N38
    N31 --> N39
    N31 --> N40
    N31 --> N41
    N41 --> N42
    N41 --> N43
    N41 --> N44
    N41 --> N45
    N41 --> N46
    N41 --> N47
    N41 --> N48
    N41 --> N49
    N41 --> N50
    N41 --> N51
    N41 --> N52
    N41 --> N53
    N41 --> N54
    N41 --> N55
    N41 --> N56
    N41 --> N57
    N41 --> N58
    N31 --> N59
    N31 --> N60
    N0 --> N61
    N61 --> N62
    N61 --> N63
    N61 --> N64
    N61 --> N65
    N61 --> N66
    N61 --> N67
    N61 --> N68
    N61 --> N69
    N61 --> N70
    N61 --> N71
    N61 --> N72
    N0 --> N73
    N73 --> N74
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
    P->>U: L46 etl_date.strftime
    P->>U: L47 etl_date.strftime
    P->>U: L56 path_builder
    P->>U: L57 print
    P->>U: L58 etl_date.strftime
    P->>U: L63 spark.read.format
    P->>U: L63 spark.read.format().load
    P->>U: L71 source_df.filter
    P->>U: L71 source_df.filter().cache
    P->>U: L72 col
    P->>U: L80 base_df.groupBy
    P->>U: L80 base_df.groupBy().agg
    P->>U: L80 base_df.groupBy().agg().filter
    P->>U: L80 base_df.groupBy().agg().filter().select
    P->>U: L80 base_df.groupBy().agg().filter().select().distinct
    P->>U: L83 spark_sum
    P->>U: L83 spark_sum().alias
    P->>U: L85 col
    P->>U: L89 sorted
    P->>U: L91 unbalanced_branches.collect
    P->>U: L94 len
    P->>U: L94 print
    P->>U: L99 print
    P->>U: L104 source_df.filter
    P->>U: L104 source_df.filter().cache
    P->>U: L105 col
    P->>U: L113 branch_df.filter
    P->>U: L114 col
    P->>U: L118 branch_ts_df.filter
    P->>U: L119 col
    P->>U: L119 col().rlike
    P->>U: L123 branch_ts_df.filter
    P->>U: L124 col
    P->>U: L124 col().rlike
    P->>U: L137 batch_df.groupBy
    P->>U: L137 batch_df.groupBy().agg
    P->>U: L137 batch_df.groupBy().agg().filter
    P->>U: L137 batch_df.groupBy().agg().filter().select
    P->>U: L137 batch_df.groupBy().agg().filter().select().distinct
    P->>U: L146 spark_sum
    P->>U: L146 spark_sum().alias
    P->>U: L150 col
    P->>U: L161 getattr
    P->>U: L161 unbalanced_batches.collect
    P->>U: L166 journal_df.groupBy
    P->>U: L166 journal_df.groupBy().agg
    P->>U: L166 journal_df.groupBy().agg().filter
    P->>U: L166 journal_df.groupBy().agg().filter().select
    P->>U: L166 journal_df.groupBy().agg().filter().select().distinct
    P->>U: L180 spark_sum
    P->>U: L180 spark_sum().alias
    P->>U: L184 col
    P->>U: L205 getattr
    P->>U: L205 unbalanced_journals.collect
    P->>U: L207 branch_df.filter
    P->>U: L207 col
    P->>U: L207 col().isin
    P->>U: L208 branch_df.filter
    P->>U: L208 col
    P->>U: L208 col().isin
    P->>U: L211 print
    P->>U: L215 batch_report_df.count
    P->>U: L217 journal_report_df.count
    P->>U: L231 print
    P->>U: L235 batch_report_df.write.format
    P->>U: L235 batch_report_df.write.format().option
    P->>U: L235 batch_report_df.write.format().option().option
    P->>U: L235 batch_report_df.write.format().option().option().option
    P->>U: L235 batch_report_df.write.format().option().option().option().mode
    P->>U: L235 batch_report_df.write.format().option().option().option().mode().save
    P->>U: L253 journal_report_df.write.format
    P->>U: L253 journal_report_df.write.format().option
    P->>U: L253 journal_report_df.write.format().option().option
    P->>U: L253 journal_report_df.write.format().option().option().option
    P->>U: L253 journal_report_df.write.format().option().option().option().mode
    P->>U: L253 journal_report_df.write.format().option().option().option().mode().save
    P->>U: L269 branch_df.unpersist
    P->>U: L271 base_df.unpersist
    P->>U: L273 print
    P->>U: L281 create_spark_session
    P->>U: L283 gateway.org.apache.poi.util.IOUtils.setByteArrayMaxOverride
    P->>U: L284 get_etl_date
    P->>U: L286 datetime
    P->>U: L290 etl_date.strftime
    P->>U: L291 get_process_run_id
    P->>U: L291 len
    P->>U: L292 print
    P->>U: L293 generate_technical_suspense_report
    P->>U: L295 main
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
    N0["T_S_D_BKP"]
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
    M0[src/Scripts/T_S_D_BKP.py]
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
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
