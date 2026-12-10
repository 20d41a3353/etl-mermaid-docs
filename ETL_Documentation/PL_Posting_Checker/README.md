# PL_Posting_Checker

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/PL_Posting_Checker.py"]
    N1["common/constants.py"]
    N2["common/createSpark.py"]
    N3["common/dateUtil.py"]
    N4["common/fileUtil.py"]
    N5["common/log_etl_modified.py"]
    N6["common/logger.py"]
    N7["common/Precheck.py"]
    N8["common/processRun.py"]
    N9["common/properties.py"]
    N10["common/read_write_oracle.py"]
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
    N3 --> N9
    N4 --> N3
    N4 --> N9
    N5 --> N9
    N5 --> N10
    N7 --> N2
    N7 --> N3
    N7 --> N4
    N7 --> N6
    N7 --> N8
    N7 --> N9
    N8 --> N9
    N10 --> N9
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 ImportFrom"]
    N2["L2 Import"]
    N3["L4 Import"]
    N4["L5 ImportFrom"]
    N5["L6 Import"]
    N6["L7 ImportFrom"]
    N7["L8 ImportFrom"]
    N8["L9 ImportFrom"]
    N9["L10 ImportFrom"]
    N10["L11 ImportFrom"]
    N11["L12 Import"]
    N12["L13 ImportFrom"]
    N13["L14 ImportFrom"]
    N14["L15 Import"]
    N15["L16 Import"]
    N16["L17 ImportFrom"]
    N17["L18 ImportFrom"]
    N18["L19 Import"]
    N19["L24 ImportFrom"]
    N20["L25 ImportFrom"]
    N21["L26 ImportFrom"]
    N22["L28 ImportFrom"]
    N23["L29 ImportFrom"]
    N24["L30 ImportFrom"]
    N25["L32 ImportFrom"]
    N26["L33 ImportFrom"]
    N27["L36 ImportFrom"]
    N28["L37 ImportFrom"]
    N29["L39 ImportFrom"]
    N30["L41 ImportFrom"]
    N31["L42 ImportFrom"]
    N32["L44 ImportFrom"]
    N33["L46 FunctionDef main"]
    N34["L47 Assign get_hdfs_base"]
    N35["L48 Assign create_spark_session"]
    N36["L49 Assign get_etl_date"]
    N37["L50 Assign timedelta"]
    N38["L51 Assign today.strftime"]
    N39["L52 Assign "]
    N40["L53 Assign yesterday.strftime"]
    N41["L54 Assign today.strftime"]
    N42["L55 Assign "]
    N43["L56 Assign get_run_id"]
    N44["L57 Assign setup_logger"]
    N45["L59 Expr logger.info"]
    N46["L60 Expr logger.info"]
    N47["L62 Expr logger.info"]
    N48["L63 Assign get_oracle_properties"]
    N49["L64 Expr logger.info"]
    N50["L65 Assign paths_for_read"]
    N51["L67 Assign "]
    N52["L68 Assign "]
    N53["L69 Assign "]
    N54["L70 Assign "]
    N55["L71 Assign "]
    N56["L72 Assign "]
    N57["L74 Assign tables_to_read"]
    N58["L76 Assign "]
    N59["L77 Assign "]
    N60["L78 Assign "]
    N61["L79 Assign "]
    N62["L80 Assign "]
    N63["L81 Assign "]
    N64["L84 Assign get_process_run_id_ len"]
    N65["L86 Expr log_etl"]
    N66["L87 Try"]
    N67["L88 Assign "]
    N68["L89 Assign "]
    N69["L90 Expr log_etl"]
    N70["L92 Assign read_oracle"]
    N71["L93 Try"]
    N72["L94 Assign load_balance.withColumn_ col"]
    N73["L96 Expr log_etl"]
    N74["L97 Exception handler"]
    N75["L98 Expr print"]
    N76["L99 Expr log_etl"]
    N77["L100 Expr spark.stop"]
    N78["L101 Expr sys.exit"]
    N79["L102 Expr log_etl"]
    N80["L103 Try"]
    N81["L104 Assign read_oracle"]
    N82["L105 Expr log_etl"]
    N83["L106 Exception handler"]
    N84["L107 Expr print"]
    N85["L108 Expr log_etl"]
    N86["L109 Expr spark.stop"]
    N87["L110 Expr sys.exit"]
    N88["L112 Expr log_etl"]
    N89["L116 Try"]
    N90["L117 Assign get_oracle_properties"]
    N91["L118 Expr logger.info"]
    N92["L121 Assign "]
    N93["L122 Assign "]
    N94["L123 Assign "]
    N95["L124 Assign "]
    N96["L126 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N97["L127 Assign "]
    N98["L157 Expr conn.setAutoCommit"]
    N99["L158 Assign conn.createStatement"]
    N100["L159 Expr print"]
    N101["L160 Expr statement.execute"]
    N102["L161 Expr print"]
    N103["L163 Expr conn.commit"]
    N104["L164 Expr print"]
    N105["L165 Expr statement.close"]
    N106["L166 Expr print"]
    N107["L167 Expr conn.close"]
    N108["L168 Expr print"]
    N109["L169 Expr print"]
    N110["L170 Expr log_etl"]
    N111["L171 Exception handler"]
    N112["L172 Expr print"]
    N113["L174 Expr log_etl"]
    N114["L175 Expr spark.stop"]
    N115["L176 Expr sys.exit"]
    N116["L179 Expr log_etl"]
    N117["L181 Try"]
    N118["L183 Assign read_oracle"]
    N119["L184 Assign source_df.select_ concat().alias_ col().alias_ col().alias_ col().alias_ concat_ col_ col_ col_ col_ col_ col"]
    N120["L190 Expr source_df.show"]
    N121["L191 Assign spark.read.format().load_ spark.read.format"]
    N122["L192 Expr target_data.show"]
    N123["L193 Assign DeltaTable.forPath"]
    N124["L198 Expr delta_table.alias().merge().whenMatchedUpdate().whenNotMatchedInsert().execute_ delta_table.alias().merge().whenMatchedUpdate().whenNotMatch"]
    N125["L218 Expr log_etl"]
    N126["L219 Exception handler"]
    N127["L220 Expr print"]
    N128["L221 Expr log_etl"]
    N129["L222 Expr spark.stop"]
    N130["L223 Expr sys.exit"]
    N131["L225 Expr log_etl"]
    N132["L226 Try"]
    N133["L227 Expr write_oracle"]
    N134["L228 Expr log_etl"]
    N135["L229 Exception handler"]
    N136["L230 Expr print"]
    N137["L231 Expr log_etl"]
    N138["L232 Expr spark.stop"]
    N139["L233 Expr sys.exit"]
    N140["L234 Expr log_etl"]
    N141["L235 Exception handler"]
    N142["L236 Expr print"]
    N143["L237 Expr log_etl"]
    N144["L238 Expr spark.stop"]
    N145["L239 Expr sys.exit"]
    N146["L241 Expr spark.stop"]
    N147["L242 Expr sys.exit"]
    N148["L247 If condition (see source)"]
    N149["L249 Expr main"]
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
    N33 --> N34
    N33 --> N35
    N33 --> N36
    N33 --> N37
    N33 --> N38
    N33 --> N39
    N33 --> N40
    N33 --> N41
    N33 --> N42
    N33 --> N43
    N33 --> N44
    N33 --> N45
    N33 --> N46
    N33 --> N47
    N33 --> N48
    N33 --> N49
    N33 --> N50
    N33 --> N51
    N33 --> N52
    N33 --> N53
    N33 --> N54
    N33 --> N55
    N33 --> N56
    N33 --> N57
    N33 --> N58
    N33 --> N59
    N33 --> N60
    N33 --> N61
    N33 --> N62
    N33 --> N63
    N33 --> N64
    N33 --> N65
    N33 --> N66
    N66 --> N67
    N66 --> N68
    N66 --> N69
    N66 --> N70
    N66 --> N71
    N71 --> N72
    N71 --> N73
    N66 --> N74
    N74 --> N75
    N74 --> N76
    N74 --> N77
    N74 --> N78
    N66 --> N79
    N66 --> N80
    N80 --> N81
    N80 --> N82
    N66 --> N83
    N83 --> N84
    N83 --> N85
    N83 --> N86
    N83 --> N87
    N66 --> N88
    N66 --> N89
    N89 --> N90
    N89 --> N91
    N89 --> N92
    N89 --> N93
    N89 --> N94
    N89 --> N95
    N89 --> N96
    N89 --> N97
    N89 --> N98
    N89 --> N99
    N89 --> N100
    N89 --> N101
    N89 --> N102
    N89 --> N103
    N89 --> N104
    N89 --> N105
    N89 --> N106
    N89 --> N107
    N89 --> N108
    N89 --> N109
    N89 --> N110
    N66 --> N111
    N111 --> N112
    N111 --> N113
    N111 --> N114
    N111 --> N115
    N66 --> N116
    N66 --> N117
    N117 --> N118
    N117 --> N119
    N117 --> N120
    N117 --> N121
    N117 --> N122
    N117 --> N123
    N117 --> N124
    N117 --> N125
    N66 --> N126
    N126 --> N127
    N126 --> N128
    N126 --> N129
    N126 --> N130
    N66 --> N131
    N66 --> N132
    N132 --> N133
    N132 --> N134
    N66 --> N135
    N135 --> N136
    N135 --> N137
    N135 --> N138
    N135 --> N139
    N66 --> N140
    N33 --> N141
    N141 --> N142
    N141 --> N143
    N141 --> N144
    N141 --> N145
    N33 --> N146
    N33 --> N147
    N0 --> N148
    N148 --> N149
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
    P->>U: L47 get_hdfs_base
    P->>U: L48 create_spark_session
    P->>U: L49 get_etl_date
    P->>U: L50 timedelta
    P->>U: L51 today.strftime
    P->>U: L53 yesterday.strftime
    P->>U: L54 today.strftime
    P->>U: L56 get_run_id
    P->>U: L57 setup_logger
    P->>U: L59 logger.info
    P->>U: L60 logger.info
    P->>U: L62 logger.info
    P->>U: L63 get_oracle_properties
    P->>U: L64 logger.info
    P->>U: L65 paths_for_read
    P->>U: L74 tables_to_read
    P->>U: L84 get_process_run_id
    P->>U: L84 len
    P->>U: L86 log_etl
    P->>U: L90 log_etl
    P->>U: L92 read_oracle
    P->>U: L94 col
    P->>U: L94 load_balance.withColumn
    P->>U: L96 log_etl
    P->>U: L98 print
    P->>U: L99 log_etl
    P->>U: L100 spark.stop
    P->>U: L101 sys.exit
    P->>U: L102 log_etl
    P->>U: L104 read_oracle
    P->>U: L105 log_etl
    P->>U: L107 print
    P->>U: L108 log_etl
    P->>U: L109 spark.stop
    P->>U: L110 sys.exit
    P->>U: L112 log_etl
    P->>U: L117 get_oracle_properties
    P->>U: L118 logger.info
    P->>U: L126 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L157 conn.setAutoCommit
    P->>U: L158 conn.createStatement
    P->>U: L159 print
    P->>U: L160 statement.execute
    P->>U: L161 print
    P->>U: L163 conn.commit
    P->>U: L164 print
    P->>U: L165 statement.close
    P->>U: L166 print
    P->>U: L167 conn.close
    P->>U: L168 print
    P->>U: L169 print
    P->>U: L170 log_etl
    P->>U: L172 print
    P->>U: L174 log_etl
    P->>U: L175 spark.stop
    P->>U: L176 sys.exit
    P->>U: L179 log_etl
    P->>U: L183 read_oracle
    P->>U: L184 source_df.select
    P->>U: L185 col
    P->>U: L185 col
    P->>U: L185 col
    P->>U: L185 concat
    P->>U: L185 concat().alias
    P->>U: L186 col
    P->>U: L186 col().alias
    P->>U: L187 col
    P->>U: L187 col().alias
    P->>U: L188 col
    P->>U: L188 col().alias
    P->>U: L190 source_df.show
    P->>U: L191 spark.read.format
    P->>U: L191 spark.read.format().load
    P->>U: L192 target_data.show
    P->>U: L193 DeltaTable.forPath
    P->>U: L198 delta_table.alias
    P->>U: L198 delta_table.alias().merge
    P->>U: L198 delta_table.alias().merge().whenMatchedUpdate
    P->>U: L198 delta_table.alias().merge().whenMatchedUpdate().whenNotMatchedInsert
    P->>U: L198 delta_table.alias().merge().whenMatchedUpdate().whenNotMatchedInsert().execute
    P->>U: L199 source_df.alias
    P->>U: L218 log_etl
    P->>U: L220 print
    P->>U: L221 log_etl
    P->>U: L222 spark.stop
    P->>U: L223 sys.exit
    P->>U: L225 log_etl
    P->>U: L227 write_oracle
    P->>U: L228 log_etl
    P->>U: L230 print
    P->>U: L231 log_etl
    P->>U: L232 spark.stop
    P->>U: L233 sys.exit
    P->>U: L234 log_etl
    P->>U: L236 print
    P->>U: L237 log_etl
    P->>U: L238 spark.stop
    P->>U: L239 sys.exit
    P->>U: L241 spark.stop
    P->>U: L242 sys.exit
    P->>U: L249 main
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
    N0["PL_Posting_Checker"]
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
    M0[src/Scripts/PL_Posting_Checker.py]
    M1[common/constants.py]
    M2[common/createSpark.py]
    M3[common/dateUtil.py]
    M4[common/fileUtil.py]
    M5[common/log_etl_modified.py]
    M6[common/logger.py]
    M7[common/Precheck.py]
    M8[common/processRun.py]
    M9[common/properties.py]
    M10[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
