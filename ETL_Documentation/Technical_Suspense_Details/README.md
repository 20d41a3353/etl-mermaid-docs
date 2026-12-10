# Technical_Suspense_Details

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Technical_Suspense_Details.py"]
    N1["common/constants.py"]
    N2["common/createSpark.py"]
    N3["common/dateUtil.py"]
    N4["common/fileUtil.py"]
    N5["common/log_etl_modified.py"]
    N6["common/processRun.py"]
    N7["common/properties.py"]
    N8["common/read_write_oracle.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N6
    N3 --> N7
    N4 --> N3
    N4 --> N7
    N5 --> N7
    N5 --> N8
    N6 --> N7
    N8 --> N7
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 ImportFrom"]
    N4["L4 Import"]
    N5["L5 ImportFrom"]
    N6["L6 Import"]
    N7["L7 ImportFrom"]
    N8["L8 ImportFrom"]
    N9["L9 ImportFrom"]
    N10["L10 ImportFrom"]
    N11["L11 ImportFrom"]
    N12["L15 Assign "]
    N13["L16 Assign "]
    N14["L19 Assign "]
    N15["L20 Assign "]
    N16["L21 Assign "]
    N17["L22 Assign "]
    N18["L23 Assign "]
    N19["L24 Assign "]
    N20["L25 Assign "]
    N21["L26 Assign "]
    N22["L29 Assign "]
    N23["L30 Assign "]
    N24["L31 Assign get_hdfs_base"]
    N25["L34 Assign "]
    N26["L36 FunctionDef path_builder"]
    N27["L37 Assign etl_date.strftime().upper_ etl_date.strftime"]
    N28["L38 Assign "]
    N29["L39 Assign etl_date.strftime"]
    N30["L40 Assign etl_date.strftime"]
    N31["L41 Assign "]
    N32["L42 Return "]
    N33["L45 FunctionDef generate_ciba_details_report"]
    N34["L46 Assign path_builder"]
    N35["L48 Expr print"]
    N36["L50 Try"]
    N37["L51 Expr log_etl"]
    N38["L52 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N39["L53 Expr log_etl"]
    N40["L54 Exception handler"]
    N41["L55 Expr log_etl"]
    N42["L56 Expr print"]
    N43["L57 Expr spark.stop"]
    N44["L58 Expr sys.exit"]
    N45["L61 Try"]
    N46["L62 Expr log_etl"]
    N47["L63 Assign journal_df.groupBy().agg().filter().select().distinct_ journal_df.groupBy().agg().filter().select_ journal_df.groupBy().agg().filter_ journ"]
    N48["L69 Assign journal_df.groupBy().agg().filter().withColumn().select().distinct_ journal_df.groupBy().agg().filter().withColumn().select_ journal_df.gro"]
    N49["L81 Assign unbalanced_journals.groupBy().agg().filter().select().distinct_ unbalanced_journals.groupBy().agg().filter().select_ unbalanced_journals.gr"]
    N50["L86 Assign unbalanced_journals.join().select_ unbalanced_journals.join"]
    N51["L92 Assign final_unbalanced_journals.collect"]
    N52["L93 If condition (see source)"]
    N53["L94 Assign spark.sparkContext.broadcast"]
    N54["L95 Assign spark.read.format().load().filter().select_ spark.read.format().load().filter_ col().isin_ spark.read.format().load_ col_ spark.read.format"]
    N55["L98 Expr log_etl"]
    N56["L93 orelse"]
    N57["L100 Assign spark.createDataFrame"]
    N58["L101 Expr log_etl"]
    N59["L102 Exception handler"]
    N60["L103 Expr log_etl"]
    N61["L104 Expr print"]
    N62["L105 Expr spark.stop"]
    N63["L106 Expr sys.exit"]
    N64["L107 Expr print"]
    N65["L109 Try"]
    N66["L110 Expr log_etl"]
    N67["L111 Expr final_result_df.write.format().option().option().option().mode().save_ final_result_df.write.format().option().option().option().mode_ final"]
    N68["L118 Expr log_etl"]
    N69["L120 Exception handler"]
    N70["L121 Expr log_etl"]
    N71["L122 Expr print"]
    N72["L123 Expr spark.stop"]
    N73["L124 Expr sys.exit"]
    N74["L128 FunctionDef generate_technical_suspense_report"]
    N75["L130 Assign path_builder"]
    N76["L132 Expr print"]
    N77["L136 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N78["L138 Expr base_df.cache"]
    N79["L139 Assign etl_date.strftime"]
    N80["L140 Assign etl_date.strftime"]
    N81["L143 Assign base_df.filter_ col().isNotNull_ col"]
    N82["L145 Assign base_df.filter_ col().isNull_ col"]
    N83["L153 Assign batch_df.groupBy().agg().filter().select().distinct_ batch_df.groupBy().agg().filter().select_ batch_df.groupBy().agg().filter_ batch_df.g"]
    N84["L159 Assign getattr_ unbalanced_batches.collect"]
    N85["L161 If condition (see source)"]
    N86["L163 Assign spark.read.format().load().filter_ col().isin_ spark.read.format().load_ col_ spark.read.format"]
    N87["L161 orelse"]
    N88["L168 Assign spark.createDataFrame"]
    N89["L176 Assign journal_df.groupBy().agg().filter().select().distinct_ journal_df.groupBy().agg().filter().select_ journal_df.groupBy().agg().filter_ jour"]
    N90["L182 Assign getattr_ unbalanced_journals.collect"]
    N91["L184 If condition (see source)"]
    N92["L186 Assign spark.read.format().load().filter_ col().isin_ spark.read.format().load_ col_ spark.read.format"]
    N93["L184 orelse"]
    N94["L191 Assign spark.createDataFrame"]
    N95["L196 Assign getattr_ unbalanced_batches.collect_ getattr"]
    N96["L198 Assign getattr_ unbalanced_journals.collect_ getattr"]
    N97["L200 Assign batch_branches.union"]
    N98["L202 Expr print_ len"]
    N99["L206 Expr unbalanced_batches_df.cache"]
    N100["L208 Expr unbalanced_journals_df.cache"]
    N101["L217 For"]
    N102["L219 Expr print"]
    N103["L223 Assign unbalanced_batches_df.filter_ col"]
    N104["L225 Assign unbalanced_journals_df.filter_ col"]
    N105["L229 Assign "]
    N106["L235 Expr branch_batch_df.write.format().option().option().option().mode().save_ branch_batch_df.write.format().option().option().option().mode_ branc"]
    N107["L244 Expr branch_journal_df.write.format().option().option().option().mode().save_ branch_journal_df.write.format().option().option().option().mode_ b"]
    N108["L256 Expr base_df.unpersist"]
    N109["L258 Expr unbalanced_batches_df.unpersist"]
    N110["L260 Expr unbalanced_journals_df.unpersist"]
    N111["L262 Expr print"]
    N112["L266 FunctionDef main"]
    N113["L268 Assign create_spark_session"]
    N114["L270 Assign get_etl_date"]
    N115["L273 Assign "]
    N116["L274 Assign etl_date.strftime"]
    N117["L275 Assign get_process_run_id_ len"]
    N118["L277 Expr print"]
    N119["L280 Expr generate_ciba_details_report"]
    N120["L284 If condition (see source)"]
    N121["L285 Expr main"]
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
    N26 --> N27
    N26 --> N28
    N26 --> N29
    N26 --> N30
    N26 --> N31
    N26 --> N32
    N0 --> N33
    N33 --> N34
    N33 --> N35
    N33 --> N36
    N36 --> N37
    N36 --> N38
    N36 --> N39
    N33 --> N40
    N40 --> N41
    N40 --> N42
    N40 --> N43
    N40 --> N44
    N33 --> N45
    N45 --> N46
    N45 --> N47
    N45 --> N48
    N45 --> N49
    N45 --> N50
    N45 --> N51
    N45 --> N52
    N52 --> N53
    N52 --> N54
    N52 --> N55
    N45 --> N56
    N56 --> N57
    N56 --> N58
    N33 --> N59
    N59 --> N60
    N59 --> N61
    N59 --> N62
    N59 --> N63
    N33 --> N64
    N33 --> N65
    N65 --> N66
    N65 --> N67
    N65 --> N68
    N33 --> N69
    N69 --> N70
    N69 --> N71
    N69 --> N72
    N69 --> N73
    N0 --> N74
    N74 --> N75
    N74 --> N76
    N74 --> N77
    N74 --> N78
    N74 --> N79
    N74 --> N80
    N74 --> N81
    N74 --> N82
    N74 --> N83
    N74 --> N84
    N74 --> N85
    N85 --> N86
    N74 --> N87
    N87 --> N88
    N74 --> N89
    N74 --> N90
    N74 --> N91
    N91 --> N92
    N74 --> N93
    N93 --> N94
    N74 --> N95
    N74 --> N96
    N74 --> N97
    N74 --> N98
    N74 --> N99
    N74 --> N100
    N74 --> N101
    N101 --> N102
    N101 --> N103
    N101 --> N104
    N101 --> N105
    N101 --> N106
    N101 --> N107
    N74 --> N108
    N74 --> N109
    N74 --> N110
    N74 --> N111
    N0 --> N112
    N112 --> N113
    N112 --> N114
    N112 --> N115
    N112 --> N116
    N112 --> N117
    N112 --> N118
    N112 --> N119
    N0 --> N120
    N120 --> N121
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
    P->>U: L31 get_hdfs_base
    P->>U: L37 etl_date.strftime
    P->>U: L37 etl_date.strftime().upper
    P->>U: L39 etl_date.strftime
    P->>U: L40 etl_date.strftime
    P->>U: L46 path_builder
    P->>U: L48 print
    P->>U: L51 log_etl
    P->>U: L52 col
    P->>U: L52 spark.read.format
    P->>U: L52 spark.read.format().load
    P->>U: L52 spark.read.format().load().filter
    P->>U: L53 log_etl
    P->>U: L55 log_etl
    P->>U: L56 print
    P->>U: L57 spark.stop
    P->>U: L58 sys.exit
    P->>U: L62 log_etl
    P->>U: L63 journal_df.groupBy
    P->>U: L63 journal_df.groupBy().agg
    P->>U: L63 journal_df.groupBy().agg().filter
    P->>U: L63 journal_df.groupBy().agg().filter().select
    P->>U: L63 journal_df.groupBy().agg().filter().select().distinct
    P->>U: L64 spark_sum
    P->>U: L64 spark_sum().alias
    P->>U: L65 col
    P->>U: L69 journal_df.groupBy
    P->>U: L69 journal_df.groupBy().agg
    P->>U: L69 journal_df.groupBy().agg().filter
    P->>U: L69 journal_df.groupBy().agg().filter().withColumn
    P->>U: L69 journal_df.groupBy().agg().filter().withColumn().select
    P->>U: L69 journal_df.groupBy().agg().filter().withColumn().select().distinct
    P->>U: L71 spark_sum
    P->>U: L71 spark_sum().alias
    P->>U: L73 col
    P->>U: L76 col
    P->>U: L76 col().substr
    P->>U: L81 unbalanced_journals.groupBy
    P->>U: L81 unbalanced_journals.groupBy().agg
    P->>U: L81 unbalanced_journals.groupBy().agg().filter
    P->>U: L81 unbalanced_journals.groupBy().agg().filter().select
    P->>U: L81 unbalanced_journals.groupBy().agg().filter().select().distinct
    P->>U: L82 spark_sum
    P->>U: L82 spark_sum().alias
    P->>U: L83 col
    P->>U: L86 unbalanced_journals.join
    P->>U: L86 unbalanced_journals.join().select
    P->>U: L92 final_unbalanced_journals.collect
    P->>U: L94 spark.sparkContext.broadcast
    P->>U: L95 spark.read.format
    P->>U: L95 spark.read.format().load
    P->>U: L95 spark.read.format().load().filter
    P->>U: L95 spark.read.format().load().filter().select
    P->>U: L96 col
    P->>U: L96 col().isin
    P->>U: L98 log_etl
    P->>U: L100 spark.createDataFrame
    P->>U: L101 log_etl
    P->>U: L103 log_etl
    P->>U: L104 print
    P->>U: L105 spark.stop
    P->>U: L106 sys.exit
    P->>U: L107 print
    P->>U: L110 log_etl
    P->>U: L111 final_result_df.write.format
    P->>U: L111 final_result_df.write.format().option
    P->>U: L111 final_result_df.write.format().option().option
    P->>U: L111 final_result_df.write.format().option().option().option
    P->>U: L111 final_result_df.write.format().option().option().option().mode
    P->>U: L111 final_result_df.write.format().option().option().option().mode().save
    P->>U: L118 log_etl
    P->>U: L121 log_etl
    P->>U: L122 print
    P->>U: L123 spark.stop
    P->>U: L124 sys.exit
    P->>U: L130 path_builder
    P->>U: L132 print
    P->>U: L136 col
    P->>U: L136 spark.read.format
    P->>U: L136 spark.read.format().load
    P->>U: L136 spark.read.format().load().filter
    P->>U: L138 base_df.cache
    P->>U: L139 etl_date.strftime
    P->>U: L140 etl_date.strftime
    P->>U: L143 base_df.filter
    P->>U: L143 col
    P->>U: L143 col().isNotNull
    P->>U: L145 base_df.filter
    P->>U: L145 col
    P->>U: L145 col().isNull
    P->>U: L153 batch_df.groupBy
    P->>U: L153 batch_df.groupBy().agg
    P->>U: L153 batch_df.groupBy().agg().filter
    P->>U: L153 batch_df.groupBy().agg().filter().select
    P->>U: L153 batch_df.groupBy().agg().filter().select().distinct
    P->>U: L154 spark_sum
    P->>U: L154 spark_sum().alias
    P->>U: L155 col
    P->>U: L159 getattr
    P->>U: L159 unbalanced_batches.collect
    P->>U: L163 spark.read.format
    P->>U: L163 spark.read.format().load
    P->>U: L163 spark.read.format().load().filter
    P->>U: L164 col
    P->>U: L164 col().isin
    P->>U: L168 spark.createDataFrame
    P->>U: L176 journal_df.groupBy
    P->>U: L176 journal_df.groupBy().agg
    P->>U: L176 journal_df.groupBy().agg().filter
    P->>U: L176 journal_df.groupBy().agg().filter().select
    P->>U: L176 journal_df.groupBy().agg().filter().select().distinct
    P->>U: L177 spark_sum
    P->>U: L177 spark_sum().alias
    P->>U: L178 col
    P->>U: L182 getattr
    P->>U: L182 unbalanced_journals.collect
    P->>U: L186 spark.read.format
    P->>U: L186 spark.read.format().load
    P->>U: L186 spark.read.format().load().filter
    P->>U: L187 col
    P->>U: L187 col().isin
    P->>U: L191 spark.createDataFrame
    P->>U: L196 getattr
    P->>U: L196 getattr
    P->>U: L196 unbalanced_batches.collect
    P->>U: L198 getattr
    P->>U: L198 getattr
    P->>U: L198 unbalanced_journals.collect
    P->>U: L200 batch_branches.union
    P->>U: L202 len
    P->>U: L202 print
    P->>U: L206 unbalanced_batches_df.cache
    P->>U: L208 unbalanced_journals_df.cache
    P->>U: L219 print
    P->>U: L223 col
    P->>U: L223 unbalanced_batches_df.filter
    P->>U: L225 col
    P->>U: L225 unbalanced_journals_df.filter
    P->>U: L235 branch_batch_df.write.format
    P->>U: L235 branch_batch_df.write.format().option
    P->>U: L235 branch_batch_df.write.format().option().option
    P->>U: L235 branch_batch_df.write.format().option().option().option
    P->>U: L235 branch_batch_df.write.format().option().option().option().mode
    P->>U: L235 branch_batch_df.write.format().option().option().option().mode().save
    P->>U: L244 branch_journal_df.write.format
    P->>U: L244 branch_journal_df.write.format().option
    P->>U: L244 branch_journal_df.write.format().option().option
    P->>U: L244 branch_journal_df.write.format().option().option().option
    P->>U: L244 branch_journal_df.write.format().option().option().option().mode
    P->>U: L244 branch_journal_df.write.format().option().option().option().mode().save
    P->>U: L256 base_df.unpersist
    P->>U: L258 unbalanced_batches_df.unpersist
    P->>U: L260 unbalanced_journals_df.unpersist
    P->>U: L262 print
    P->>U: L268 create_spark_session
    P->>U: L270 get_etl_date
    P->>U: L274 etl_date.strftime
    P->>U: L275 get_process_run_id
    P->>U: L275 len
    P->>U: L277 print
    P->>U: L280 generate_ciba_details_report
    P->>U: L285 main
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
    N0["Technical_Suspense_Details"]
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
    M0[src/Scripts/Technical_Suspense_Details.py]
    M1[common/constants.py]
    M2[common/createSpark.py]
    M3[common/dateUtil.py]
    M4[common/fileUtil.py]
    M5[common/log_etl_modified.py]
    M6[common/processRun.py]
    M7[common/properties.py]
    M8[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
