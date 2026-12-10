# Precheck

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Precheck.py"]
    N1["common/check_monthend.py"]
    N2["common/constants.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/difference__migration.py"]
    N6["common/fileUtil.py"]
    N7["common/glif_balance_migration.py"]
    N8["common/log_etl_modified.py"]
    N9["common/logger.py"]
    N10["common/processRun.py"]
    N11["common/properties.py"]
    N12["common/read_write_oracle.py"]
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
    N1 --> N3
    N1 --> N4
    N1 --> N6
    N1 --> N10
    N4 --> N11
    N5 --> N6
    N5 --> N8
    N5 --> N9
    N5 --> N11
    N6 --> N4
    N6 --> N11
    N7 --> N1
    N7 --> N2
    N7 --> N3
    N7 --> N4
    N7 --> N6
    N7 --> N8
    N7 --> N9
    N7 --> N10
    N7 --> N11
    N8 --> N11
    N8 --> N12
    N10 --> N11
    N12 --> N11
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 Import"]
    N3["L3 Import"]
    N4["L4 ImportFrom"]
    N5["L5 ImportFrom"]
    N6["L6 ImportFrom"]
    N7["L7 ImportFrom"]
    N8["L8 ImportFrom"]
    N9["L9 ImportFrom"]
    N10["L10 ImportFrom"]
    N11["L11 ImportFrom"]
    N12["L12 ImportFrom"]
    N13["L13 ImportFrom"]
    N14["L14 ImportFrom"]
    N15["L15 ImportFrom"]
    N16["L16 ImportFrom"]
    N17["L17 ImportFrom"]
    N18["L18 ImportFrom"]
    N19["L19 ImportFrom"]
    N20["L20 ImportFrom"]
    N21["L21 ImportFrom"]
    N22["L22 ImportFrom"]
    N23["L24 FunctionDef create_manifest"]
    N24["L27 If condition (see source)"]
    N25["L28 Assign "]
    N26["L27 orelse"]
    N27["L30 Assign etl_date.strftime"]
    N28["L33 Assign manifest_base.rstrip"]
    N29["L35 Expr print"]
    N30["L37 Expr java_import"]
    N31["L38 Expr java_import"]
    N32["L40 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N33["L41 Assign "]
    N34["L43 Assign Path"]
    N35["L46 If condition (see source)"]
    N36["L47 Expr print"]
    N37["L48 Expr fs.mkdirs"]
    N38["L51 With"]
    N39["L52 Expr f.write"]
    N40["L54 Assign Path"]
    N41["L56 Expr fs.copyFromLocalFile_ Path"]
    N42["L63 If condition (see source)"]
    N43["L64 Raise"]
    N44["L66 Expr print"]
    N45["L68 FunctionDef delta_table_exists"]
    N46["L69 Expr java_import"]
    N47["L70 Expr java_import"]
    N48["L72 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N49["L73 Assign spark._jvm.Path"]
    N50["L74 Return fs.exists"]
    N51["L76 FunctionDef run_pipeline_precheck"]
    N52["L77 Assign pipeline.lower"]
    N53["L78 Assign setup_logger_ etl_date.strftime_ pipeline.upper"]
    N54["L87 If condition (see source)"]
    N55["L88 Expr log_etl"]
    N56["L89 Assign timedelta"]
    N57["L87 orelse"]
    N58["L91 If condition (see source)"]
    N59["L92 Expr log_etl"]
    N60["L93 Assign timedelta"]
    N61["L91 orelse"]
    N62["L96 Raise"]
    N63["L98 Assign required_date.strftime"]
    N64["L100 Expr logger.info_ pipeline.upper"]
    N65["L101 Expr logger.info"]
    N66["L106 Assign paths_for_read"]
    N67["L107 Assign "]
    N68["L108 Assign "]
    N69["L110 Assign pipeline.upper"]
    N70["L112 Expr logger.info"]
    N71["L113 If condition (see source)"]
    N72["L114 Expr log_etl"]
    N73["L113 orelse"]
    N74["L116 Expr log_etl"]
    N75["L118 Try"]
    N76["L119 If condition (see source)"]
    N77["L120 Expr logger.info"]
    N78["L121 Assign "]
    N79["L119 orelse"]
    N80["L123 Assign spark.read.format().load_ spark.read.format"]
    N81["L125 If condition (see source)"]
    N82["L126 Assign "]
    N83["L125 orelse"]
    N84["L127 If condition (see source)"]
    N85["L128 Assign "]
    N86["L130 Assign delta_df.filter().limit().count_ delta_df.filter().limit_ delta_df.filter_ to_date_ to_date_ col_ lit"]
    N87["L136 Expr logger.info"]
    N88["L140 Exception handler"]
    N89["L141 Expr logger.error"]
    N90["L142 If condition (see source)"]
    N91["L143 Expr log_etl"]
    N92["L142 orelse"]
    N93["L146 Expr log_etl"]
    N94["L148 Raise"]
    N95["L151 If condition (see source)"]
    N96["L153 If condition (see source)"]
    N97["L154 Expr log_etl"]
    N98["L153 orelse"]
    N99["L156 If condition (see source)"]
    N100["L157 Expr log_etl"]
    N101["L159 Expr create_manifest_ pipeline.upper"]
    N102["L167 Expr logger.info"]
    N103["L168 Return "]
    N104["L151 orelse"]
    N105["L172 Try"]
    N106["L173 If condition (see source)"]
    N107["L174 Expr log_etl"]
    N108["L173 orelse"]
    N109["L176 Expr log_etl"]
    N110["L177 If condition (see source)"]
    N111["L180 Expr run_glif_migration"]
    N112["L182 Expr log_etl"]
    N113["L177 orelse"]
    N114["L184 If condition (see source)"]
    N115["L188 Expr run_difference_migration"]
    N116["L195 Expr log_etl"]
    N117["L198 Expr create_manifest_ pipeline.upper"]
    N118["L206 Expr logger.info"]
    N119["L208 Exception handler"]
    N120["L209 Expr logger.error"]
    N121["L210 If condition (see source)"]
    N122["L211 Expr log_etl"]
    N123["L210 orelse"]
    N124["L213 Expr log_etl"]
    N125["L214 Raise"]
    N126["L218 FunctionDef run_currency_precheck_monthend"]
    N127["L219 Try"]
    N128["L220 Expr log_etl"]
    N129["L221 Expr "]
    N130["L226 Assign "]
    N131["L227 Assign setup_logger_ etl_date.strftime"]
    N132["L233 Assign get_oracle_properties"]
    N133["L235 Assign etl_date.strftime"]
    N134["L244 Assign spark.read.format().option().option().option().option().option().load_ spark.read.format().option().option().option().option().option_ spa"]
    N135["L254 Assign df.collect"]
    N136["L256 If condition (see source)"]
    N137["L257 Expr logger.error"]
    N138["L260 Expr log_etl"]
    N139["L262 Return "]
    N140["L256 orelse"]
    N141["L264 Expr logger.info"]
    N142["L265 Expr log_etl"]
    N143["L266 Return "]
    N144["L267 Exception handler"]
    N145["L268 Expr logger.info"]
    N146["L269 Expr log_etl"]
    N147["L272 FunctionDef main"]
    N148["L274 Assign get_hdfs_base"]
    N149["L275 Assign create_spark_session"]
    N150["L276 Expr spark.conf.set"]
    N151["L277 Assign "]
    N152["L279 Assign "]
    N153["L281 Assign get_etl_date"]
    N154["L283 Assign get_process_run_id_ len_ etl_date.strftime"]
    N155["L284 Assign get_run_id_ etl_date.strftime"]
    N156["L285 Expr log_etl"]
    N157["L286 Assign setup_logger_ etl_date.strftime"]
    N158["L292 Expr master_logger.info"]
    N159["L293 Expr master_logger.info"]
    N160["L295 Assign check_MonthEnd"]
    N161["L296 If condition (see source)"]
    N162["L297 Expr run_currency_precheck_monthend"]
    N163["L299 Assign "]
    N164["L300 For"]
    N165["L301 Try"]
    N166["L302 Assign get_run_id_ etl_date.strftime"]
    N167["L303 Expr run_pipeline_precheck"]
    N168["L304 If condition (see source)"]
    N169["L305 Expr log_etl"]
    N170["L304 orelse"]
    N171["L306 If condition (see source)"]
    N172["L307 Expr log_etl"]
    N173["L308 Expr master_logger.info"]
    N174["L309 Exception handler"]
    N175["L310 Expr master_logger.error_ pipeline.upper"]
    N176["L315 If condition (see source)"]
    N177["L316 Expr log_etl"]
    N178["L317 Expr log_etl"]
    N179["L318 Assign "]
    N180["L315 orelse"]
    N181["L320 Expr log_etl"]
    N182["L321 Expr log_etl"]
    N183["L322 Assign "]
    N184["L323 If condition (see source)"]
    N185["L324 Expr log_etl"]
    N186["L325 Expr spark.stop"]
    N187["L323 orelse"]
    N188["L327 Expr spark.stop"]
    N189["L328 Expr os._exit"]
    N190["L332 If condition (see source)"]
    N191["L333 Expr main"]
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
    N24 --> N25
    N23 --> N26
    N26 --> N27
    N23 --> N28
    N23 --> N29
    N23 --> N30
    N23 --> N31
    N23 --> N32
    N23 --> N33
    N23 --> N34
    N23 --> N35
    N35 --> N36
    N35 --> N37
    N23 --> N38
    N38 --> N39
    N23 --> N40
    N23 --> N41
    N23 --> N42
    N42 --> N43
    N23 --> N44
    N0 --> N45
    N45 --> N46
    N45 --> N47
    N45 --> N48
    N45 --> N49
    N45 --> N50
    N0 --> N51
    N51 --> N52
    N51 --> N53
    N51 --> N54
    N54 --> N55
    N54 --> N56
    N51 --> N57
    N57 --> N58
    N58 --> N59
    N58 --> N60
    N57 --> N61
    N61 --> N62
    N51 --> N63
    N51 --> N64
    N51 --> N65
    N51 --> N66
    N51 --> N67
    N51 --> N68
    N51 --> N69
    N51 --> N70
    N51 --> N71
    N71 --> N72
    N51 --> N73
    N73 --> N74
    N51 --> N75
    N75 --> N76
    N76 --> N77
    N76 --> N78
    N75 --> N79
    N79 --> N80
    N79 --> N81
    N81 --> N82
    N79 --> N83
    N83 --> N84
    N84 --> N85
    N79 --> N86
    N79 --> N87
    N51 --> N88
    N88 --> N89
    N88 --> N90
    N90 --> N91
    N88 --> N92
    N92 --> N93
    N88 --> N94
    N51 --> N95
    N95 --> N96
    N96 --> N97
    N95 --> N98
    N98 --> N99
    N99 --> N100
    N95 --> N101
    N95 --> N102
    N95 --> N103
    N51 --> N104
    N104 --> N105
    N105 --> N106
    N106 --> N107
    N105 --> N108
    N108 --> N109
    N105 --> N110
    N110 --> N111
    N110 --> N112
    N105 --> N113
    N113 --> N114
    N114 --> N115
    N114 --> N116
    N105 --> N117
    N105 --> N118
    N104 --> N119
    N119 --> N120
    N119 --> N121
    N121 --> N122
    N119 --> N123
    N123 --> N124
    N119 --> N125
    N0 --> N126
    N126 --> N127
    N127 --> N128
    N127 --> N129
    N127 --> N130
    N127 --> N131
    N127 --> N132
    N127 --> N133
    N127 --> N134
    N127 --> N135
    N127 --> N136
    N136 --> N137
    N136 --> N138
    N136 --> N139
    N127 --> N140
    N140 --> N141
    N140 --> N142
    N140 --> N143
    N126 --> N144
    N144 --> N145
    N144 --> N146
    N0 --> N147
    N147 --> N148
    N147 --> N149
    N147 --> N150
    N147 --> N151
    N147 --> N152
    N147 --> N153
    N147 --> N154
    N147 --> N155
    N147 --> N156
    N147 --> N157
    N147 --> N158
    N147 --> N159
    N147 --> N160
    N147 --> N161
    N161 --> N162
    N147 --> N163
    N147 --> N164
    N164 --> N165
    N165 --> N166
    N165 --> N167
    N165 --> N168
    N168 --> N169
    N165 --> N170
    N170 --> N171
    N171 --> N172
    N165 --> N173
    N164 --> N174
    N174 --> N175
    N174 --> N176
    N176 --> N177
    N176 --> N178
    N176 --> N179
    N174 --> N180
    N180 --> N181
    N180 --> N182
    N180 --> N183
    N147 --> N184
    N184 --> N185
    N184 --> N186
    N147 --> N187
    N187 --> N188
    N187 --> N189
    N0 --> N190
    N190 --> N191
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
    P->>U: L27 isinstance
    P->>U: L30 etl_date.strftime
    P->>U: L33 manifest_base.rstrip
    P->>U: L35 print
    P->>U: L37 java_import
    P->>U: L38 java_import
    P->>U: L40 spark._jsc.hadoopConfiguration
    P->>U: L40 spark._jvm.FileSystem.get
    P->>U: L43 Path
    P->>U: L46 fs.exists
    P->>U: L47 print
    P->>U: L48 fs.mkdirs
    P->>U: L51 open
    P->>U: L52 f.write
    P->>U: L54 Path
    P->>U: L56 fs.copyFromLocalFile
    P->>U: L59 Path
    P->>U: L63 fs.exists
    P->>U: L64 RuntimeError
    P->>U: L66 print
    P->>U: L69 java_import
    P->>U: L70 java_import
    P->>U: L72 spark._jsc.hadoopConfiguration
    P->>U: L72 spark._jvm.FileSystem.get
    P->>U: L73 spark._jvm.Path
    P->>U: L74 fs.exists
    P->>U: L77 pipeline.lower
    P->>U: L78 setup_logger
    P->>U: L79 pipeline.upper
    P->>U: L80 etl_date.strftime
    P->>U: L88 log_etl
    P->>U: L89 timedelta
    P->>U: L92 log_etl
    P->>U: L93 timedelta
    P->>U: L96 ValueError
    P->>U: L98 required_date.strftime
    P->>U: L100 logger.info
    P->>U: L100 pipeline.upper
    P->>U: L101 logger.info
    P->>U: L106 paths_for_read
    P->>U: L110 pipeline.upper
    P->>U: L112 logger.info
    P->>U: L114 log_etl
    P->>U: L116 log_etl
    P->>U: L119 delta_table_exists
    P->>U: L120 logger.info
    P->>U: L123 spark.read.format
    P->>U: L123 spark.read.format().load
    P->>U: L131 col
    P->>U: L131 delta_df.filter
    P->>U: L131 delta_df.filter().limit
    P->>U: L131 delta_df.filter().limit().count
    P->>U: L131 lit
    P->>U: L131 to_date
    P->>U: L131 to_date
    P->>U: L136 logger.info
    P->>U: L141 logger.error
    P->>U: L143 log_etl
    P->>U: L146 log_etl
    P->>U: L154 log_etl
    P->>U: L157 log_etl
    P->>U: L159 create_manifest
    P->>U: L164 pipeline.upper
    P->>U: L167 logger.info
    P->>U: L174 log_etl
    P->>U: L176 log_etl
    P->>U: L180 run_glif_migration
    P->>U: L182 log_etl
    P->>U: L188 run_difference_migration
    P->>U: L195 log_etl
    P->>U: L198 create_manifest
    P->>U: L203 pipeline.upper
    P->>U: L206 logger.info
    P->>U: L209 logger.error
    P->>U: L211 log_etl
    P->>U: L213 log_etl
    P->>U: L220 log_etl
    P->>U: L227 setup_logger
    P->>U: L229 etl_date.strftime
    P->>U: L233 get_oracle_properties
    P->>U: L240 etl_date.strftime
    P->>U: L245 spark.read.format
    P->>U: L245 spark.read.format().option
    P->>U: L245 spark.read.format().option().option
    P->>U: L245 spark.read.format().option().option().option
    P->>U: L245 spark.read.format().option().option().option().option
    P->>U: L245 spark.read.format().option().option().option().option().option
    P->>U: L245 spark.read.format().option().option().option().option().option().load
    P->>U: L254 df.collect
    P->>U: L257 logger.error
    P->>U: L260 log_etl
    P->>U: L264 logger.info
    P->>U: L265 log_etl
    P->>U: L268 logger.info
    P->>U: L269 log_etl
    P->>U: L274 get_hdfs_base
    P->>U: L275 create_spark_session
    P->>U: L276 spark.conf.set
    P->>U: L281 get_etl_date
    P->>U: L283 etl_date.strftime
    P->>U: L283 get_process_run_id
    P->>U: L283 len
    P->>U: L284 etl_date.strftime
    P->>U: L284 get_run_id
    P->>U: L285 log_etl
    P->>U: L286 setup_logger
    P->>U: L288 etl_date.strftime
    P->>U: L292 master_logger.info
    P->>U: L293 master_logger.info
    P->>U: L295 check_MonthEnd
    P->>U: L297 run_currency_precheck_monthend
    P->>U: L302 etl_date.strftime
    P->>U: L302 get_run_id
    P->>U: L303 run_pipeline_precheck
    P->>U: L305 log_etl
    P->>U: L307 log_etl
    P->>U: L308 master_logger.info
    P->>U: L310 master_logger.error
    P->>U: L311 pipeline.upper
    P->>U: L316 log_etl
    P->>U: L317 log_etl
    P->>U: L320 log_etl
    P->>U: L321 log_etl
    P->>U: L324 log_etl
    P->>U: L325 spark.stop
    P->>U: L327 spark.stop
    P->>U: L328 os._exit
    P->>U: L333 main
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
    N0["Precheck"]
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
    M0[src/Scripts/Precheck.py]
    M1[common/check_monthend.py]
    M2[common/constants.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/difference__migration.py]
    M6[common/fileUtil.py]
    M7[common/glif_balance_migration.py]
    M8[common/log_etl_modified.py]
    M9[common/logger.py]
    M10[common/processRun.py]
    M11[common/properties.py]
    M12[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
