# GLIF_data_transfer

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/GLIF_data_transfer.py"]
    N1["common/batch_journal_id.py"]
    N2["common/check_monthend.py"]
    N3["common/constants.py"]
    N4["common/create_path_if_not_exists.py"]
    N5["common/createSpark.py"]
    N6["common/date_converter.py"]
    N7["common/dateUtil.py"]
    N8["common/fileUtil.py"]
    N9["common/log_etl_modified.py"]
    N10["common/logger.py"]
    N11["common/pattern.py"]
    N12["common/PPF_FCNB.py"]
    N13["common/processRun.py"]
    N14["common/properties.py"]
    N15["common/provision.py"]
    N16["common/read_write_oracle.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N5
    N0 --> N7
    N0 --> N8
    N0 --> N9
    N0 --> N10
    N0 --> N12
    N0 --> N13
    N0 --> N14
    N0 --> N15
    N0 --> N16
    N1 --> N16
    N2 --> N5
    N2 --> N7
    N2 --> N8
    N2 --> N13
    N7 --> N14
    N8 --> N7
    N8 --> N14
    N9 --> N14
    N9 --> N16
    N12 --> N4
    N12 --> N5
    N12 --> N6
    N12 --> N7
    N12 --> N8
    N12 --> N14
    N12 --> N16
    N13 --> N14
    N15 --> N1
    N15 --> N2
    N15 --> N5
    N15 --> N7
    N15 --> N8
    N15 --> N10
    N15 --> N11
    N15 --> N13
    N15 --> N14
    N15 --> N16
    N16 --> N14
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L3 Import"]
    N2["L4 ImportFrom"]
    N3["L5 ImportFrom"]
    N4["L6 ImportFrom"]
    N5["L7 ImportFrom"]
    N6["L8 ImportFrom"]
    N7["L10 ImportFrom"]
    N8["L11 ImportFrom"]
    N9["L12 ImportFrom"]
    N10["L13 ImportFrom"]
    N11["L14 ImportFrom"]
    N12["L15 ImportFrom"]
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
    N23["L29 Assign get_hdfs_base"]
    N24["L30 Assign create_spark_session"]
    N25["L38 Assign get_etl_date"]
    N26["L39 Assign timedelta"]
    N27["L41 Assign today.strftime"]
    N28["L42 Assign etl_plus_1_date.strftime"]
    N29["L44 Assign today.strftime"]
    N30["L46 Assign get_batch_id"]
    N31["L50 Try"]
    N32["L51 Assign get_journal_id"]
    N33["L52 Exception handler"]
    N34["L53 Expr print"]
    N35["L54 Expr spark.stop"]
    N36["L55 Expr sys.exit"]
    N37["L57 Assign "]
    N38["L59 Assign datetime.strptime"]
    N39["L60 Assign date_obj.strftime"]
    N40["L61 Assign date_obj.strftime"]
    N41["L62 Assign date_obj.strftime"]
    N42["L63 Assign read_oracle"]
    N43["L64 Expr interest_date.show"]
    N44["L65 Assign interest_date.select().first_ interest_date.select"]
    N45["L66 Assign interest_date.select().first_ interest_date.select"]
    N46["L67 Expr print"]
    N47["L68 Expr print"]
    N48["L69 Expr print"]
    N49["L70 Expr print"]
    N50["L71 Assign "]
    N51["L73 If condition (see source)"]
    N52["L74 Expr print"]
    N53["L75 Assign get_financial_month"]
    N54["L76 Expr print"]
    N55["L77 Expr print"]
    N56["L80 Assign "]
    N57["L81 Assign get_run_id"]
    N58["L82 Assign setup_logger"]
    N59["L84 Assign get_process_run_id_ len"]
    N60["L89 Expr logger.info"]
    N61["L90 Expr log_etl"]
    N62["L92 Assign paths_for_read"]
    N63["L93 Assign "]
    N64["L94 Assign tables_to_read"]
    N65["L95 Assign "]
    N66["L96 Assign "]
    N67["L98 If condition (see source)"]
    N68["L99 Expr log_etl"]
    N69["L100 Try"]
    N70["L101 Assign get_oracle_properties"]
    N71["L102 Assign "]
    N72["L103 Assign "]
    N73["L104 Assign "]
    N74["L105 Assign "]
    N75["L106 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N76["L108 Assign "]
    N77["L111 Expr conn.setAutoCommit"]
    N78["L112 Assign conn.createStatement"]
    N79["L113 Expr print"]
    N80["L114 Expr logger.info"]
    N81["L115 Expr statement.execute"]
    N82["L116 Expr conn.commit"]
    N83["L117 Expr logger.info"]
    N84["L118 Expr log_etl"]
    N85["L119 Exception handler"]
    N86["L120 Expr logger.error"]
    N87["L121 Expr log_etl"]
    N88["L122 Expr spark.stop"]
    N89["L123 Expr sys.exit"]
    N90["L125 Try"]
    N91["L126 Assign "]
    N92["L131 Expr conn.setAutoCommit"]
    N93["L132 Assign conn.createStatement"]
    N94["L133 Expr print"]
    N95["L134 Expr statement.execute"]
    N96["L135 Expr conn.commit"]
    N97["L137 Exception handler"]
    N98["L138 Expr logger.error"]
    N99["L139 Expr spark.stop"]
    N100["L140 Expr sys.exit"]
    N101["L142 Exception handler"]
    N102["L143 Expr logger.error"]
    N103["L144 Expr log_etl"]
    N104["L145 Expr spark.stop"]
    N105["L146 Expr sys.exit"]
    N106["L164 Expr log_etl"]
    N107["L165 Assign "]
    N108["L179 Try"]
    N109["L181 Expr logger.info"]
    N110["L182 Expr log_etl"]
    N111["L183 Assign paths_for_read"]
    N112["L184 Assign "]
    N113["L185 Assign spark.read.format().load().filter().withColumns().select_ col().alias_ spark.read.format().load().filter().withColumns_ col_ spark.read.fo"]
    N114["L191 Expr logger.info"]
    N115["L192 Expr log_etl"]
    N116["L194 Exception handler"]
    N117["L195 Expr print"]
    N118["L199 Try"]
    N119["L200 Assign read_oracle"]
    N120["L202 Expr log_etl"]
    N121["L204 Exception handler"]
    N122["L205 Expr logger.error"]
    N123["L206 Expr log_etl"]
    N124["L207 Expr spark.stop"]
    N125["L208 Expr exit"]
    N126["L210 Expr closing_balance_df.cache"]
    N127["L216 Assign "]
    N128["L219 If condition (see source)"]
    N129["L221 Expr logger.info"]
    N130["L222 Expr log_etl"]
    N131["L224 If condition (see source)"]
    N132["L225 Assign interest_cap_func"]
    N133["L226 Assign opening_balance_df.withColumn_ lit().cast_ DateType_ lit"]
    N134["L224 orelse"]
    N135["L233 Assign closing_balance_df.withColumn_ lit().cast_ DateType_ lit"]
    N136["L238 Expr log_etl"]
    N137["L241 If condition (see source)"]
    N138["L242 Try"]
    N139["L243 If condition (see source)"]
    N140["L244 Expr print"]
    N141["L245 Assign "]
    N142["L250 Expr conn.setAutoCommit"]
    N143["L251 Assign conn.createStatement"]
    N144["L252 Expr print"]
    N145["L253 Expr statement.execute"]
    N146["L254 Expr conn.commit"]
    N147["L255 Expr log_etl"]
    N148["L256 Expr logger.info"]
    N149["L257 Assign reverse_provision().withColumn_ F.to_date_ reverse_provision_ F.lit"]
    N150["L260 Try"]
    N151["L261 Expr print"]
    N152["L262 Expr write_oracle"]
    N153["L263 Exception handler"]
    N154["L264 Expr log_etl"]
    N155["L265 Expr logger.info"]
    N156["L267 Assign final_df.withColumn().withColumn_ final_df.withColumn_ col_ col_ F.to_date_ F.lit"]
    N157["L270 Try"]
    N158["L273 Assign "]
    N159["L274 Assign read_oracle"]
    N160["L275 Assign final_df.join().select().withColumn().withColumn_ round().cast_ final_df.join().select().withColumn_ DecimalType_ when().otherwise_ round_"]
    N161["L297 Assign df_converted.select"]
    N162["L305 Assign opening_balance_df.unionByName"]
    N163["L306 Assign opening_balance_df.groupBy().agg_ sum().alias_ sum().alias_ F.first().alias_ opening_balance_df.groupBy_ sum_ sum_ F.first_ col_ col_ col"]
    N164["L319 Expr log_etl"]
    N165["L321 Exception handler"]
    N166["L322 Expr logger.info"]
    N167["L323 Expr log_etl"]
    N168["L325 Exception handler"]
    N169["L326 Expr log_etl"]
    N170["L327 Expr logger.error"]
    N171["L219 orelse"]
    N172["L335 Expr logger.info"]
    N173["L336 Try"]
    N174["L337 Assign read_oracle"]
    N175["L338 If condition (see source)"]
    N176["L339 Expr print"]
    N177["L340 Expr spark.stop"]
    N178["L341 Expr sys.exit"]
    N179["L342 Exception handler"]
    N180["L343 Expr print"]
    N181["L345 If condition (see source)"]
    N182["L349 Expr logger.info"]
    N183["L350 Expr log_etl"]
    N184["L351 Expr log_etl"]
    N185["L354 Assign closing_balance_df.withColumn_ lit().cast_ lit"]
    N186["L356 Expr base_df.cache"]
    N187["L358 Assign read_oracle"]
    N188["L359 Assign read_oracle"]
    N189["L363 Assign base_df.join().select_ base_df.join_ F.broadcast_ F.trim_ F.trim_ F.col_ F.col"]
    N190["L369 Assign base_df.filter_ F.col().rlike_ F.col"]
    N191["L370 Assign rule_78_base.filter().distinct_ rule_78_base.filter_ F.trim_ F.col"]
    N192["L373 Assign original_78.withColumn().withColumn().withColumn_ F.negate_ original_78.withColumn().withColumn_ F.col_ F.negate_ original_78.withColumn_ "]
    N193["L378 Assign original_78.unionByName"]
    N194["L382 Assign fwd_base_df.filter().join_ F.broadcast_ fwd_base_df.filter_ F.col"]
    N195["L387 Assign fwd_base_df.filter_ F.col().cast().rlike_ F.col().cast_ F.col().cast_ F.col_ F.col"]
    N196["L395 Assign read_oracle"]
    N197["L397 Expr print"]
    N198["L400 Assign df_5_base.groupBy().agg().withColumn().withColumn().withColumn().withColumn_ lit().cast_ df_5_base.groupBy().agg().withColumn().withColumn"]
    N199["L410 Expr print_ df_5_final.count"]
    N200["L415 Assign read_oracle"]
    N201["L416 Assign circle_profit.withColumn().withColumn().withColumn().withColumn().withColumn_ lit().cast_ circle_profit.withColumn().withColumn().withColu"]
    N202["L422 Assign "]
    N203["L424 Expr print"]
    N204["L426 Expr print"]
    N205["L428 Expr print"]
    N206["L430 Expr print"]
    N207["L433 Assign df_78_final.select().unionByName().unionByName().unionByName().unionByName_ circle_profit.select_ df_78_final.select().unionByName().union"]
    N208["L440 Assign opening_balance_df.groupBy().agg().withColumn().select_ opening_balance_df.groupBy().agg().withColumn_ lit().cast_ opening_balance_df.grou"]
    N209["L444 Expr opening_balance_df.cache"]
    N210["L447 Expr log_etl"]
    N211["L345 orelse"]
    N212["L449 Expr logger.info"]
    N213["L450 Expr log_etl"]
    N214["L456 Expr logger.info"]
    N215["L457 Expr log_etl"]
    N216["L459 Assign opening_balance_df.select_ concat().alias_ col().cast().alias_ col_ concat_ col().cast_ col_ col_ col_ DecimalType_ col"]
    N217["L465 Expr delta_final_df.write.format().mode().option().save_ delta_final_df.write.format().mode().option_ delta_final_df.write.format().mode_ delta_f"]
    N218["L469 Expr logger.info"]
    N219["L470 Expr log_etl"]
    N220["L476 Expr logger.info"]
    N221["L477 Expr log_etl"]
    N222["L479 Expr write_oracle_ opening_balance_df.select_ col_ col_ col_ col_ col().cast_ col().cast_ DecimalType_ DecimalType_ col_ col"]
    N223["L491 If condition (see source)"]
    N224["L492 Expr overwrite_oracle_ opening_balance_df.select_ col_ col_ col_ col_ col().cast_ col().cast_ DecimalType_ DecimalType_ col_ col"]
    N225["L503 Expr logger.info"]
    N226["L504 Expr log_etl"]
    N227["L510 Try"]
    N228["L511 Expr logger.info"]
    N229["L512 Expr log_etl"]
    N230["L514 Assign get_oracle_properties"]
    N231["L515 Assign "]
    N232["L516 Assign "]
    N233["L517 Assign "]
    N234["L519 Assign spark._jvm.java.sql.DriverManager.getConnection"]
    N235["L520 Expr conn.setAutoCommit"]
    N236["L522 Assign conn.createStatement"]
    N237["L524 Assign "]
    N238["L531 Expr stmt.executeUpdate"]
    N239["L532 Expr conn.commit"]
    N240["L534 Expr stmt.close"]
    N241["L535 Expr conn.close"]
    N242["L537 Expr logger.info"]
    N243["L538 Expr log_etl"]
    N244["L540 Exception handler"]
    N245["L541 Expr logger.error"]
    N246["L542 Expr log_etl_ str"]
    N247["L543 Expr spark.stop"]
    N248["L544 Expr sys.exit"]
    N249["L545 Raise"]
    N250["L547 Expr logger.info"]
    N251["L548 Expr log_etl"]
    N252["L549 Expr spark.stop"]
    N253["L550 Expr sys.exit"]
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
    N31 --> N32
    N0 --> N33
    N33 --> N34
    N33 --> N35
    N33 --> N36
    N0 --> N37
    N0 --> N38
    N0 --> N39
    N0 --> N40
    N0 --> N41
    N0 --> N42
    N0 --> N43
    N0 --> N44
    N0 --> N45
    N0 --> N46
    N0 --> N47
    N0 --> N48
    N0 --> N49
    N0 --> N50
    N0 --> N51
    N51 --> N52
    N51 --> N53
    N51 --> N54
    N0 --> N55
    N0 --> N56
    N0 --> N57
    N0 --> N58
    N0 --> N59
    N0 --> N60
    N0 --> N61
    N0 --> N62
    N0 --> N63
    N0 --> N64
    N0 --> N65
    N0 --> N66
    N0 --> N67
    N67 --> N68
    N67 --> N69
    N69 --> N70
    N69 --> N71
    N69 --> N72
    N69 --> N73
    N69 --> N74
    N69 --> N75
    N69 --> N76
    N69 --> N77
    N69 --> N78
    N69 --> N79
    N69 --> N80
    N69 --> N81
    N69 --> N82
    N69 --> N83
    N69 --> N84
    N67 --> N85
    N85 --> N86
    N85 --> N87
    N85 --> N88
    N85 --> N89
    N67 --> N90
    N90 --> N91
    N90 --> N92
    N90 --> N93
    N90 --> N94
    N90 --> N95
    N90 --> N96
    N67 --> N97
    N97 --> N98
    N97 --> N99
    N97 --> N100
    N67 --> N101
    N101 --> N102
    N101 --> N103
    N101 --> N104
    N101 --> N105
    N0 --> N106
    N0 --> N107
    N0 --> N108
    N108 --> N109
    N108 --> N110
    N108 --> N111
    N108 --> N112
    N108 --> N113
    N108 --> N114
    N108 --> N115
    N0 --> N116
    N116 --> N117
    N116 --> N118
    N118 --> N119
    N118 --> N120
    N116 --> N121
    N121 --> N122
    N121 --> N123
    N121 --> N124
    N121 --> N125
    N0 --> N126
    N0 --> N127
    N0 --> N128
    N128 --> N129
    N128 --> N130
    N128 --> N131
    N131 --> N132
    N131 --> N133
    N128 --> N134
    N134 --> N135
    N128 --> N136
    N128 --> N137
    N137 --> N138
    N138 --> N139
    N139 --> N140
    N139 --> N141
    N139 --> N142
    N139 --> N143
    N139 --> N144
    N139 --> N145
    N139 --> N146
    N138 --> N147
    N138 --> N148
    N138 --> N149
    N138 --> N150
    N150 --> N151
    N150 --> N152
    N138 --> N153
    N153 --> N154
    N153 --> N155
    N138 --> N156
    N138 --> N157
    N157 --> N158
    N157 --> N159
    N157 --> N160
    N157 --> N161
    N157 --> N162
    N157 --> N163
    N157 --> N164
    N138 --> N165
    N165 --> N166
    N165 --> N167
    N137 --> N168
    N168 --> N169
    N168 --> N170
    N0 --> N171
    N171 --> N172
    N171 --> N173
    N173 --> N174
    N173 --> N175
    N175 --> N176
    N175 --> N177
    N175 --> N178
    N171 --> N179
    N179 --> N180
    N171 --> N181
    N181 --> N182
    N181 --> N183
    N181 --> N184
    N181 --> N185
    N181 --> N186
    N181 --> N187
    N181 --> N188
    N181 --> N189
    N181 --> N190
    N181 --> N191
    N181 --> N192
    N181 --> N193
    N181 --> N194
    N181 --> N195
    N181 --> N196
    N181 --> N197
    N181 --> N198
    N181 --> N199
    N181 --> N200
    N181 --> N201
    N181 --> N202
    N181 --> N203
    N181 --> N204
    N181 --> N205
    N181 --> N206
    N181 --> N207
    N181 --> N208
    N181 --> N209
    N181 --> N210
    N171 --> N211
    N211 --> N212
    N211 --> N213
    N0 --> N214
    N0 --> N215
    N0 --> N216
    N0 --> N217
    N0 --> N218
    N0 --> N219
    N0 --> N220
    N0 --> N221
    N0 --> N222
    N0 --> N223
    N223 --> N224
    N0 --> N225
    N0 --> N226
    N0 --> N227
    N227 --> N228
    N227 --> N229
    N227 --> N230
    N227 --> N231
    N227 --> N232
    N227 --> N233
    N227 --> N234
    N227 --> N235
    N227 --> N236
    N227 --> N237
    N227 --> N238
    N227 --> N239
    N227 --> N240
    N227 --> N241
    N227 --> N242
    N227 --> N243
    N0 --> N244
    N244 --> N245
    N244 --> N246
    N244 --> N247
    N244 --> N248
    N244 --> N249
    N0 --> N250
    N0 --> N251
    N0 --> N252
    N0 --> N253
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
    P->>U: L29 get_hdfs_base
    P->>U: L30 create_spark_session
    P->>U: L38 get_etl_date
    P->>U: L39 timedelta
    P->>U: L41 today.strftime
    P->>U: L42 etl_plus_1_date.strftime
    P->>U: L44 today.strftime
    P->>U: L46 get_batch_id
    P->>U: L51 get_journal_id
    P->>U: L53 print
    P->>U: L54 spark.stop
    P->>U: L55 sys.exit
    P->>U: L59 datetime.strptime
    P->>U: L60 date_obj.strftime
    P->>U: L61 date_obj.strftime
    P->>U: L62 date_obj.strftime
    P->>U: L63 read_oracle
    P->>U: L64 interest_date.show
    P->>U: L65 interest_date.select
    P->>U: L65 interest_date.select().first
    P->>U: L66 interest_date.select
    P->>U: L66 interest_date.select().first
    P->>U: L67 print
    P->>U: L68 print
    P->>U: L69 print
    P->>U: L70 print
    P->>U: L73 str
    P->>U: L74 print
    P->>U: L75 get_financial_month
    P->>U: L76 print
    P->>U: L77 print
    P->>U: L81 get_run_id
    P->>U: L82 setup_logger
    P->>U: L85 len
    P->>U: L86 get_process_run_id
    P->>U: L89 logger.info
    P->>U: L90 log_etl
    P->>U: L92 paths_for_read
    P->>U: L94 tables_to_read
    P->>U: L99 log_etl
    P->>U: L101 get_oracle_properties
    P->>U: L106 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L111 conn.setAutoCommit
    P->>U: L112 conn.createStatement
    P->>U: L113 print
    P->>U: L114 logger.info
    P->>U: L115 statement.execute
    P->>U: L116 conn.commit
    P->>U: L117 logger.info
    P->>U: L118 log_etl
    P->>U: L120 logger.error
    P->>U: L121 log_etl
    P->>U: L122 spark.stop
    P->>U: L123 sys.exit
    P->>U: L131 conn.setAutoCommit
    P->>U: L132 conn.createStatement
    P->>U: L133 print
    P->>U: L134 statement.execute
    P->>U: L135 conn.commit
    P->>U: L138 logger.error
    P->>U: L139 spark.stop
    P->>U: L140 sys.exit
    P->>U: L143 logger.error
    P->>U: L144 log_etl
    P->>U: L145 spark.stop
    P->>U: L146 sys.exit
    P->>U: L164 log_etl
    P->>U: L181 logger.info
    P->>U: L182 log_etl
    P->>U: L183 paths_for_read
    P->>U: L185 spark.read.format
    P->>U: L185 spark.read.format().load
    P->>U: L185 spark.read.format().load().filter
    P->>U: L185 spark.read.format().load().filter().withColumns
    P->>U: L185 spark.read.format().load().filter().withColumns().select
    P->>U: L186 col
    P->>U: L186 lit
    P->>U: L187 col
    P->>U: L187 substring
    P->>U: L188 col
    P->>U: L188 substring
    P->>U: L189 col
    P->>U: L189 substring
    P->>U: L190 col
    P->>U: L190 col().alias
    P->>U: L191 logger.info
    P->>U: L192 log_etl
    P->>U: L195 print
    P->>U: L200 read_oracle
    P->>U: L202 log_etl
    P->>U: L205 logger.error
    P->>U: L206 log_etl
    P->>U: L207 spark.stop
    P->>U: L208 exit
    P->>U: L210 closing_balance_df.cache
    P->>U: L221 logger.info
    P->>U: L222 log_etl
    P->>U: L225 interest_cap_func
    P->>U: L226 opening_balance_df.withColumn
    P->>U: L228 DateType
    P->>U: L228 lit
    P->>U: L228 lit().cast
    P->>U: L233 closing_balance_df.withColumn
    P->>U: L235 DateType
    P->>U: L235 lit
    P->>U: L235 lit().cast
    P->>U: L238 log_etl
    P->>U: L241 check_MonthEnd_minus1
    P->>U: L244 print
    P->>U: L250 conn.setAutoCommit
    P->>U: L251 conn.createStatement
    P->>U: L252 print
    P->>U: L253 statement.execute
    P->>U: L254 conn.commit
    P->>U: L255 log_etl
    P->>U: L256 logger.info
    P->>U: L257 F.lit
    P->>U: L257 F.to_date
    P->>U: L257 reverse_provision
    P->>U: L257 reverse_provision().withColumn
    P->>U: L261 print
    P->>U: L262 write_oracle
    P->>U: L264 log_etl
    P->>U: L265 logger.info
    P->>U: L267 F.lit
    P->>U: L267 F.to_date
    P->>U: L267 col
    P->>U: L267 col
    P->>U: L267 final_df.withColumn
    P->>U: L267 final_df.withColumn().withColumn
    P->>U: L274 read_oracle
    P->>U: L276 final_df.join
    P->>U: L276 final_df.join().select
    P->>U: L276 final_df.join().select().withColumn
    P->>U: L276 final_df.join().select().withColumn().withColumn
    P->>U: L277 broadcast
    P->>U: L281 col
    P->>U: L282 col
    P->>U: L283 col
    P->>U: L284 col
    P->>U: L285 col
    P->>U: L286 col
    P->>U: L289 col
    P->>U: L289 lit
    P->>U: L289 when
    P->>U: L289 when().otherwise
    P->>U: L290 coalesce
    P->>U: L290 col
    P->>U: L290 lit
    P->>U: L293 DecimalType
    P->>U: L293 col
    P->>U: L293 col
    P->>U: L293 round
    P->>U: L293 round().cast
    P->>U: L297 df_converted.select
    P->>U: L305 opening_balance_df.unionByName
    P->>U: L306 opening_balance_df.groupBy
    P->>U: L306 opening_balance_df.groupBy().agg
    P->>U: L307 col
    P->>U: L307 sum
    P->>U: L307 sum().alias
    P->>U: L308 col
    P->>U: L308 sum
    P->>U: L308 sum().alias
    P->>U: L309 F.first
    P->>U: L309 F.first().alias
    P->>U: L309 col
    P->>U: L319 log_etl
    P->>U: L322 logger.info
    P->>U: L323 log_etl
    P->>U: L326 log_etl
    P->>U: L327 logger.error
    P->>U: L335 logger.info
    P->>U: L337 read_oracle
    P->>U: L338 cal_active_df.isEmpty
    P->>U: L339 print
    P->>U: L340 spark.stop
    P->>U: L341 sys.exit
    P->>U: L343 print
    P->>U: L345 cal_active_df.isEmpty
    P->>U: L349 logger.info
    P->>U: L350 log_etl
    P->>U: L351 log_etl
    P->>U: L354 closing_balance_df.withColumn
    P->>U: L354 lit
    P->>U: L354 lit().cast
    P->>U: L356 base_df.cache
    P->>U: L358 read_oracle
    P->>U: L359 read_oracle
    P->>U: L363 F.broadcast
    P->>U: L363 base_df.join
    P->>U: L363 base_df.join().select
    P->>U: L364 F.col
    P->>U: L364 F.col
    P->>U: L364 F.trim
    P->>U: L364 F.trim
    P->>U: L369 F.col
    P->>U: L369 F.col().rlike
    P->>U: L369 base_df.filter
    P->>U: L370 F.col
    P->>U: L370 F.trim
    P->>U: L370 rule_78_base.filter
    P->>U: L370 rule_78_base.filter().distinct
    P->>U: L373 F.lit
    P->>U: L373 original_78.withColumn
    P->>U: L373 original_78.withColumn().withColumn
    P->>U: L373 original_78.withColumn().withColumn().withColumn
    P->>U: L374 F.col
    P->>U: L374 F.negate
    P->>U: L375 F.col
    P->>U: L375 F.negate
    P->>U: L378 original_78.unionByName
    P->>U: L382 F.col
    P->>U: L382 fwd_base_df.filter
    P->>U: L382 fwd_base_df.filter().join
    P->>U: L383 F.broadcast
    P->>U: L387 fwd_base_df.filter
    P->>U: L388 F.col
    P->>U: L388 F.col().cast
    P->>U: L388 F.col().cast().rlike
    P->>U: L389 F.col
    P->>U: L389 F.col().cast
    P->>U: L395 read_oracle
    P->>U: L397 print
    P->>U: L400 df_5_base.groupBy
    P->>U: L400 df_5_base.groupBy().agg
    P->>U: L400 df_5_base.groupBy().agg().withColumn
    P->>U: L400 df_5_base.groupBy().agg().withColumn().withColumn
    P->>U: L400 df_5_base.groupBy().agg().withColumn().withColumn().withColumn
    P->>U: L400 df_5_base.groupBy().agg().withColumn().withColumn().withColumn().withColumn
    P->>U: L402 F.sum
    P->>U: L402 F.sum().alias
    P->>U: L403 F.sum
    P->>U: L403 F.sum().alias
    P->>U: L405 F.lit
    P->>U: L406 F.col
    P->>U: L406 F.negate
    P->>U: L407 F.col
    P->>U: L407 F.negate
    P->>U: L408 lit
    P->>U: L408 lit().cast
    P->>U: L410 df_5_final.count
    P->>U: L410 print
    P->>U: L415 read_oracle
    P->>U: L416 circle_profit.withColumn
    P->>U: L416 circle_profit.withColumn().withColumn
    P->>U: L416 circle_profit.withColumn().withColumn().withColumn
    P->>U: L416 circle_profit.withColumn().withColumn().withColumn().withColumn
    P->>U: L416 circle_profit.withColumn().withColumn().withColumn().withColumn().withColumn
    P->>U: L416 lit
    P->>U: L417 lit
    P->>U: L418 col
    P->>U: L419 col
    P->>U: L420 lit
    P->>U: L420 lit().cast
    P->>U: L424 print
    P->>U: L426 print
    P->>U: L428 print
    P->>U: L430 print
    P->>U: L433 df_78_final.select
    P->>U: L433 df_78_final.select().unionByName
    P->>U: L433 df_78_final.select().unionByName().unionByName
    P->>U: L433 df_78_final.select().unionByName().unionByName().unionByName
    P->>U: L433 df_78_final.select().unionByName().unionByName().unionByName().unionByName
    P->>U: L434 df_circle_final.select
    P->>U: L435 df_general_final.select
    P->>U: L436 df_5_final.select
    P->>U: L437 circle_profit.select
    P->>U: L440 opening_balance_df.groupBy
    P->>U: L440 opening_balance_df.groupBy().agg
    P->>U: L440 opening_balance_df.groupBy().agg().withColumn
    P->>U: L440 opening_balance_df.groupBy().agg().withColumn().select
    P->>U: L441 F.sum
    P->>U: L441 F.sum().alias
    P->>U: L442 F.sum
    P->>U: L442 F.sum().alias
    P->>U: L443 lit
    P->>U: L443 lit().cast
    P->>U: L444 opening_balance_df.cache
    P->>U: L447 log_etl
    P->>U: L449 logger.info
    P->>U: L450 log_etl
    P->>U: L456 logger.info
    P->>U: L457 log_etl
    P->>U: L459 opening_balance_df.select
    P->>U: L460 col
    P->>U: L460 col
    P->>U: L460 col
    P->>U: L460 concat
    P->>U: L460 concat().alias
    P->>U: L461 DecimalType
    P->>U: L461 col
    P->>U: L461 col().cast
    P->>U: L461 col().cast().alias
    P->>U: L462 col
    P->>U: L465 delta_final_df.write.format
    P->>U: L465 delta_final_df.write.format().mode
    P->>U: L465 delta_final_df.write.format().mode().option
    P->>U: L465 delta_final_df.write.format().mode().option().save
    P->>U: L469 logger.info
    P->>U: L470 log_etl
    P->>U: L476 logger.info
    P->>U: L477 log_etl
    P->>U: L479 write_oracle
    P->>U: L480 opening_balance_df.select
    P->>U: L481 col
    P->>U: L482 col
    P->>U: L483 col
    P->>U: L484 col
    P->>U: L485 DecimalType
    P->>U: L485 col
    P->>U: L485 col().cast
    P->>U: L486 DecimalType
    P->>U: L486 col
    P->>U: L486 col().cast
    P->>U: L492 overwrite_oracle
    P->>U: L493 opening_balance_df.select
    P->>U: L494 col
    P->>U: L495 col
    P->>U: L496 col
    P->>U: L497 col
    P->>U: L498 DecimalType
    P->>U: L498 col
    P->>U: L498 col().cast
    P->>U: L499 DecimalType
    P->>U: L499 col
    P->>U: L499 col().cast
    P->>U: L503 logger.info
    P->>U: L504 log_etl
    P->>U: L511 logger.info
    P->>U: L512 log_etl
    P->>U: L514 get_oracle_properties
    P->>U: L519 spark._jvm.java.sql.DriverManager.getConnection
    P->>U: L520 conn.setAutoCommit
    P->>U: L522 conn.createStatement
    P->>U: L531 stmt.executeUpdate
    P->>U: L532 conn.commit
    P->>U: L534 stmt.close
    P->>U: L535 conn.close
    P->>U: L537 logger.info
    P->>U: L538 log_etl
    P->>U: L541 logger.error
    P->>U: L542 log_etl
    P->>U: L542 str
    P->>U: L543 spark.stop
    P->>U: L544 sys.exit
    P->>U: L547 logger.info
    P->>U: L548 log_etl
    P->>U: L549 spark.stop
    P->>U: L550 sys.exit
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
    N0["GLIF_data_transfer"]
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
    M0[src/Scripts/GLIF_data_transfer.py]
    M1[common/batch_journal_id.py]
    M2[common/check_monthend.py]
    M3[common/constants.py]
    M4[common/create_path_if_not_exists.py]
    M5[common/createSpark.py]
    M6[common/date_converter.py]
    M7[common/dateUtil.py]
    M8[common/fileUtil.py]
    M9[common/log_etl_modified.py]
    M10[common/logger.py]
    M11[common/pattern.py]
    M12[common/PPF_FCNB.py]
    M13[common/processRun.py]
    M14[common/properties.py]
    M15[common/provision.py]
    M16[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
