# Difference

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Difference.py"]
    N1["common/cgl_suspense_report.py"]
    N2["common/constants.py"]
    N3["common/createSpark.py"]
    N4["common/date_converter.py"]
    N5["common/dateUtil.py"]
    N6["common/fileUtil.py"]
    N7["common/log_etl_modified.py"]
    N8["common/logger.py"]
    N9["common/processRun.py"]
    N10["common/properties.py"]
    N11["common/read_write_oracle.py"]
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
    N1 --> N2
    N1 --> N3
    N1 --> N4
    N1 --> N5
    N1 --> N6
    N1 --> N9
    N1 --> N10
    N1 --> N11
    N5 --> N10
    N6 --> N5
    N6 --> N10
    N7 --> N10
    N7 --> N11
    N9 --> N10
    N11 --> N10
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L3 ImportFrom"]
    N2["L4 ImportFrom"]
    N3["L5 ImportFrom"]
    N4["L6 Import"]
    N5["L7 ImportFrom"]
    N6["L8 ImportFrom"]
    N7["L9 Import"]
    N8["L10 Import"]
    N9["L11 ImportFrom"]
    N10["L12 ImportFrom"]
    N11["L13 ImportFrom"]
    N12["L14 ImportFrom"]
    N13["L16 ImportFrom"]
    N14["L17 ImportFrom"]
    N15["L18 ImportFrom"]
    N16["L19 ImportFrom"]
    N17["L20 ImportFrom"]
    N18["L21 ImportFrom"]
    N19["L22 ImportFrom"]
    N20["L23 ImportFrom"]
    N21["L24 ImportFrom"]
    N22["L25 ImportFrom"]
    N23["L26 ImportFrom"]
    N24["L27 ImportFrom"]
    N25["L28 ImportFrom"]
    N26["L29 ImportFrom"]
    N27["L32 FunctionDef main"]
    N28["L34 Try"]
    N29["L35 Assign get_hdfs_base"]
    N30["L37 Assign create_spark_session"]
    N31["L40 Expr spark.conf.set"]
    N32["L41 Expr spark.conf.set"]
    N33["L42 Expr spark.conf.set"]
    N34["L43 Expr spark.conf.set"]
    N35["L44 Expr spark.conf.set"]
    N36["L46 Assign get_etl_date"]
    N37["L48 Expr print"]
    N38["L49 Assign timedelta"]
    N39["L50 Assign today.strftime"]
    N40["L51 Expr print"]
    N41["L52 Assign "]
    N42["L53 Assign get_process_run_id_ len"]
    N43["L54 Assign get_run_id"]
    N44["L55 Assign setup_logger"]
    N45["L56 Expr log_etl"]
    N46["L57 Expr logger.info"]
    N47["L60 Assign today.strftime"]
    N48["L61 Assign today.strftime"]
    N49["L63 Assign yesterday.strftime"]
    N50["L64 Assign paths_for_read"]
    N51["L66 Assign "]
    N52["L67 Assign "]
    N53["L68 Assign "]
    N54["L69 Assign "]
    N55["L70 Expr logger.info"]
    N56["L71 Expr logger.info"]
    N57["L72 Expr logger.info"]
    N58["L73 Expr logger.info"]
    N59["L76 Assign tables_to_read"]
    N60["L77 Assign "]
    N61["L78 Assign "]
    N62["L79 Assign "]
    N63["L81 Expr print"]
    N64["L83 Assign today.strftime"]
    N65["L84 If condition (see source)"]
    N66["L85 Expr log_etl"]
    N67["L86 Try"]
    N68["L87 Assign get_oracle_properties"]
    N69["L89 Assign "]
    N70["L90 Assign "]
    N71["L91 Assign "]
    N72["L92 Assign "]
    N73["L93 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N74["L95 Assign "]
    N75["L98 Expr conn.setAutoCommit"]
    N76["L99 Assign conn.createStatement"]
    N77["L100 Expr print"]
    N78["L101 Expr statement.execute"]
    N79["L102 Expr conn.commit"]
    N80["L103 Expr logger.info"]
    N81["L104 Expr log_etl"]
    N82["L105 Exception handler"]
    N83["L106 Expr logger.error"]
    N84["L107 Expr log_etl"]
    N85["L108 Expr spark.stop"]
    N86["L109 Expr sys.exit"]
    N87["L111 Try"]
    N88["L112 Expr log_etl"]
    N89["L113 Assign DeltaTable.forPath"]
    N90["L114 Expr delta_table.delete"]
    N91["L115 Expr log_etl"]
    N92["L116 Exception handler"]
    N93["L117 Expr logger.info"]
    N94["L118 Expr log_etl"]
    N95["L119 Expr log_etl"]
    N96["L120 Expr log_etl"]
    N97["L121 Expr spark.stop"]
    N98["L122 Expr sys.exit"]
    N99["L127 Assign "]
    N100["L128 Try"]
    N101["L129 Expr log_etl"]
    N102["L131 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N103["L132 Assign "]
    N104["L133 Assign df_gl.select_ col().cast().alias_ col().alias_ col().cast_ col_ col"]
    N105["L135 Exception handler"]
    N106["L136 Expr logger.warning"]
    N107["L137 Expr log_etl"]
    N108["L138 Try"]
    N109["L139 Expr log_etl"]
    N110["L140 Assign "]
    N111["L143 Assign read_oracle"]
    N112["L145 Exception handler"]
    N113["L146 Expr logger.critical"]
    N114["L147 Expr log_etl"]
    N115["L148 Assign spark.createDataFrame"]
    N116["L149 Expr logger.info"]
    N117["L150 Expr spark.stop"]
    N118["L151 Expr sys.exit"]
    N119["L153 Assign df_gl.select().withColumn_ F.lit().cast_ df_gl.select_ T.DecimalType_ F.lit"]
    N120["L156 Assign "]
    N121["L157 Try"]
    N122["L159 Expr log_etl"]
    N123["L160 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N124["L161 Assign "]
    N125["L162 Assign df_cbs.select_ col().cast().alias_ col_ col().cast_ col"]
    N126["L163 Exception handler"]
    N127["L164 Expr logger.warning"]
    N128["L165 Expr log_etl"]
    N129["L166 Try"]
    N130["L167 Expr log_etl"]
    N131["L168 Assign "]
    N132["L171 Assign read_oracle"]
    N133["L173 Exception handler"]
    N134["L174 Expr logger.critical"]
    N135["L175 Expr log_etl"]
    N136["L176 Assign spark.createDataFrame"]
    N137["L177 Expr logger.info"]
    N138["L178 Expr spark.stop"]
    N139["L179 Expr sys.exit"]
    N140["L181 Assign df_cbs.select().withColumn_ F.lit().cast_ df_cbs.select_ T.DecimalType_ F.lit"]
    N141["L185 Assign df_gl2.unionByName"]
    N142["L186 Assign union_df.groupBy().agg().withColumn().select().filter_ union_df.groupBy().agg().withColumn().select_ col_ union_df.groupBy().agg().withCol"]
    N143["L197 Assign "]
    N144["L198 Try"]
    N145["L199 Expr log_etl"]
    N146["L200 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N147["L201 Assign df_prev.select_ col().cast().alias_ col_ col_ col().cast_ col"]
    N148["L202 Assign "]
    N149["L204 Exception handler"]
    N150["L205 Expr logger.error"]
    N151["L206 Expr log_etl"]
    N152["L207 Try"]
    N153["L208 Expr log_etl"]
    N154["L209 Assign "]
    N155["L213 Assign read_oracle"]
    N156["L215 Exception handler"]
    N157["L216 Expr logger.error"]
    N158["L217 Expr log_etl"]
    N159["L218 Assign spark.createDataFrame"]
    N160["L219 Expr logger.info"]
    N161["L220 Expr spark.stop"]
    N162["L222 Assign df_raw.join().withColumn().withColumn().withColumn_ F.when().otherwise_ df_raw.join().withColumn().withColumn_ F.col_ when().when().when()"]
    N163["L251 Assign df_joined.withColumn().withColumn().withColumn().withColumn().select_ col().alias_ df_joined.withColumn().withColumn().withColumn().withCo"]
    N164["L271 Expr df_split.cache"]
    N165["L272 Assign F.when().otherwise_ F.when().otherwise_ F.when().otherwise_ F.when().otherwise_ F.when().otherwise_ F.col_ F.substring_ F.substring_ F.sub"]
    N166["L332 Assign "]
    N167["L333 For"]
    N168["L334 If condition (see source)"]
    N169["L335 Assign when"]
    N170["L334 orelse"]
    N171["L337 Assign head_column.when"]
    N172["L339 Assign head_column.otherwise_ F.when().otherwise_ F.when_ F.col"]
    N173["L343 Assign df_split.withColumn"]
    N174["L344 Expr final_df.show"]
    N175["L350 Try"]
    N176["L351 Expr log_etl"]
    N177["L352 Assign "]
    N178["L357 Assign read_oracle"]
    N179["L359 Exception handler"]
    N180["L360 Expr logger.error"]
    N181["L361 Expr log_etl"]
    N182["L363 Assign final_df.join_ broadcast_ cgl_list.select().withColumn_ lit_ cgl_list.select_ col().alias_ col"]
    N183["L370 Assign df_validated_branch.filter().select_ df_validated_branch.filter_ col().isNotNull_ col"]
    N184["L387 Expr final_df.cache"]
    N185["L389 Try"]
    N186["L390 Expr log_etl"]
    N187["L391 Expr write_oracle"]
    N188["L392 If condition (see source)"]
    N189["L393 Expr logger.info"]
    N190["L394 Expr log_etl"]
    N191["L392 orelse"]
    N192["L396 Expr log_etl"]
    N193["L397 Expr logger.info"]
    N194["L398 If condition (see source)"]
    N195["L399 Expr logger.info"]
    N196["L400 Expr log_etl"]
    N197["L398 orelse"]
    N198["L402 Expr logger.info"]
    N199["L403 Expr log_etl"]
    N200["L404 If condition (see source)"]
    N201["L405 Expr logger.info"]
    N202["L406 Expr log_etl"]
    N203["L404 orelse"]
    N204["L408 Expr logger.info"]
    N205["L409 Expr log_etl"]
    N206["L410 Expr logger.info"]
    N207["L411 Expr log_etl"]
    N208["L412 Expr logger.info"]
    N209["L413 Expr log_etl"]
    N210["L417 Expr log_etl"]
    N211["L419 Exception handler"]
    N212["L420 Expr logger.error"]
    N213["L421 Expr log_etl"]
    N214["L422 If condition (see source)"]
    N215["L424 Expr log_etl"]
    N216["L422 orelse"]
    N217["L426 Expr log_etl"]
    N218["L428 If condition (see source)"]
    N219["L429 Expr log_etl"]
    N220["L428 orelse"]
    N221["L431 Expr log_etl"]
    N222["L432 If condition (see source)"]
    N223["L433 Expr log_etl"]
    N224["L432 orelse"]
    N225["L435 Expr log_etl"]
    N226["L437 Expr log_etl"]
    N227["L438 Expr log_etl"]
    N228["L439 Expr spark.stop"]
    N229["L442 Assign today.strftime"]
    N230["L443 Assign "]
    N231["L444 Assign "]
    N232["L445 Assign "]
    N233["L446 Assign "]
    N234["L447 Assign "]
    N235["L448 Expr logger.info"]
    N236["L451 Assign final_df.select_ col().cast().alias_ concat().cast().alias_ col().cast_ col().cast_ T.DecimalType_ col().cast_ concat().cast_ col_ col_ co"]
    N237["L452 Expr log_etl"]
    N238["L453 Try"]
    N239["L454 Expr dl_df.write.format().mode().option().save_ dl_df.write.format().mode().option_ dl_df.write.format().mode_ dl_df.write.format"]
    N240["L455 If condition (see source)"]
    N241["L456 Expr logger.info"]
    N242["L457 Expr log_etl"]
    N243["L455 orelse"]
    N244["L459 Expr log_etl"]
    N245["L460 Expr logger.info"]
    N246["L461 If condition (see source)"]
    N247["L462 Expr logger.info"]
    N248["L463 Expr log_etl"]
    N249["L461 orelse"]
    N250["L465 Expr logger.info"]
    N251["L466 Expr log_etl"]
    N252["L467 If condition (see source)"]
    N253["L468 Expr logger.info"]
    N254["L469 Expr log_etl"]
    N255["L467 orelse"]
    N256["L471 Expr logger.info"]
    N257["L472 Expr log_etl"]
    N258["L473 Expr logger.info"]
    N259["L474 Expr log_etl"]
    N260["L475 Expr log_etl"]
    N261["L477 Exception handler"]
    N262["L478 If condition (see source)"]
    N263["L480 Expr log_etl"]
    N264["L478 orelse"]
    N265["L482 Expr log_etl"]
    N266["L484 If condition (see source)"]
    N267["L485 Expr log_etl"]
    N268["L484 orelse"]
    N269["L487 Expr log_etl"]
    N270["L488 If condition (see source)"]
    N271["L489 Expr log_etl"]
    N272["L488 orelse"]
    N273["L491 Expr log_etl"]
    N274["L493 Expr log_etl"]
    N275["L494 Expr log_etl"]
    N276["L495 Expr log_etl"]
    N277["L496 Expr spark.stop"]
    N278["L497 Expr sys.exit"]
    N279["L499 Assign final_df.groupBy().agg().alias_ final_df.groupBy().agg_ count().alias_ sum().alias_ final_df.groupBy_ count_ sum_ when().otherwise_ when_ "]
    N280["L507 Assign nested_summary.groupBy().agg_ collect_list().alias_ nested_summary.groupBy_ collect_list_ struct_ col_ col_ col"]
    N281["L521 Assign summary.select_ to_json().alias_ to_json_ struct_ col_ col"]
    N282["L525 Assign nested_summary_json.isEmpty_ nested_summary_json.collect"]
    N283["L527 Expr nested_summary_json.show"]
    N284["L528 Expr log_etl"]
    N285["L529 Expr log_etl"]
    N286["L530 Expr logger.info"]
    N287["L531 Expr final_df.unpersist"]
    N288["L532 Expr df_split.unpersist"]
    N289["L533 Try"]
    N290["L534 Expr cgl_suspense_report_fun"]
    N291["L535 Exception handler"]
    N292["L536 Expr print"]
    N293["L537 Expr spark.stop"]
    N294["L538 Expr sys.exit"]
    N295["L540 Exception handler"]
    N296["L541 Expr print"]
    N297["L542 Expr log_etl"]
    N298["L543 Expr spark.stop"]
    N299["L544 Expr sys.exit"]
    N300["L549 If condition (see source)"]
    N301["L550 Expr main"]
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
    N27 --> N28
    N28 --> N29
    N28 --> N30
    N28 --> N31
    N28 --> N32
    N28 --> N33
    N28 --> N34
    N28 --> N35
    N28 --> N36
    N28 --> N37
    N28 --> N38
    N28 --> N39
    N28 --> N40
    N28 --> N41
    N28 --> N42
    N28 --> N43
    N28 --> N44
    N28 --> N45
    N28 --> N46
    N28 --> N47
    N28 --> N48
    N28 --> N49
    N28 --> N50
    N28 --> N51
    N28 --> N52
    N28 --> N53
    N28 --> N54
    N28 --> N55
    N28 --> N56
    N28 --> N57
    N28 --> N58
    N28 --> N59
    N28 --> N60
    N28 --> N61
    N28 --> N62
    N28 --> N63
    N28 --> N64
    N28 --> N65
    N65 --> N66
    N65 --> N67
    N67 --> N68
    N67 --> N69
    N67 --> N70
    N67 --> N71
    N67 --> N72
    N67 --> N73
    N67 --> N74
    N67 --> N75
    N67 --> N76
    N67 --> N77
    N67 --> N78
    N67 --> N79
    N67 --> N80
    N67 --> N81
    N65 --> N82
    N82 --> N83
    N82 --> N84
    N82 --> N85
    N82 --> N86
    N65 --> N87
    N87 --> N88
    N87 --> N89
    N87 --> N90
    N87 --> N91
    N65 --> N92
    N92 --> N93
    N92 --> N94
    N92 --> N95
    N92 --> N96
    N92 --> N97
    N92 --> N98
    N28 --> N99
    N28 --> N100
    N100 --> N101
    N100 --> N102
    N100 --> N103
    N100 --> N104
    N28 --> N105
    N105 --> N106
    N105 --> N107
    N105 --> N108
    N108 --> N109
    N108 --> N110
    N108 --> N111
    N105 --> N112
    N112 --> N113
    N112 --> N114
    N112 --> N115
    N112 --> N116
    N112 --> N117
    N112 --> N118
    N28 --> N119
    N28 --> N120
    N28 --> N121
    N121 --> N122
    N121 --> N123
    N121 --> N124
    N121 --> N125
    N28 --> N126
    N126 --> N127
    N126 --> N128
    N126 --> N129
    N129 --> N130
    N129 --> N131
    N129 --> N132
    N126 --> N133
    N133 --> N134
    N133 --> N135
    N133 --> N136
    N133 --> N137
    N133 --> N138
    N133 --> N139
    N28 --> N140
    N28 --> N141
    N28 --> N142
    N28 --> N143
    N28 --> N144
    N144 --> N145
    N144 --> N146
    N144 --> N147
    N144 --> N148
    N28 --> N149
    N149 --> N150
    N149 --> N151
    N149 --> N152
    N152 --> N153
    N152 --> N154
    N152 --> N155
    N149 --> N156
    N156 --> N157
    N156 --> N158
    N156 --> N159
    N156 --> N160
    N156 --> N161
    N28 --> N162
    N28 --> N163
    N28 --> N164
    N28 --> N165
    N28 --> N166
    N28 --> N167
    N167 --> N168
    N168 --> N169
    N167 --> N170
    N170 --> N171
    N28 --> N172
    N28 --> N173
    N28 --> N174
    N28 --> N175
    N175 --> N176
    N175 --> N177
    N175 --> N178
    N28 --> N179
    N179 --> N180
    N179 --> N181
    N28 --> N182
    N28 --> N183
    N28 --> N184
    N28 --> N185
    N185 --> N186
    N185 --> N187
    N185 --> N188
    N188 --> N189
    N188 --> N190
    N185 --> N191
    N191 --> N192
    N191 --> N193
    N185 --> N194
    N194 --> N195
    N194 --> N196
    N185 --> N197
    N197 --> N198
    N197 --> N199
    N185 --> N200
    N200 --> N201
    N200 --> N202
    N185 --> N203
    N203 --> N204
    N203 --> N205
    N185 --> N206
    N185 --> N207
    N185 --> N208
    N185 --> N209
    N185 --> N210
    N28 --> N211
    N211 --> N212
    N211 --> N213
    N211 --> N214
    N214 --> N215
    N211 --> N216
    N216 --> N217
    N211 --> N218
    N218 --> N219
    N211 --> N220
    N220 --> N221
    N211 --> N222
    N222 --> N223
    N211 --> N224
    N224 --> N225
    N211 --> N226
    N211 --> N227
    N211 --> N228
    N28 --> N229
    N28 --> N230
    N28 --> N231
    N28 --> N232
    N28 --> N233
    N28 --> N234
    N28 --> N235
    N28 --> N236
    N28 --> N237
    N28 --> N238
    N238 --> N239
    N238 --> N240
    N240 --> N241
    N240 --> N242
    N238 --> N243
    N243 --> N244
    N243 --> N245
    N238 --> N246
    N246 --> N247
    N246 --> N248
    N238 --> N249
    N249 --> N250
    N249 --> N251
    N238 --> N252
    N252 --> N253
    N252 --> N254
    N238 --> N255
    N255 --> N256
    N255 --> N257
    N238 --> N258
    N238 --> N259
    N238 --> N260
    N28 --> N261
    N261 --> N262
    N262 --> N263
    N261 --> N264
    N264 --> N265
    N261 --> N266
    N266 --> N267
    N261 --> N268
    N268 --> N269
    N261 --> N270
    N270 --> N271
    N261 --> N272
    N272 --> N273
    N261 --> N274
    N261 --> N275
    N261 --> N276
    N261 --> N277
    N261 --> N278
    N28 --> N279
    N28 --> N280
    N28 --> N281
    N28 --> N282
    N28 --> N283
    N28 --> N284
    N28 --> N285
    N28 --> N286
    N28 --> N287
    N28 --> N288
    N28 --> N289
    N289 --> N290
    N28 --> N291
    N291 --> N292
    N28 --> N293
    N28 --> N294
    N27 --> N295
    N295 --> N296
    N295 --> N297
    N295 --> N298
    N295 --> N299
    N0 --> N300
    N300 --> N301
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
    P->>U: L35 get_hdfs_base
    P->>U: L37 create_spark_session
    P->>U: L40 spark.conf.set
    P->>U: L41 spark.conf.set
    P->>U: L42 spark.conf.set
    P->>U: L43 spark.conf.set
    P->>U: L44 spark.conf.set
    P->>U: L46 get_etl_date
    P->>U: L48 print
    P->>U: L49 timedelta
    P->>U: L50 today.strftime
    P->>U: L51 print
    P->>U: L53 get_process_run_id
    P->>U: L53 len
    P->>U: L54 get_run_id
    P->>U: L55 setup_logger
    P->>U: L56 log_etl
    P->>U: L57 logger.info
    P->>U: L60 today.strftime
    P->>U: L61 today.strftime
    P->>U: L63 yesterday.strftime
    P->>U: L64 paths_for_read
    P->>U: L70 logger.info
    P->>U: L71 logger.info
    P->>U: L72 logger.info
    P->>U: L73 logger.info
    P->>U: L76 tables_to_read
    P->>U: L81 print
    P->>U: L83 today.strftime
    P->>U: L85 log_etl
    P->>U: L87 get_oracle_properties
    P->>U: L93 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L98 conn.setAutoCommit
    P->>U: L99 conn.createStatement
    P->>U: L100 print
    P->>U: L101 statement.execute
    P->>U: L102 conn.commit
    P->>U: L103 logger.info
    P->>U: L104 log_etl
    P->>U: L106 logger.error
    P->>U: L107 log_etl
    P->>U: L108 spark.stop
    P->>U: L109 sys.exit
    P->>U: L112 log_etl
    P->>U: L113 DeltaTable.forPath
    P->>U: L114 delta_table.delete
    P->>U: L115 log_etl
    P->>U: L117 logger.info
    P->>U: L118 log_etl
    P->>U: L119 log_etl
    P->>U: L120 log_etl
    P->>U: L121 spark.stop
    P->>U: L122 sys.exit
    P->>U: L129 log_etl
    P->>U: L131 col
    P->>U: L131 spark.read.format
    P->>U: L131 spark.read.format().load
    P->>U: L131 spark.read.format().load().filter
    P->>U: L133 col
    P->>U: L133 col
    P->>U: L133 col().alias
    P->>U: L133 col().cast
    P->>U: L133 col().cast().alias
    P->>U: L133 df_gl.select
    P->>U: L136 logger.warning
    P->>U: L137 log_etl
    P->>U: L139 log_etl
    P->>U: L143 read_oracle
    P->>U: L146 logger.critical
    P->>U: L147 log_etl
    P->>U: L148 spark.createDataFrame
    P->>U: L149 logger.info
    P->>U: L150 spark.stop
    P->>U: L151 sys.exit
    P->>U: L153 df_gl.select
    P->>U: L153 df_gl.select().withColumn
    P->>U: L154 F.lit
    P->>U: L154 F.lit().cast
    P->>U: L154 T.DecimalType
    P->>U: L159 log_etl
    P->>U: L160 col
    P->>U: L160 spark.read.format
    P->>U: L160 spark.read.format().load
    P->>U: L160 spark.read.format().load().filter
    P->>U: L162 col
    P->>U: L162 col
    P->>U: L162 col().cast
    P->>U: L162 col().cast().alias
    P->>U: L162 df_cbs.select
    P->>U: L164 logger.warning
    P->>U: L165 log_etl
    P->>U: L167 log_etl
    P->>U: L171 read_oracle
    P->>U: L174 logger.critical
    P->>U: L175 log_etl
    P->>U: L176 spark.createDataFrame
    P->>U: L177 logger.info
    P->>U: L178 spark.stop
    P->>U: L179 sys.exit
    P->>U: L181 df_cbs.select
    P->>U: L181 df_cbs.select().withColumn
    P->>U: L182 F.lit
    P->>U: L182 F.lit().cast
    P->>U: L182 T.DecimalType
    P->>U: L185 df_gl2.unionByName
    P->>U: L187 union_df.groupBy
    P->>U: L187 union_df.groupBy().agg
    P->>U: L187 union_df.groupBy().agg().withColumn
    P->>U: L187 union_df.groupBy().agg().withColumn().select
    P->>U: L187 union_df.groupBy().agg().withColumn().select().filter
    P->>U: L189 F.sum
    P->>U: L189 F.sum().alias
    P->>U: L190 F.sum
    P->>U: L190 F.sum().alias
    P->>U: L192 F.col
    P->>U: L192 F.col
    P->>U: L193 col
    P->>U: L199 log_etl
    P->>U: L200 col
    P->>U: L200 spark.read.format
    P->>U: L200 spark.read.format().load
    P->>U: L200 spark.read.format().load().filter
    P->>U: L201 col
    P->>U: L201 col
    P->>U: L201 col
    P->>U: L201 col().cast
    P->>U: L201 col().cast().alias
    P->>U: L201 df_prev.select
    P->>U: L205 logger.error
    P->>U: L206 log_etl
    P->>U: L208 log_etl
    P->>U: L213 read_oracle
    P->>U: L216 logger.error
    P->>U: L217 log_etl
    P->>U: L218 spark.createDataFrame
    P->>U: L219 logger.info
    P->>U: L220 spark.stop
    P->>U: L223 df_raw.join
    P->>U: L223 df_raw.join().withColumn
    P->>U: L223 df_raw.join().withColumn().withColumn
    P->>U: L223 df_raw.join().withColumn().withColumn().withColumn
    P->>U: L226 F.coalesce
    P->>U: L226 F.col
    P->>U: L226 F.lit
    P->>U: L227 F.coalesce
    P->>U: L227 F.col
    P->>U: L227 F.lit
    P->>U: L231 col
    P->>U: L231 col().isNull
    P->>U: L231 when
    P->>U: L231 when().when
    P->>U: L231 when().when().when
    P->>U: L231 when().when().when().otherwise
    P->>U: L233 col
    P->>U: L233 col
    P->>U: L237 col
    P->>U: L237 col
    P->>U: L243 F.when
    P->>U: L243 F.when().otherwise
    P->>U: L244 F.col
    P->>U: L245 F.lit
    P->>U: L245 F.to_date
    P->>U: L247 F.col
    P->>U: L252 df_joined.withColumn
    P->>U: L252 df_joined.withColumn().withColumn
    P->>U: L252 df_joined.withColumn().withColumn().withColumn
    P->>U: L252 df_joined.withColumn().withColumn().withColumn().withColumn
    P->>U: L252 df_joined.withColumn().withColumn().withColumn().withColumn().select
    P->>U: L253 col
    P->>U: L253 substring
    P->>U: L254 col
    P->>U: L254 substring
    P->>U: L255 col
    P->>U: L255 substring
    P->>U: L256 F.lit
    P->>U: L256 F.to_date
    P->>U: L264 col
    P->>U: L264 col().alias
    P->>U: L271 df_split.cache
    P->>U: L273 F.col
    P->>U: L275 F.col
    P->>U: L275 F.substring
    P->>U: L277 F.col
    P->>U: L277 F.substring
    P->>U: L278 F.col
    P->>U: L278 F.substring
    P->>U: L279 F.col
    P->>U: L279 F.substring
    P->>U: L282 F.col
    P->>U: L282 F.substring
    P->>U: L283 F.col
    P->>U: L283 F.substring
    P->>U: L283 F.when
    P->>U: L283 F.when().otherwise
    P->>U: L287 F.col
    P->>U: L287 F.substring
    P->>U: L288 F.col
    P->>U: L288 F.substring
    P->>U: L289 F.col
    P->>U: L289 F.substring
    P->>U: L292 F.col
    P->>U: L292 F.substring
    P->>U: L293 F.col
    P->>U: L293 F.when
    P->>U: L293 F.when().otherwise
    P->>U: L297 F.col
    P->>U: L297 F.substring
    P->>U: L298 F.col
    P->>U: L298 F.when
    P->>U: L298 F.when().otherwise
    P->>U: L300 F.col
    P->>U: L300 F.substring
    P->>U: L301 F.col
    P->>U: L301 F.substring
    P->>U: L302 F.col
    P->>U: L302 F.substring
    P->>U: L303 F.col
    P->>U: L303 F.substring
    P->>U: L306 F.col
    P->>U: L307 F.when
    P->>U: L307 F.when().otherwise
    P->>U: L308 F.col
    P->>U: L308 F.col().isin
    P->>U: L323 F.col
    P->>U: L324 F.col
    P->>U: L327 F.col
    P->>U: L327 F.substring
    P->>U: L328 F.col
    P->>U: L328 F.when
    P->>U: L328 F.when().otherwise
    P->>U: L335 when
    P->>U: L337 head_column.when
    P->>U: L339 head_column.otherwise
    P->>U: L340 F.col
    P->>U: L340 F.when
    P->>U: L340 F.when().otherwise
    P->>U: L343 df_split.withColumn
    P->>U: L344 final_df.show
    P->>U: L351 log_etl
    P->>U: L357 read_oracle
    P->>U: L360 logger.error
    P->>U: L361 log_etl
    P->>U: L363 final_df.join
    P->>U: L364 broadcast
    P->>U: L364 cgl_list.select
    P->>U: L364 cgl_list.select().withColumn
    P->>U: L364 col
    P->>U: L364 col().alias
    P->>U: L364 lit
    P->>U: L370 col
    P->>U: L370 col().isNotNull
    P->>U: L370 df_validated_branch.filter
    P->>U: L370 df_validated_branch.filter().select
    P->>U: L387 final_df.cache
    P->>U: L390 log_etl
    P->>U: L391 write_oracle
    P->>U: L393 logger.info
    P->>U: L394 log_etl
    P->>U: L396 log_etl
    P->>U: L397 logger.info
    P->>U: L399 logger.info
    P->>U: L400 log_etl
    P->>U: L402 logger.info
    P->>U: L403 log_etl
    P->>U: L405 logger.info
    P->>U: L406 log_etl
    P->>U: L408 logger.info
    P->>U: L409 log_etl
    P->>U: L410 logger.info
    P->>U: L411 log_etl
    P->>U: L412 logger.info
    P->>U: L413 log_etl
    P->>U: L417 log_etl
    P->>U: L420 logger.error
    P->>U: L421 log_etl
    P->>U: L424 log_etl
    P->>U: L426 log_etl
    P->>U: L429 log_etl
    P->>U: L431 log_etl
    P->>U: L433 log_etl
    P->>U: L435 log_etl
    P->>U: L437 log_etl
    P->>U: L438 log_etl
    P->>U: L439 spark.stop
    P->>U: L442 today.strftime
    P->>U: L448 logger.info
    P->>U: L451 T.DecimalType
    P->>U: L451 col
    P->>U: L451 col
    P->>U: L451 col
    P->>U: L451 col
    P->>U: L451 col
    P->>U: L451 col
    P->>U: L451 col().cast
    P->>U: L451 col().cast
    P->>U: L451 col().cast
    P->>U: L451 col().cast().alias
    P->>U: L451 concat
    P->>U: L451 concat().cast
    P->>U: L451 concat().cast().alias
    P->>U: L451 final_df.select
    P->>U: L452 log_etl
    P->>U: L454 dl_df.write.format
    P->>U: L454 dl_df.write.format().mode
    P->>U: L454 dl_df.write.format().mode().option
    P->>U: L454 dl_df.write.format().mode().option().save
    P->>U: L456 logger.info
    P->>U: L457 log_etl
    P->>U: L459 log_etl
    P->>U: L460 logger.info
    P->>U: L462 logger.info
    P->>U: L463 log_etl
    P->>U: L465 logger.info
    P->>U: L466 log_etl
    P->>U: L468 logger.info
    P->>U: L469 log_etl
    P->>U: L471 logger.info
    P->>U: L472 log_etl
    P->>U: L473 logger.info
    P->>U: L474 log_etl
    P->>U: L475 log_etl
    P->>U: L480 log_etl
    P->>U: L482 log_etl
    P->>U: L485 log_etl
    P->>U: L487 log_etl
    P->>U: L489 log_etl
    P->>U: L491 log_etl
    P->>U: L493 log_etl
    P->>U: L494 log_etl
    P->>U: L495 log_etl
    P->>U: L496 spark.stop
    P->>U: L497 sys.exit
    P->>U: L499 final_df.groupBy().agg().alias
    P->>U: L500 final_df.groupBy
    P->>U: L500 final_df.groupBy().agg
    P->>U: L503 count
    P->>U: L503 count().alias
    P->>U: L504 col
    P->>U: L504 sum
    P->>U: L504 sum().alias
    P->>U: L504 when
    P->>U: L504 when().otherwise
    P->>U: L508 nested_summary.groupBy
    P->>U: L508 nested_summary.groupBy().agg
    P->>U: L511 collect_list
    P->>U: L511 collect_list().alias
    P->>U: L512 struct
    P->>U: L513 col
    P->>U: L514 col
    P->>U: L515 col
    P->>U: L521 summary.select
    P->>U: L522 col
    P->>U: L522 col
    P->>U: L522 struct
    P->>U: L522 to_json
    P->>U: L522 to_json().alias
    P->>U: L525 nested_summary_json.collect
    P->>U: L525 nested_summary_json.isEmpty
    P->>U: L527 nested_summary_json.show
    P->>U: L528 log_etl
    P->>U: L529 log_etl
    P->>U: L530 logger.info
    P->>U: L531 final_df.unpersist
    P->>U: L532 df_split.unpersist
    P->>U: L534 cgl_suspense_report_fun
    P->>U: L536 print
    P->>U: L537 spark.stop
    P->>U: L538 sys.exit
    P->>U: L541 print
    P->>U: L542 log_etl
    P->>U: L543 spark.stop
    P->>U: L544 sys.exit
    P->>U: L550 main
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
    N0["Difference"]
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
    M0[src/Scripts/Difference.py]
    M1[common/cgl_suspense_report.py]
    M2[common/constants.py]
    M3[common/createSpark.py]
    M4[common/date_converter.py]
    M5[common/dateUtil.py]
    M6[common/fileUtil.py]
    M7[common/log_etl_modified.py]
    M8[common/logger.py]
    M9[common/processRun.py]
    M10[common/properties.py]
    M11[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
