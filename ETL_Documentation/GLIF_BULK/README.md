# GLIF_BULK

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/GLIF_BULK.py"]
    N1["common/check_monthend.py"]
    N2["common/constants.py"]
    N3["common/create_path_if_not_exists.py"]
    N4["common/createSpark.py"]
    N5["common/dateUtil.py"]
    N6["common/fileUtil.py"]
    N7["common/log_etl_modified.py"]
    N8["common/logger.py"]
    N9["common/pattern.py"]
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
    N0 --> N12
    N1 --> N4
    N1 --> N5
    N1 --> N6
    N1 --> N10
    N5 --> N11
    N6 --> N5
    N6 --> N11
    N7 --> N11
    N7 --> N12
    N10 --> N11
    N12 --> N11
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 Import"]
    N4["L4 Import"]
    N5["L5 ImportFrom"]
    N6["L6 ImportFrom"]
    N7["L7 ImportFrom"]
    N8["L8 ImportFrom"]
    N9["L9 ImportFrom"]
    N10["L10 Import"]
    N11["L11 ImportFrom"]
    N12["L12 ImportFrom"]
    N13["L13 Import"]
    N14["L14 Import"]
    N15["L16 ImportFrom"]
    N16["L17 ImportFrom"]
    N17["L18 ImportFrom"]
    N18["L19 ImportFrom"]
    N19["L20 ImportFrom"]
    N20["L21 Import"]
    N21["L22 ImportFrom"]
    N22["L23 ImportFrom"]
    N23["L25 ImportFrom"]
    N24["L26 ImportFrom"]
    N25["L27 ImportFrom"]
    N26["L28 ImportFrom"]
    N27["L29 ImportFrom"]
    N28["L30 ImportFrom"]
    N29["L31 ImportFrom"]
    N30["L32 ImportFrom"]
    N31["L33 ImportFrom"]
    N32["L34 ImportFrom"]
    N33["L35 ImportFrom"]
    N34["L36 ImportFrom"]
    N35["L37 ImportFrom"]
    N36["L38 ImportFrom"]
    N37["L42 ImportFrom"]
    N38["L43 ImportFrom"]
    N39["L44 FunctionDef main"]
    N40["L45 Expr print"]
    N41["L47 Try"]
    N42["L48 Assign get_hdfs_base"]
    N43["L49 Assign "]
    N44["L51 Assign datetime.strptime"]
    N45["L52 Assign date_obj.strftime"]
    N46["L53 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N47["L54 Assign date_obj.strftime"]
    N48["L55 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N49["L56 Expr print"]
    N50["L58 Assign get_etl_date"]
    N51["L59 Assign today.strftime"]
    N52["L60 Assign "]
    N53["L62 Assign "]
    N54["L63 Assign get_run_id"]
    N55["L64 Assign setup_logger"]
    N56["L65 Assign get_process_run_id_ len"]
    N57["L66 Expr log_etl"]
    N58["L69 Assign create_spark_session"]
    N59["L72 Assign "]
    N60["L73 Assign "]
    N61["L75 Assign "]
    N62["L76 Assign "]
    N63["L78 Exception handler"]
    N64["L79 Expr print"]
    N65["L81 Try"]
    N66["L82 Expr log_etl"]
    N67["L84 Assign "]
    N68["L85 Assign read_oracle"]
    N69["L90 Assign control_file_master_df.select().collect_ control_file_master_df.select"]
    N70["L92 If condition (see source)"]
    N71["L93 Expr log_etl"]
    N72["L94 Expr print"]
    N73["L95 Expr log_etl"]
    N74["L96 Expr spark.stop"]
    N75["L97 Expr sys.exit"]
    N76["L99 Assign "]
    N77["L101 Assign defaultdict"]
    N78["L103 For"]
    N79["L104 Assign re.match"]
    N80["L105 If condition (see source)"]
    N81["L106 Assign match.group"]
    N82["L107 Expr _.append"]
    N83["L109 Assign "]
    N84["L110 For"]
    N85["L111 Assign "]
    N86["L112 Expr all_paths.extend"]
    N87["L114 Assign read_patterns"]
    N88["L115 If condition (see source)"]
    N89["L116 Expr log_etl"]
    N90["L117 Expr print"]
    N91["L118 Expr log_etl"]
    N92["L119 Expr spark.stop"]
    N93["L120 Expr sys.exit"]
    N94["L122 Expr print"]
    N95["L123 Expr log_etl"]
    N96["L124 Exception handler"]
    N97["L125 Expr print"]
    N98["L126 Expr log_etl"]
    N99["L130 Try"]
    N100["L131 Expr log_etl"]
    N101["L132 Assign spark.read.format().load().withColumn_ regexp_replace_ spark.read.format().load_ substring_index_ input_file_name_ spark.read.format"]
    N102["L134 Assign df_raw.groupBy().agg_ count().alias_ df_raw.groupBy_ count"]
    N103["L135 Expr log_etl"]
    N104["L136 Exception handler"]
    N105["L137 Expr print"]
    N106["L138 Expr log_etl"]
    N107["L140 Try"]
    N108["L141 Expr log_etl"]
    N109["L142 Assign control_file_master_df.alias().join().select_ col_ col().cast_ col().alias_ control_file_master_df.alias().join_ file_count_df.alias_ col_"]
    N110["L155 Assign comparison_df.withColumn_ F.when_ col_ col"]
    N111["L158 Assign comparison_df.filter_ col().isNotNull_ col().isNotNull_ col_ col"]
    N112["L160 Assign comparison_df.filter_ col().isNull_ col().isNull_ col().isNull_ col_ col_ col"]
    N113["L161 Assign unmatched_files.count"]
    N114["L163 Assign unmatched_files._jdf.showString"]
    N115["L164 If condition (see source)"]
    N116["L165 Expr log_etl"]
    N117["L166 Expr log_etl"]
    N118["L170 Assign get_oracle_properties"]
    N119["L171 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N120["L176 Expr conn.setAutoCommit"]
    N121["L177 Assign "]
    N122["L184 Assign conn.prepareStatement"]
    N123["L185 For"]
    N124["L186 Expr stmt.setInt_ int"]
    N125["L187 Expr stmt.setString"]
    N126["L188 Expr stmt.setString"]
    N127["L189 Expr stmt.setString"]
    N128["L190 Expr stmt.addBatch"]
    N129["L191 Expr stmt.executeBatch"]
    N130["L192 Expr conn.commit"]
    N131["L193 Expr stmt.close"]
    N132["L194 Expr conn.close"]
    N133["L195 Expr log_etl"]
    N134["L196 Exception handler"]
    N135["L197 Expr print"]
    N136["L198 Expr log_etl"]
    N137["L201 Try"]
    N138["L202 Expr log_etl"]
    N139["L203 Assign "]
    N140["L204 Assign read_oracle"]
    N141["L206 Assign parameters.collect"]
    N142["L208 Assign "]
    N143["L209 Assign "]
    N144["L210 For"]
    N145["L211 If condition (see source)"]
    N146["L212 Assign "]
    N147["L214 Expr columns.append"]
    N148["L215 Assign int"]
    N149["L216 Assign int"]
    N150["L217 Assign "]
    N151["L218 Assign transformed_df.withColumn_ trim_ substring_ col"]
    N152["L228 Expr print"]
    N153["L229 Expr log_etl"]
    N154["L231 Exception handler"]
    N155["L232 Expr print"]
    N156["L233 Expr log_etl"]
    N157["L234 Try"]
    N158["L236 Expr log_etl"]
    N159["L237 Assign transformed_df.drop"]
    N160["L238 Assign transformed_df.withColumn().withColumn().withColumn().withColumn_ regexp_replace_ transformed_df.withColumn().withColumn().withColumn_ col"]
    N161["L260 Assign F.create_map_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit_ F.lit"]
    N162["L269 Assign "]
    N163["L272 FunctionDef decode_signed_amount"]
    N164["L273 Assign F.substring_ F.col"]
    N165["L275 Assign F.concat_ F.expr"]
    N166["L281 Assign F.when().otherwise_ F.when_ sign_char.isin"]
    N167["L283 Return amount_str.cast"]
    N168["L287 Assign "]
    N169["L292 Assign transformed_df.select_ decode_signed_amount().alias_ F.col_ decode_signed_amount"]
    N170["L301 Assign transformed_df.withColumns_ when().otherwise_ col_ when_ col_ col"]
    N171["L308 Assign transformed_df.select"]
    N172["L310 Assign transformed_df.withColumn().withColumn().withColumn_ col().cast_ transformed_df.withColumn().withColumn_ col().cast_ col_ transformed_df.w"]
    N173["L311 Expr log_etl"]
    N174["L313 Exception handler"]
    N175["L314 Expr print"]
    N176["L315 Expr log_etl"]
    N177["L318 Try"]
    N178["L319 Expr log_etl"]
    N179["L321 Assign "]
    N180["L322 Assign create_path_if_not_exists"]
    N181["L323 Expr print"]
    N182["L325 Expr transformed_df.write.format().mode().save_ transformed_df.write.format().mode_ transformed_df.write.format"]
    N183["L328 Assign spark.read.format().load().count_ spark.read.format().load_ spark.read.format"]
    N184["L329 Expr print"]
    N185["L330 Expr log_etl"]
    N186["L332 Exception handler"]
    N187["L333 Expr print"]
    N188["L334 Expr log_etl"]
    N189["L336 Try"]
    N190["L337 Expr log_etl"]
    N191["L338 Expr java_import"]
    N192["L339 Expr java_import"]
    N193["L340 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N194["L341 Assign "]
    N195["L342 Assign len"]
    N196["L343 Assign spark._jvm.Path"]
    N197["L344 Assign spark._jvm.Path"]
    N198["L345 If condition (see source)"]
    N199["L346 Expr fs.mkdirs"]
    N200["L347 Assign fs.create"]
    N201["L348 Assign _.join"]
    N202["L350 Assign "]
    N203["L351 Expr print"]
    N204["L352 Expr out_stream.write_ bytearray"]
    N205["L353 Expr out_stream.close"]
    N206["L355 If condition (see source)"]
    N207["L356 If condition (see source)"]
    N208["L357 Expr print"]
    N209["L358 Expr print"]
    N210["L356 orelse"]
    N211["L360 Expr print"]
    N212["L361 Expr print"]
    N213["L363 Expr spark.stop"]
    N214["L364 Expr sys.exit"]
    N215["L365 Expr log_etl"]
    N216["L366 Expr spark.stop"]
    N217["L367 Expr sys.exit"]
    N218["L369 Exception handler"]
    N219["L370 Expr log_etl"]
    N220["L371 Expr print"]
    N221["L377 If condition (see source)"]
    N222["L378 Try"]
    N223["L380 Assign get_hdfs_base"]
    N224["L381 Assign create_spark_session"]
    N225["L382 Assign "]
    N226["L383 Assign get_etl_date"]
    N227["L384 Assign today.strftime"]
    N228["L385 Assign "]
    N229["L390 Assign datetime.strptime"]
    N230["L391 Assign datetime.strptime"]
    N231["L393 Assign "]
    N232["L395 Assign "]
    N233["L397 While condition (see source)"]
    N234["L398 Expr generated_dates.append_ current_date.strftime"]
    N235["L399 AugAssign"]
    N236["L401 Expr print"]
    N237["L403 For"]
    N238["L404 Expr main"]
    N239["L406 Exception handler"]
    N240["L407 Expr print"]
    N241["L408 Expr spark.stop"]
    N242["L409 Expr sys.exit"]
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
    N0 --> N34
    N0 --> N35
    N0 --> N36
    N0 --> N37
    N0 --> N38
    N0 --> N39
    N39 --> N40
    N39 --> N41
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
    N41 --> N59
    N41 --> N60
    N41 --> N61
    N41 --> N62
    N39 --> N63
    N63 --> N64
    N39 --> N65
    N65 --> N66
    N65 --> N67
    N65 --> N68
    N65 --> N69
    N65 --> N70
    N70 --> N71
    N70 --> N72
    N70 --> N73
    N70 --> N74
    N70 --> N75
    N65 --> N76
    N65 --> N77
    N65 --> N78
    N78 --> N79
    N78 --> N80
    N80 --> N81
    N80 --> N82
    N65 --> N83
    N65 --> N84
    N84 --> N85
    N84 --> N86
    N65 --> N87
    N65 --> N88
    N88 --> N89
    N88 --> N90
    N88 --> N91
    N88 --> N92
    N88 --> N93
    N65 --> N94
    N65 --> N95
    N39 --> N96
    N96 --> N97
    N96 --> N98
    N39 --> N99
    N99 --> N100
    N99 --> N101
    N99 --> N102
    N99 --> N103
    N39 --> N104
    N104 --> N105
    N104 --> N106
    N39 --> N107
    N107 --> N108
    N107 --> N109
    N107 --> N110
    N107 --> N111
    N107 --> N112
    N107 --> N113
    N107 --> N114
    N107 --> N115
    N115 --> N116
    N115 --> N117
    N107 --> N118
    N107 --> N119
    N107 --> N120
    N107 --> N121
    N107 --> N122
    N107 --> N123
    N123 --> N124
    N123 --> N125
    N123 --> N126
    N123 --> N127
    N123 --> N128
    N107 --> N129
    N107 --> N130
    N107 --> N131
    N107 --> N132
    N107 --> N133
    N39 --> N134
    N134 --> N135
    N134 --> N136
    N39 --> N137
    N137 --> N138
    N137 --> N139
    N137 --> N140
    N137 --> N141
    N137 --> N142
    N137 --> N143
    N137 --> N144
    N144 --> N145
    N145 --> N146
    N145 --> N147
    N145 --> N148
    N145 --> N149
    N145 --> N150
    N145 --> N151
    N137 --> N152
    N137 --> N153
    N39 --> N154
    N154 --> N155
    N154 --> N156
    N39 --> N157
    N157 --> N158
    N157 --> N159
    N157 --> N160
    N157 --> N161
    N157 --> N162
    N157 --> N163
    N163 --> N164
    N163 --> N165
    N163 --> N166
    N163 --> N167
    N157 --> N168
    N157 --> N169
    N157 --> N170
    N157 --> N171
    N157 --> N172
    N157 --> N173
    N39 --> N174
    N174 --> N175
    N174 --> N176
    N39 --> N177
    N177 --> N178
    N177 --> N179
    N177 --> N180
    N177 --> N181
    N177 --> N182
    N177 --> N183
    N177 --> N184
    N177 --> N185
    N39 --> N186
    N186 --> N187
    N186 --> N188
    N39 --> N189
    N189 --> N190
    N189 --> N191
    N189 --> N192
    N189 --> N193
    N189 --> N194
    N189 --> N195
    N189 --> N196
    N189 --> N197
    N189 --> N198
    N198 --> N199
    N189 --> N200
    N189 --> N201
    N189 --> N202
    N189 --> N203
    N189 --> N204
    N189 --> N205
    N189 --> N206
    N206 --> N207
    N207 --> N208
    N207 --> N209
    N206 --> N210
    N210 --> N211
    N210 --> N212
    N206 --> N213
    N206 --> N214
    N189 --> N215
    N189 --> N216
    N189 --> N217
    N39 --> N218
    N218 --> N219
    N218 --> N220
    N0 --> N221
    N221 --> N222
    N222 --> N223
    N222 --> N224
    N222 --> N225
    N222 --> N226
    N222 --> N227
    N222 --> N228
    N222 --> N229
    N222 --> N230
    N222 --> N231
    N222 --> N232
    N222 --> N233
    N233 --> N234
    N233 --> N235
    N222 --> N236
    N222 --> N237
    N237 --> N238
    N221 --> N239
    N239 --> N240
    N239 --> N241
    N239 --> N242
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
    P->>U: L45 print
    P->>U: L48 get_hdfs_base
    P->>U: L51 datetime.strptime
    P->>U: L52 date_obj.strftime
    P->>U: L53 date_obj.strftime
    P->>U: L53 date_obj.strftime().upper
    P->>U: L54 date_obj.strftime
    P->>U: L55 date_obj.strftime
    P->>U: L55 date_obj.strftime().upper
    P->>U: L56 print
    P->>U: L58 get_etl_date
    P->>U: L59 today.strftime
    P->>U: L63 get_run_id
    P->>U: L64 setup_logger
    P->>U: L65 get_process_run_id
    P->>U: L65 len
    P->>U: L66 log_etl
    P->>U: L69 create_spark_session
    P->>U: L79 print
    P->>U: L82 log_etl
    P->>U: L85 read_oracle
    P->>U: L90 control_file_master_df.select
    P->>U: L90 control_file_master_df.select().collect
    P->>U: L92 len
    P->>U: L93 log_etl
    P->>U: L94 print
    P->>U: L95 log_etl
    P->>U: L96 spark.stop
    P->>U: L97 sys.exit
    P->>U: L101 defaultdict
    P->>U: L104 re.match
    P->>U: L106 match.group
    P->>U: L107 _.append
    P->>U: L110 grouped.items
    P->>U: L112 all_paths.extend
    P->>U: L114 read_patterns
    P->>U: L115 len
    P->>U: L116 log_etl
    P->>U: L117 print
    P->>U: L118 log_etl
    P->>U: L119 spark.stop
    P->>U: L120 sys.exit
    P->>U: L122 print
    P->>U: L123 log_etl
    P->>U: L125 print
    P->>U: L126 log_etl
    P->>U: L131 log_etl
    P->>U: L132 input_file_name
    P->>U: L132 regexp_replace
    P->>U: L132 spark.read.format
    P->>U: L132 spark.read.format().load
    P->>U: L132 spark.read.format().load().withColumn
    P->>U: L132 substring_index
    P->>U: L134 count
    P->>U: L134 count().alias
    P->>U: L134 df_raw.groupBy
    P->>U: L134 df_raw.groupBy().agg
    P->>U: L135 log_etl
    P->>U: L137 print
    P->>U: L138 log_etl
    P->>U: L141 log_etl
    P->>U: L143 control_file_master_df.alias
    P->>U: L143 control_file_master_df.alias().join
    P->>U: L143 control_file_master_df.alias().join().select
    P->>U: L145 file_count_df.alias
    P->>U: L150 col
    P->>U: L151 col
    P->>U: L151 col().cast
    P->>U: L152 col
    P->>U: L152 col().alias
    P->>U: L155 comparison_df.withColumn
    P->>U: L156 F.when
    P->>U: L156 col
    P->>U: L156 col
    P->>U: L158 col
    P->>U: L158 col
    P->>U: L158 col().isNotNull
    P->>U: L158 col().isNotNull
    P->>U: L158 comparison_df.filter
    P->>U: L160 col
    P->>U: L160 col
    P->>U: L160 col
    P->>U: L160 col().isNull
    P->>U: L160 col().isNull
    P->>U: L160 col().isNull
    P->>U: L160 comparison_df.filter
    P->>U: L161 unmatched_files.count
    P->>U: L163 unmatched_files._jdf.showString
    P->>U: L165 log_etl
    P->>U: L166 log_etl
    P->>U: L170 get_oracle_properties
    P->>U: L171 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L176 conn.setAutoCommit
    P->>U: L184 conn.prepareStatement
    P->>U: L185 existing_files_count.collect
    P->>U: L186 int
    P->>U: L186 stmt.setInt
    P->>U: L187 stmt.setString
    P->>U: L188 stmt.setString
    P->>U: L189 stmt.setString
    P->>U: L190 stmt.addBatch
    P->>U: L191 stmt.executeBatch
    P->>U: L192 conn.commit
    P->>U: L193 stmt.close
    P->>U: L194 conn.close
    P->>U: L195 log_etl
    P->>U: L197 print
    P->>U: L198 log_etl
    P->>U: L202 log_etl
    P->>U: L204 read_oracle
    P->>U: L206 parameters.collect
    P->>U: L214 columns.append
    P->>U: L215 int
    P->>U: L216 int
    P->>U: L218 transformed_df.withColumn
    P->>U: L220 trim
    P->>U: L221 substring
    P->>U: L222 col
    P->>U: L228 print
    P->>U: L229 log_etl
    P->>U: L232 print
    P->>U: L233 log_etl
    P->>U: L236 log_etl
    P->>U: L237 transformed_df.drop
    P->>U: L238 transformed_df.withColumn
    P->>U: L238 transformed_df.withColumn().withColumn
    P->>U: L238 transformed_df.withColumn().withColumn().withColumn
    P->>U: L238 transformed_df.withColumn().withColumn().withColumn().withColumn
    P->>U: L240 expr
    P->>U: L243 expr
    P->>U: L246 col
    P->>U: L246 concat
    P->>U: L246 lit
    P->>U: L247 expr
    P->>U: L257 col
    P->>U: L257 regexp_replace
    P->>U: L260 F.create_map
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L262 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L263 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L264 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L265 F.lit
    P->>U: L273 F.col
    P->>U: L273 F.substring
    P->>U: L275 F.concat
    P->>U: L277 F.expr
    P->>U: L281 F.when
    P->>U: L281 F.when().otherwise
    P->>U: L281 sign_char.isin
    P->>U: L284 amount_str.cast
    P->>U: L292 transformed_df.select
    P->>U: L294 decode_signed_amount
    P->>U: L294 decode_signed_amount().alias
    P->>U: L296 F.col
    P->>U: L301 transformed_df.withColumns
    P->>U: L302 when
    P->>U: L302 when().otherwise
    P->>U: L303 col
    P->>U: L304 col
    P->>U: L305 col
    P->>U: L308 transformed_df.select
    P->>U: L310 col
    P->>U: L310 col
    P->>U: L310 col
    P->>U: L310 col().cast
    P->>U: L310 col().cast
    P->>U: L310 col().cast
    P->>U: L310 transformed_df.withColumn
    P->>U: L310 transformed_df.withColumn().withColumn
    P->>U: L310 transformed_df.withColumn().withColumn().withColumn
    P->>U: L311 log_etl
    P->>U: L314 print
    P->>U: L315 log_etl
    P->>U: L319 log_etl
    P->>U: L322 create_path_if_not_exists
    P->>U: L323 print
    P->>U: L325 transformed_df.write.format
    P->>U: L325 transformed_df.write.format().mode
    P->>U: L325 transformed_df.write.format().mode().save
    P->>U: L328 spark.read.format
    P->>U: L328 spark.read.format().load
    P->>U: L328 spark.read.format().load().count
    P->>U: L329 print
    P->>U: L330 log_etl
    P->>U: L333 print
    P->>U: L334 log_etl
    P->>U: L337 log_etl
    P->>U: L338 java_import
    P->>U: L339 java_import
    P->>U: L340 spark._jsc.hadoopConfiguration
    P->>U: L340 spark._jvm.FileSystem.get
    P->>U: L342 len
    P->>U: L343 spark._jvm.Path
    P->>U: L344 spark._jvm.Path
    P->>U: L345 fs.exists
    P->>U: L346 fs.mkdirs
    P->>U: L347 fs.create
    P->>U: L348 _.join
    P->>U: L351 print
    P->>U: L352 bytearray
    P->>U: L352 out_stream.write
    P->>U: L353 out_stream.close
    P->>U: L355 len
    P->>U: L357 print
    P->>U: L358 print
    P->>U: L360 print
    P->>U: L361 print
    P->>U: L363 spark.stop
    P->>U: L364 sys.exit
    P->>U: L365 log_etl
    P->>U: L366 spark.stop
    P->>U: L367 sys.exit
    P->>U: L370 log_etl
    P->>U: L371 print
    P->>U: L380 get_hdfs_base
    P->>U: L381 create_spark_session
    P->>U: L383 get_etl_date
    P->>U: L384 today.strftime
    P->>U: L390 datetime.strptime
    P->>U: L391 datetime.strptime
    P->>U: L398 current_date.strftime
    P->>U: L398 generated_dates.append
    P->>U: L399 timedelta
    P->>U: L401 print
    P->>U: L404 main
    P->>U: L407 print
    P->>U: L408 spark.stop
    P->>U: L409 sys.exit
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
    N0["GLIF_BULK"]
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
    M0[src/Scripts/GLIF_BULK.py]
    M1[common/check_monthend.py]
    M2[common/constants.py]
    M3[common/create_path_if_not_exists.py]
    M4[common/createSpark.py]
    M5[common/dateUtil.py]
    M6[common/fileUtil.py]
    M7[common/log_etl_modified.py]
    M8[common/logger.py]
    M9[common/pattern.py]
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
