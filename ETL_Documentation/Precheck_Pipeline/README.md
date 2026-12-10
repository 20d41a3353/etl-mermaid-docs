# Precheck_Pipeline

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Precheck_Pipeline.py"]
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
    N13["common/utilites.py"]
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
    N0 --> N13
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
    N9["L13 ImportFrom"]
    N10["L14 ImportFrom"]
    N11["L15 ImportFrom"]
    N12["L16 ImportFrom"]
    N13["L17 ImportFrom"]
    N14["L18 ImportFrom"]
    N15["L19 ImportFrom"]
    N16["L20 ImportFrom"]
    N17["L21 ImportFrom"]
    N18["L22 ImportFrom"]
    N19["L23 ImportFrom"]
    N20["L24 ImportFrom"]
    N21["L25 ImportFrom"]
    N22["L29 FunctionDef create_manifest"]
    N23["L30 Expr "]
    N24["L32 If condition (see source)"]
    N25["L33 Assign "]
    N26["L32 orelse"]
    N27["L35 Assign etl_date.strftime"]
    N28["L37 Assign manifest_base.rstrip"]
    N29["L39 Expr java_import"]
    N30["L40 Expr java_import"]
    N31["L42 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N32["L43 Assign "]
    N33["L45 Assign Path"]
    N34["L46 If condition (see source)"]
    N35["L47 Expr fs.mkdirs"]
    N36["L49 With"]
    N37["L50 Expr f.write"]
    N38["L52 Assign Path"]
    N39["L53 Expr fs.copyFromLocalFile_ Path"]
    N40["L55 If condition (see source)"]
    N41["L56 Raise"]
    N42["L58 Expr print"]
    N43["L64 FunctionDef delta_table_exists"]
    N44["L65 Expr "]
    N45["L66 Expr java_import"]
    N46["L67 Expr java_import"]
    N47["L69 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N48["L70 Assign spark._jvm.Path"]
    N49["L71 Return fs.exists"]
    N50["L77 FunctionDef run_pipeline_precheck"]
    N51["L78 Expr "]
    N52["L84 Assign pipeline.lower"]
    N53["L86 Assign setup_logger_ etl_date.strftime_ pipeline.upper"]
    N54["L92 If condition (see source)"]
    N55["L93 Expr log_etl"]
    N56["L95 Assign timedelta"]
    N57["L92 orelse"]
    N58["L97 If condition (see source)"]
    N59["L98 Expr log_etl"]
    N60["L100 Assign timedelta"]
    N61["L97 orelse"]
    N62["L103 Raise"]
    N63["L105 Assign d.strftime"]
    N64["L108 Assign d.strftime"]
    N65["L110 Expr logger.info_ pipeline.upper"]
    N66["L111 Expr logger.info"]
    N67["L116 Assign paths_for_read"]
    N68["L117 Assign "]
    N69["L118 Assign "]
    N70["L120 Assign pipeline.upper"]
    N71["L126 Expr logger.info"]
    N72["L131 Expr log_etl"]
    N73["L132 If condition (see source)"]
    N74["L133 Expr log_etl"]
    N75["L134 Expr spark.stop"]
    N76["L135 Expr os._exit"]
    N77["L136 Expr log_etl"]
    N78["L138 Try"]
    N79["L139 If condition (see source)"]
    N80["L140 Expr logger.info"]
    N81["L141 Assign "]
    N82["L139 orelse"]
    N83["L144 If condition (see source)"]
    N84["L146 Expr log_etl"]
    N85["L148 Assign "]
    N86["L144 orelse"]
    N87["L151 Expr log_etl"]
    N88["L153 Assign "]
    N89["L155 Assign spark.read.format().load_ spark.read.format"]
    N90["L158 Assign set_ delta_df.filter().select().distinct().rdd.flatMap().collect_ delta_df.filter().select().distinct().rdd.flatMap_ delta_df.filter().sel"]
    N91["L172 Assign d.strftime"]
    N92["L177 Expr logger.info_ list"]
    N93["L178 Expr logger.info_ d.strftime"]
    N94["L180 Exception handler"]
    N95["L181 Expr logger.error"]
    N96["L182 If condition (see source)"]
    N97["L183 Expr logger.error"]
    N98["L185 Expr log_etl"]
    N99["L182 orelse"]
    N100["L188 Expr logger.error"]
    N101["L190 Expr log_etl"]
    N102["L192 Raise"]
    N103["L197 If condition (see source)"]
    N104["L199 If condition (see source)"]
    N105["L200 Expr logger.info"]
    N106["L202 Expr log_etl"]
    N107["L205 Expr create_manifest"]
    N108["L209 Expr logger.info"]
    N109["L212 Expr log_etl"]
    N110["L199 orelse"]
    N111["L215 If condition (see source)"]
    N112["L216 Expr logger.info"]
    N113["L218 Expr log_etl"]
    N114["L221 Expr create_manifest"]
    N115["L225 Expr logger.info"]
    N116["L228 Expr log_etl"]
    N117["L231 Return "]
    N118["L236 Try"]
    N119["L237 Assign "]
    N120["L240 If condition (see source)"]
    N121["L241 Expr logger.info"]
    N122["L243 Expr log_etl"]
    N123["L247 Expr log_etl"]
    N124["L250 For"]
    N125["L251 Expr logger.info_ dt.strftime"]
    N126["L252 Assign run_glif_migration"]
    N127["L254 If condition (see source)"]
    N128["L255 AugAssign"]
    N129["L256 Expr logger.error_ dt.strftime"]
    N130["L258 Expr log_etl_ dt.strftime"]
    N131["L254 orelse"]
    N132["L261 Expr logger.info_ dt.strftime"]
    N133["L263 Expr logger.info"]
    N134["L265 If condition (see source)"]
    N135["L267 Expr log_etl"]
    N136["L269 Raise"]
    N137["L274 Expr log_etl"]
    N138["L276 Expr logger.info"]
    N139["L278 Expr create_manifest"]
    N140["L282 Expr logger.info"]
    N141["L285 Expr log_etl"]
    N142["L240 orelse"]
    N143["L289 If condition (see source)"]
    N144["L290 Expr logger.info"]
    N145["L292 Expr log_etl"]
    N146["L296 Expr log_etl"]
    N147["L299 For"]
    N148["L300 Expr logger.info_ dt.strftime"]
    N149["L301 Assign run_difference_migration"]
    N150["L303 If condition (see source)"]
    N151["L304 AugAssign"]
    N152["L305 Expr logger.error_ dt.strftime"]
    N153["L308 Expr log_etl_ dt.strftime"]
    N154["L303 orelse"]
    N155["L311 Expr logger.info_ dt.strftime"]
    N156["L314 Expr logger.info"]
    N157["L317 If condition (see source)"]
    N158["L319 Expr log_etl"]
    N159["L321 Raise"]
    N160["L326 Expr log_etl"]
    N161["L328 Expr logger.info"]
    N162["L330 Expr create_manifest"]
    N163["L334 Expr logger.info"]
    N164["L337 Expr log_etl"]
    N165["L340 Exception handler"]
    N166["L341 Expr logger.error"]
    N167["L342 If condition (see source)"]
    N168["L343 Expr logger.error"]
    N169["L345 Expr log_etl"]
    N170["L342 orelse"]
    N171["L348 Expr logger.error"]
    N172["L350 Expr log_etl"]
    N173["L352 Raise"]
    N174["L358 FunctionDef run_currency_precheck_monthend"]
    N175["L359 Expr "]
    N176["L363 Assign setup_logger_ etl_date.strftime"]
    N177["L369 Try"]
    N178["L371 Expr log_etl"]
    N179["L374 Assign get_oracle_properties"]
    N180["L376 Assign etl_date.strftime"]
    N181["L385 Assign spark.read.format().option().option().option().option().option().load_ spark.read.format().option().option().option().option().option_ spa"]
    N182["L395 Assign df.collect"]
    N183["L397 If condition (see source)"]
    N184["L398 Expr logger.error"]
    N185["L403 Expr log_etl"]
    N186["L405 Return "]
    N187["L407 Expr logger.info"]
    N188["L409 Expr log_etl"]
    N189["L411 Return "]
    N190["L413 Exception handler"]
    N191["L414 Expr logger.error"]
    N192["L416 Expr log_etl"]
    N193["L418 Raise"]
    N194["L424 FunctionDef main"]
    N195["L426 Assign get_hdfs_base"]
    N196["L427 Assign create_spark_session"]
    N197["L428 Expr spark.conf.set"]
    N198["L430 Assign "]
    N199["L433 Assign get_etl_date"]
    N200["L436 Assign get_process_run_id_ len_ etl_date.strftime"]
    N201["L438 Assign get_run_id_ etl_date.strftime"]
    N202["L440 Assign setup_logger_ etl_date.strftime"]
    N203["L446 Expr master_logger.info"]
    N204["L447 Expr master_logger.info"]
    N205["L449 Expr log_etl"]
    N206["L455 Assign check_MonthEnd"]
    N207["L456 If condition (see source)"]
    N208["L457 Expr master_logger.info"]
    N209["L458 Try"]
    N210["L459 Assign run_currency_precheck_monthend"]
    N211["L461 If condition (see source)"]
    N212["L462 Expr master_logger.error"]
    N213["L464 Expr log_etl"]
    N214["L466 Expr spark.stop"]
    N215["L467 Expr os._exit"]
    N216["L468 Exception handler"]
    N217["L469 Expr master_logger.error"]
    N218["L471 Expr spark.stop"]
    N219["L472 Expr os._exit"]
    N220["L477 Assign "]
    N221["L479 For"]
    N222["L480 Try"]
    N223["L481 Assign get_run_id_ etl_date.strftime"]
    N224["L482 Expr run_pipeline_precheck"]
    N225["L483 If condition (see source)"]
    N226["L484 Expr master_logger.info"]
    N227["L483 orelse"]
    N228["L486 Expr master_logger.info"]
    N229["L488 Exception handler"]
    N230["L489 Expr master_logger.error_ pipeline.upper"]
    N231["L490 AugAssign"]
    N232["L492 If condition (see source)"]
    N233["L493 Expr master_logger.error"]
    N234["L495 Expr log_etl"]
    N235["L497 Expr log_etl"]
    N236["L492 orelse"]
    N237["L500 Expr master_logger.error"]
    N238["L502 Expr log_etl"]
    N239["L504 Expr log_etl"]
    N240["L510 Expr master_logger.info"]
    N241["L514 If condition (see source)"]
    N242["L516 Expr log_etl"]
    N243["L517 Expr master_logger.info"]
    N244["L518 Expr spark.stop"]
    N245["L514 orelse"]
    N246["L521 Expr log_etl"]
    N247["L522 Expr master_logger.error"]
    N248["L523 Expr spark.stop"]
    N249["L524 Expr os._exit"]
    N250["L527 If condition (see source)"]
    N251["L528 Expr main"]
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
    N22 --> N23
    N22 --> N24
    N24 --> N25
    N22 --> N26
    N26 --> N27
    N22 --> N28
    N22 --> N29
    N22 --> N30
    N22 --> N31
    N22 --> N32
    N22 --> N33
    N22 --> N34
    N34 --> N35
    N22 --> N36
    N36 --> N37
    N22 --> N38
    N22 --> N39
    N22 --> N40
    N40 --> N41
    N22 --> N42
    N0 --> N43
    N43 --> N44
    N43 --> N45
    N43 --> N46
    N43 --> N47
    N43 --> N48
    N43 --> N49
    N0 --> N50
    N50 --> N51
    N50 --> N52
    N50 --> N53
    N50 --> N54
    N54 --> N55
    N54 --> N56
    N50 --> N57
    N57 --> N58
    N58 --> N59
    N58 --> N60
    N57 --> N61
    N61 --> N62
    N50 --> N63
    N50 --> N64
    N50 --> N65
    N50 --> N66
    N50 --> N67
    N50 --> N68
    N50 --> N69
    N50 --> N70
    N50 --> N71
    N50 --> N72
    N50 --> N73
    N73 --> N74
    N73 --> N75
    N73 --> N76
    N50 --> N77
    N50 --> N78
    N78 --> N79
    N79 --> N80
    N79 --> N81
    N78 --> N82
    N82 --> N83
    N83 --> N84
    N83 --> N85
    N82 --> N86
    N86 --> N87
    N86 --> N88
    N82 --> N89
    N82 --> N90
    N82 --> N91
    N82 --> N92
    N82 --> N93
    N50 --> N94
    N94 --> N95
    N94 --> N96
    N96 --> N97
    N96 --> N98
    N94 --> N99
    N99 --> N100
    N99 --> N101
    N94 --> N102
    N50 --> N103
    N103 --> N104
    N104 --> N105
    N104 --> N106
    N104 --> N107
    N104 --> N108
    N104 --> N109
    N103 --> N110
    N110 --> N111
    N111 --> N112
    N111 --> N113
    N111 --> N114
    N111 --> N115
    N111 --> N116
    N103 --> N117
    N50 --> N118
    N118 --> N119
    N118 --> N120
    N120 --> N121
    N120 --> N122
    N120 --> N123
    N120 --> N124
    N124 --> N125
    N124 --> N126
    N124 --> N127
    N127 --> N128
    N127 --> N129
    N127 --> N130
    N124 --> N131
    N131 --> N132
    N120 --> N133
    N120 --> N134
    N134 --> N135
    N134 --> N136
    N120 --> N137
    N120 --> N138
    N120 --> N139
    N120 --> N140
    N120 --> N141
    N118 --> N142
    N142 --> N143
    N143 --> N144
    N143 --> N145
    N143 --> N146
    N143 --> N147
    N147 --> N148
    N147 --> N149
    N147 --> N150
    N150 --> N151
    N150 --> N152
    N150 --> N153
    N147 --> N154
    N154 --> N155
    N143 --> N156
    N143 --> N157
    N157 --> N158
    N157 --> N159
    N143 --> N160
    N143 --> N161
    N143 --> N162
    N143 --> N163
    N143 --> N164
    N50 --> N165
    N165 --> N166
    N165 --> N167
    N167 --> N168
    N167 --> N169
    N165 --> N170
    N170 --> N171
    N170 --> N172
    N165 --> N173
    N0 --> N174
    N174 --> N175
    N174 --> N176
    N174 --> N177
    N177 --> N178
    N177 --> N179
    N177 --> N180
    N177 --> N181
    N177 --> N182
    N177 --> N183
    N183 --> N184
    N183 --> N185
    N183 --> N186
    N177 --> N187
    N177 --> N188
    N177 --> N189
    N174 --> N190
    N190 --> N191
    N190 --> N192
    N190 --> N193
    N0 --> N194
    N194 --> N195
    N194 --> N196
    N194 --> N197
    N194 --> N198
    N194 --> N199
    N194 --> N200
    N194 --> N201
    N194 --> N202
    N194 --> N203
    N194 --> N204
    N194 --> N205
    N194 --> N206
    N194 --> N207
    N207 --> N208
    N207 --> N209
    N209 --> N210
    N209 --> N211
    N211 --> N212
    N211 --> N213
    N211 --> N214
    N211 --> N215
    N207 --> N216
    N216 --> N217
    N216 --> N218
    N216 --> N219
    N194 --> N220
    N194 --> N221
    N221 --> N222
    N222 --> N223
    N222 --> N224
    N222 --> N225
    N225 --> N226
    N222 --> N227
    N227 --> N228
    N221 --> N229
    N229 --> N230
    N229 --> N231
    N229 --> N232
    N232 --> N233
    N232 --> N234
    N232 --> N235
    N229 --> N236
    N236 --> N237
    N236 --> N238
    N236 --> N239
    N194 --> N240
    N194 --> N241
    N241 --> N242
    N241 --> N243
    N241 --> N244
    N194 --> N245
    N245 --> N246
    N245 --> N247
    N245 --> N248
    N245 --> N249
    N0 --> N250
    N250 --> N251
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
    P->>U: L32 isinstance
    P->>U: L35 etl_date.strftime
    P->>U: L37 manifest_base.rstrip
    P->>U: L39 java_import
    P->>U: L40 java_import
    P->>U: L42 spark._jsc.hadoopConfiguration
    P->>U: L42 spark._jvm.FileSystem.get
    P->>U: L45 Path
    P->>U: L46 fs.exists
    P->>U: L47 fs.mkdirs
    P->>U: L49 open
    P->>U: L50 f.write
    P->>U: L52 Path
    P->>U: L53 Path
    P->>U: L53 fs.copyFromLocalFile
    P->>U: L55 fs.exists
    P->>U: L56 RuntimeError
    P->>U: L58 print
    P->>U: L66 java_import
    P->>U: L67 java_import
    P->>U: L69 spark._jsc.hadoopConfiguration
    P->>U: L69 spark._jvm.FileSystem.get
    P->>U: L70 spark._jvm.Path
    P->>U: L71 fs.exists
    P->>U: L84 pipeline.lower
    P->>U: L86 setup_logger
    P->>U: L87 pipeline.upper
    P->>U: L88 etl_date.strftime
    P->>U: L93 log_etl
    P->>U: L95 timedelta
    P->>U: L98 log_etl
    P->>U: L100 timedelta
    P->>U: L103 ValueError
    P->>U: L105 d.strftime
    P->>U: L108 d.strftime
    P->>U: L110 logger.info
    P->>U: L110 pipeline.upper
    P->>U: L111 logger.info
    P->>U: L116 paths_for_read
    P->>U: L121 pipeline.upper
    P->>U: L126 logger.info
    P->>U: L131 log_etl
    P->>U: L132 create_hdfs_dir
    P->>U: L133 log_etl
    P->>U: L134 spark.stop
    P->>U: L135 os._exit
    P->>U: L136 log_etl
    P->>U: L139 delta_table_exists
    P->>U: L140 logger.info
    P->>U: L146 log_etl
    P->>U: L151 log_etl
    P->>U: L155 spark.read.format
    P->>U: L155 spark.read.format().load
    P->>U: L158 set
    P->>U: L159 delta_df.filter
    P->>U: L159 delta_df.filter().select
    P->>U: L159 delta_df.filter().select().distinct
    P->>U: L159 delta_df.filter().select().distinct().rdd.flatMap
    P->>U: L159 delta_df.filter().select().distinct().rdd.flatMap().collect
    P->>U: L161 col
    P->>U: L161 date_format
    P->>U: L161 date_format().isin
    P->>U: L165 col
    P->>U: L165 date_format
    P->>U: L165 date_format().alias
    P->>U: L174 d.strftime
    P->>U: L177 list
    P->>U: L177 logger.info
    P->>U: L178 d.strftime
    P->>U: L178 logger.info
    P->>U: L181 logger.error
    P->>U: L183 logger.error
    P->>U: L185 log_etl
    P->>U: L188 logger.error
    P->>U: L190 log_etl
    P->>U: L197 len
    P->>U: L200 logger.info
    P->>U: L202 log_etl
    P->>U: L205 create_manifest
    P->>U: L209 logger.info
    P->>U: L212 log_etl
    P->>U: L216 logger.info
    P->>U: L218 log_etl
    P->>U: L221 create_manifest
    P->>U: L225 logger.info
    P->>U: L228 log_etl
    P->>U: L241 logger.info
    P->>U: L243 log_etl
    P->>U: L247 log_etl
    P->>U: L251 dt.strftime
    P->>U: L251 logger.info
    P->>U: L252 run_glif_migration
    P->>U: L256 dt.strftime
    P->>U: L256 logger.error
    P->>U: L258 log_etl
    P->>U: L259 dt.strftime
    P->>U: L261 dt.strftime
    P->>U: L261 logger.info
    P->>U: L263 logger.info
    P->>U: L267 log_etl
    P->>U: L269 RuntimeError
    P->>U: L274 log_etl
    P->>U: L276 logger.info
    P->>U: L278 create_manifest
    P->>U: L282 logger.info
    P->>U: L285 log_etl
    P->>U: L290 logger.info
    P->>U: L292 log_etl
    P->>U: L296 log_etl
    P->>U: L300 dt.strftime
    P->>U: L300 logger.info
    P->>U: L301 run_difference_migration
    P->>U: L305 logger.error
    P->>U: L306 dt.strftime
    P->>U: L308 log_etl
    P->>U: L309 dt.strftime
    P->>U: L311 logger.info
    P->>U: L312 dt.strftime
    P->>U: L314 logger.info
    P->>U: L319 log_etl
    P->>U: L321 RuntimeError
    P->>U: L326 log_etl
    P->>U: L328 logger.info
    P->>U: L330 create_manifest
    P->>U: L334 logger.info
    P->>U: L337 log_etl
    P->>U: L341 logger.error
    P->>U: L343 logger.error
    P->>U: L345 log_etl
    P->>U: L348 logger.error
    P->>U: L350 log_etl
    P->>U: L363 setup_logger
    P->>U: L365 etl_date.strftime
    P->>U: L371 log_etl
    P->>U: L374 get_oracle_properties
    P->>U: L381 etl_date.strftime
    P->>U: L386 spark.read.format
    P->>U: L386 spark.read.format().option
    P->>U: L386 spark.read.format().option().option
    P->>U: L386 spark.read.format().option().option().option
    P->>U: L386 spark.read.format().option().option().option().option
    P->>U: L386 spark.read.format().option().option().option().option().option
    P->>U: L386 spark.read.format().option().option().option().option().option().load
    P->>U: L395 df.collect
    P->>U: L398 logger.error
    P->>U: L403 log_etl
    P->>U: L407 logger.info
    P->>U: L409 log_etl
    P->>U: L414 logger.error
    P->>U: L416 log_etl
    P->>U: L426 get_hdfs_base
    P->>U: L427 create_spark_session
    P->>U: L428 spark.conf.set
    P->>U: L433 get_etl_date
    P->>U: L436 get_process_run_id
    P->>U: L436 len
    P->>U: L437 etl_date.strftime
    P->>U: L438 etl_date.strftime
    P->>U: L438 get_run_id
    P->>U: L440 setup_logger
    P->>U: L442 etl_date.strftime
    P->>U: L446 master_logger.info
    P->>U: L447 master_logger.info
    P->>U: L449 log_etl
    P->>U: L455 check_MonthEnd
    P->>U: L457 master_logger.info
    P->>U: L459 run_currency_precheck_monthend
    P->>U: L462 master_logger.error
    P->>U: L464 log_etl
    P->>U: L466 spark.stop
    P->>U: L467 os._exit
    P->>U: L469 master_logger.error
    P->>U: L471 spark.stop
    P->>U: L472 os._exit
    P->>U: L481 etl_date.strftime
    P->>U: L481 get_run_id
    P->>U: L482 run_pipeline_precheck
    P->>U: L484 master_logger.info
    P->>U: L486 master_logger.info
    P->>U: L489 master_logger.error
    P->>U: L489 pipeline.upper
    P->>U: L493 master_logger.error
    P->>U: L495 log_etl
    P->>U: L497 log_etl
    P->>U: L500 master_logger.error
    P->>U: L502 log_etl
    P->>U: L504 log_etl
    P->>U: L510 master_logger.info
    P->>U: L516 log_etl
    P->>U: L517 master_logger.info
    P->>U: L518 spark.stop
    P->>U: L521 log_etl
    P->>U: L522 master_logger.error
    P->>U: L523 spark.stop
    P->>U: L524 os._exit
    P->>U: L528 main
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
    N0["Precheck_Pipeline"]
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
    M0[src/Scripts/Precheck_Pipeline.py]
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
    M13[common/utilites.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
