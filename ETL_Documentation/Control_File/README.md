# Control_File

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Control_File.py"]
    N1["common/constants.py"]
    N2["common/createSpark.py"]
    N3["common/dateUtil.py"]
    N4["common/fileUtil.py"]
    N5["common/log_etl_modified.py"]
    N6["common/logger.py"]
    N7["common/processRun.py"]
    N8["common/properties.py"]
    N9["common/read_write_oracle.py"]
    N10["common/utilites.py"]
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
    N3 --> N8
    N4 --> N3
    N4 --> N8
    N5 --> N8
    N5 --> N9
    N7 --> N8
    N9 --> N8
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 ImportFrom"]
    N2["L2 ImportFrom"]
    N3["L3 ImportFrom"]
    N4["L4 ImportFrom"]
    N5["L5 Import"]
    N6["L6 ImportFrom"]
    N7["L7 ImportFrom"]
    N8["L8 Import"]
    N9["L9 Import"]
    N10["L10 ImportFrom"]
    N11["L11 ImportFrom"]
    N12["L12 Import"]
    N13["L13 ImportFrom"]
    N14["L14 Import"]
    N15["L15 ImportFrom"]
    N16["L16 Import"]
    N17["L18 ImportFrom"]
    N18["L19 ImportFrom"]
    N19["L20 ImportFrom"]
    N20["L21 ImportFrom"]
    N21["L22 ImportFrom"]
    N22["L23 ImportFrom"]
    N23["L24 ImportFrom"]
    N24["L25 ImportFrom"]
    N25["L26 ImportFrom"]
    N26["L27 ImportFrom"]
    N27["L28 ImportFrom"]
    N28["L29 ImportFrom"]
    N29["L30 ImportFrom"]
    N30["L31 ImportFrom"]
    N31["L32 ImportFrom"]
    N32["L33 FunctionDef controllFile"]
    N33["L34 Try"]
    N34["L37 Assign spark.read.text().withColumn_ input_file_name_ spark.read.text"]
    N35["L43 Assign df_raw.filter_ col().rlike_ col"]
    N36["L44 Try"]
    N37["L45 Assign "]
    N38["L46 Assign read_oracle"]
    N39["L47 Assign df.cache"]
    N40["L49 Expr print_ df.count"]
    N41["L50 Expr log_etl"]
    N42["L51 Assign "]
    N43["L52 Exception handler"]
    N44["L53 Expr log_etl"]
    N45["L54 Expr logger.info"]
    N46["L55 Expr spark.stop"]
    N47["L56 Expr os._exit"]
    N48["L58 Assign df_raw.withColumn_ element_at_ split_ col"]
    N49["L62 Assign df_raw.withColumn().withColumn_ regexp_extract_ df_raw.withColumn_ col_ regexp_extract_ col"]
    N50["L72 Assign df_raw.withColumn().withColumn().drop_ df_raw.withColumn().withColumn_ split().getItem_ df_raw.withColumn_ split().getItem().cast_ split_ c"]
    N51["L83 Assign df.withColumn_ element_at_ split_ col"]
    N52["L90 Assign df.withColumn_ regexp_extract_ col"]
    N53["L94 Assign df.withColumn_ when().otherwise_ col_ when_ regexp_replace_ col_ col"]
    N54["L103 Assign df.withColumn().withColumn().withColumn_ col_ df.withColumn().withColumn_ when().otherwise_ df.withColumn_ when().otherwise_ when_ concat_"]
    N55["L119 Assign df_final.join_ file_master_df.select"]
    N56["L124 Expr print_ file_master_df.count"]
    N57["L125 Expr file_master_df.show"]
    N58["L128 Assign result.withColumn().withColumn().withColumn_ col().endswith_ result.withColumn().withColumn_ col_ result.withColumn_ col_ last_day_ to_dat"]
    N59["L132 Expr print_ result.count"]
    N60["L133 Expr result.show"]
    N61["L135 Assign result.withColumn_ when().when().when().otherwise_ when().when().when_ when().when_ col_ col_ when_ col_ col_ col_ col"]
    N62["L142 Expr print_ result_df.count"]
    N63["L143 Expr result_df.show"]
    N64["L144 Assign result_df.filter().select().withColumnRenamed().withColumnRenamed().withColumn().withColumn_ lit_ result_df.filter().select().withColumnRe"]
    N65["L150 Return "]
    N66["L151 Exception handler"]
    N67["L152 Expr logger.info"]
    N68["L153 Raise"]
    N69["L158 FunctionDef process_file_path"]
    N70["L160 Try"]
    N71["L161 Global"]
    N72["L162 If condition (see source)"]
    N73["L163 Assign "]
    N74["L164 For"]
    N75["L165 Assign "]
    N76["L166 Expr controllfilebase"]
    N77["L167 Exception handler"]
    N78["L168 Expr print"]
    N79["L170 FunctionDef controllfilebase"]
    N80["L171 Assign get_etl_date"]
    N81["L172 Expr print"]
    N82["L173 Assign "]
    N83["L174 Assign get_process_run_id_ len_ today.strftime"]
    N84["L175 Assign get_run_id_ today.strftime"]
    N85["L177 Assign setup_logger"]
    N86["L178 Try"]
    N87["L179 Assign datetime.now"]
    N88["L181 Assign get_oracle_properties"]
    N89["L184 Assign timedelta"]
    N90["L185 Assign today.strftime"]
    N91["L188 Expr logger.info"]
    N92["L189 Expr logger.info"]
    N93["L190 Assign basename"]
    N94["L198 Assign re.search"]
    N95["L200 If condition (see source)"]
    N96["L201 Assign match.group_ match.group"]
    N97["L200 orelse"]
    N98["L203 Assign "]
    N99["L205 Assign today.strftime"]
    N100["L206 Assign today.strftime"]
    N101["L208 Assign yesterday.strftime"]
    N102["L210 Expr print"]
    N103["L212 Assign "]
    N104["L213 Assign "]
    N105["L214 Assign "]
    N106["L215 Assign "]
    N107["L217 Assign today.strftime"]
    N108["L220 Assign paths_for_read"]
    N109["L221 Assign "]
    N110["L223 Assign tables_to_read"]
    N111["L224 Assign "]
    N112["L225 Try"]
    N113["L226 Expr print"]
    N114["L227 Assign controllFile"]
    N115["L228 Expr final_df.dropDuplicates"]
    N116["L229 Expr print_ final_df.count"]
    N117["L230 Expr logger.info"]
    N118["L231 Exception handler"]
    N119["L232 Expr logger.info"]
    N120["L233 Expr failedFiles.append"]
    N121["L234 Expr log_etl"]
    N122["L235 Return"]
    N123["L237 Try"]
    N124["L238 Expr print"]
    N125["L239 Expr write_oracle"]
    N126["L241 Expr successFiles.append"]
    N127["L243 Expr log_etl"]
    N128["L244 With"]
    N129["L245 AugAssign"]
    N130["L246 Expr print"]
    N131["L264 Exception handler"]
    N132["L265 Expr print"]
    N133["L266 Expr logger.info"]
    N134["L267 Expr failedFiles.append"]
    N135["L268 Expr log_etl"]
    N136["L271 Exception handler"]
    N137["L272 Expr print"]
    N138["L273 Expr logger.info"]
    N139["L277 FunctionDef main"]
    N140["L278 Assign get_hdfs_base"]
    N141["L279 Assign create_spark_session"]
    N142["L280 Assign get_etl_date"]
    N143["L281 Assign today.strftime"]
    N144["L282 Assign "]
    N145["L283 Assign paths_for_read"]
    N146["L284 Assign get_process_run_id_ len_ today.strftime"]
    N147["L285 Assign get_run_id_ today.strftime"]
    N148["L287 Try"]
    N149["L288 Assign get_hdfs_base"]
    N150["L289 Assign get_etl_date"]
    N151["L290 Assign today.strftime"]
    N152["L291 Assign paths_for_read"]
    N153["L292 Assign get_process_run_id_ len_ today.strftime"]
    N154["L293 Assign get_run_id_ today.strftime"]
    N155["L294 Assign today.strftime"]
    N156["L295 Assign "]
    N157["L296 If condition (see source)"]
    N158["L297 Try"]
    N159["L298 Expr log_etl"]
    N160["L299 Assign get_oracle_properties"]
    N161["L301 Assign "]
    N162["L302 Assign "]
    N163["L303 Assign "]
    N164["L304 Assign "]
    N165["L305 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N166["L307 Assign "]
    N167["L310 Expr conn.setAutoCommit"]
    N168["L311 Assign conn.createStatement"]
    N169["L312 Expr print"]
    N170["L313 Expr statement.execute"]
    N171["L314 Expr conn.commit"]
    N172["L316 Expr log_etl"]
    N173["L317 Exception handler"]
    N174["L319 Expr log_etl"]
    N175["L320 Expr spark.stop"]
    N176["L321 Expr sys.exit"]
    N177["L349 Expr log_etl"]
    N178["L350 Assign "]
    N179["L351 Assign setup_logger"]
    N180["L352 Expr log_etl"]
    N181["L353 If condition (see source)"]
    N182["L354 Expr log_etl"]
    N183["L355 Expr spark.stop"]
    N184["L356 Expr os._exit"]
    N185["L357 Expr log_etl"]
    N186["L358 Expr log_etl"]
    N187["L360 Expr log_etl"]
    N188["L361 Expr log_etl"]
    N189["L362 Assign StructType_ StructField_ StructField_ StructField_ StructField_ StringType_ TimestampType_ LongType_ BinaryType"]
    N190["L368 Assign "]
    N191["L369 Assign spark.readStream.format().schema().option().load_ spark.readStream.format().schema().option_ spark.readStream.format().schema_ spark.readS"]
    N192["L374 Assign file_stream.select"]
    N193["L375 Assign file_stream.writeStream.foreachBatch().option().start_ file_stream.writeStream.foreachBatch().option_ file_stream.writeStream.foreachBatch"]
    N194["L381 While condition (see source)"]
    N195["L382 Expr time.sleep"]
    N196["L383 With"]
    N197["L384 If condition (see source)"]
    N198["L385 Expr print"]
    N199["L386 Expr print"]
    N200["L387 Expr log_etl"]
    N201["L388 Expr log_etl"]
    N202["L389 Expr query.stop"]
    N203["L390 Expr query.awaitTermination"]
    N204["L391 Expr spark.stop"]
    N205["L392 Break"]
    N206["L395 Exception handler"]
    N207["L396 Expr logger.info"]
    N208["L397 Expr log_etl"]
    N209["L398 For"]
    N210["L399 Expr q.stop"]
    N211["L400 Expr spark.stop"]
    N212["L401 Expr os._exit"]
    N213["L405 If condition (see source)"]
    N214["L406 Assign "]
    N215["L407 Assign "]
    N216["L408 Assign "]
    N217["L409 Assign Lock"]
    N218["L410 Expr main"]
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
    N32 --> N33
    N33 --> N34
    N33 --> N35
    N33 --> N36
    N36 --> N37
    N36 --> N38
    N36 --> N39
    N36 --> N40
    N36 --> N41
    N36 --> N42
    N33 --> N43
    N43 --> N44
    N43 --> N45
    N43 --> N46
    N43 --> N47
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
    N32 --> N66
    N66 --> N67
    N66 --> N68
    N0 --> N69
    N69 --> N70
    N70 --> N71
    N70 --> N72
    N72 --> N73
    N72 --> N74
    N74 --> N75
    N74 --> N76
    N69 --> N77
    N77 --> N78
    N0 --> N79
    N79 --> N80
    N79 --> N81
    N79 --> N82
    N79 --> N83
    N79 --> N84
    N79 --> N85
    N79 --> N86
    N86 --> N87
    N86 --> N88
    N86 --> N89
    N86 --> N90
    N86 --> N91
    N86 --> N92
    N86 --> N93
    N86 --> N94
    N86 --> N95
    N95 --> N96
    N86 --> N97
    N97 --> N98
    N86 --> N99
    N86 --> N100
    N86 --> N101
    N86 --> N102
    N86 --> N103
    N86 --> N104
    N86 --> N105
    N86 --> N106
    N86 --> N107
    N86 --> N108
    N86 --> N109
    N86 --> N110
    N86 --> N111
    N86 --> N112
    N112 --> N113
    N112 --> N114
    N112 --> N115
    N112 --> N116
    N112 --> N117
    N86 --> N118
    N118 --> N119
    N118 --> N120
    N118 --> N121
    N118 --> N122
    N86 --> N123
    N123 --> N124
    N123 --> N125
    N123 --> N126
    N123 --> N127
    N123 --> N128
    N128 --> N129
    N123 --> N130
    N86 --> N131
    N131 --> N132
    N131 --> N133
    N131 --> N134
    N131 --> N135
    N79 --> N136
    N136 --> N137
    N136 --> N138
    N0 --> N139
    N139 --> N140
    N139 --> N141
    N139 --> N142
    N139 --> N143
    N139 --> N144
    N139 --> N145
    N139 --> N146
    N139 --> N147
    N139 --> N148
    N148 --> N149
    N148 --> N150
    N148 --> N151
    N148 --> N152
    N148 --> N153
    N148 --> N154
    N148 --> N155
    N148 --> N156
    N148 --> N157
    N157 --> N158
    N158 --> N159
    N158 --> N160
    N158 --> N161
    N158 --> N162
    N158 --> N163
    N158 --> N164
    N158 --> N165
    N158 --> N166
    N158 --> N167
    N158 --> N168
    N158 --> N169
    N158 --> N170
    N158 --> N171
    N158 --> N172
    N157 --> N173
    N173 --> N174
    N173 --> N175
    N173 --> N176
    N148 --> N177
    N148 --> N178
    N148 --> N179
    N148 --> N180
    N148 --> N181
    N181 --> N182
    N181 --> N183
    N181 --> N184
    N148 --> N185
    N148 --> N186
    N148 --> N187
    N148 --> N188
    N148 --> N189
    N148 --> N190
    N148 --> N191
    N148 --> N192
    N148 --> N193
    N148 --> N194
    N194 --> N195
    N194 --> N196
    N196 --> N197
    N197 --> N198
    N197 --> N199
    N197 --> N200
    N197 --> N201
    N197 --> N202
    N197 --> N203
    N197 --> N204
    N197 --> N205
    N139 --> N206
    N206 --> N207
    N206 --> N208
    N206 --> N209
    N209 --> N210
    N206 --> N211
    N206 --> N212
    N0 --> N213
    N213 --> N214
    N213 --> N215
    N213 --> N216
    N213 --> N217
    N213 --> N218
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
    P->>U: L37 input_file_name
    P->>U: L37 spark.read.text
    P->>U: L37 spark.read.text().withColumn
    P->>U: L43 col
    P->>U: L43 col().rlike
    P->>U: L43 df_raw.filter
    P->>U: L46 read_oracle
    P->>U: L47 df.cache
    P->>U: L49 df.count
    P->>U: L49 print
    P->>U: L50 log_etl
    P->>U: L53 log_etl
    P->>U: L54 logger.info
    P->>U: L55 spark.stop
    P->>U: L56 os._exit
    P->>U: L58 df_raw.withColumn
    P->>U: L60 col
    P->>U: L60 element_at
    P->>U: L60 split
    P->>U: L62 df_raw.withColumn
    P->>U: L62 df_raw.withColumn().withColumn
    P->>U: L64 col
    P->>U: L64 regexp_extract
    P->>U: L67 col
    P->>U: L67 regexp_extract
    P->>U: L72 df_raw.withColumn
    P->>U: L72 df_raw.withColumn().withColumn
    P->>U: L72 df_raw.withColumn().withColumn().drop
    P->>U: L74 col
    P->>U: L74 split
    P->>U: L74 split().getItem
    P->>U: L74 split().getItem().cast
    P->>U: L77 col
    P->>U: L77 split
    P->>U: L77 split().getItem
    P->>U: L83 df.withColumn
    P->>U: L85 col
    P->>U: L85 element_at
    P->>U: L85 split
    P->>U: L90 df.withColumn
    P->>U: L92 col
    P->>U: L92 regexp_extract
    P->>U: L94 df.withColumn
    P->>U: L96 col
    P->>U: L96 when
    P->>U: L96 when().otherwise
    P->>U: L97 col
    P->>U: L97 regexp_replace
    P->>U: L98 col
    P->>U: L103 df.withColumn
    P->>U: L103 df.withColumn().withColumn
    P->>U: L103 df.withColumn().withColumn().withColumn
    P->>U: L105 when
    P->>U: L105 when().otherwise
    P->>U: L106 col
    P->>U: L107 col
    P->>U: L107 col
    P->>U: L107 col
    P->>U: L107 col
    P->>U: L107 concat_ws
    P->>U: L109 col
    P->>U: L109 col
    P->>U: L109 col
    P->>U: L109 concat_ws
    P->>U: L113 col
    P->>U: L113 when
    P->>U: L113 when().otherwise
    P->>U: L116 col
    P->>U: L119 df_final.join
    P->>U: L120 file_master_df.select
    P->>U: L124 file_master_df.count
    P->>U: L124 print
    P->>U: L125 file_master_df.show
    P->>U: L128 col
    P->>U: L128 result.withColumn
    P->>U: L128 result.withColumn().withColumn
    P->>U: L128 result.withColumn().withColumn().withColumn
    P->>U: L128 to_date
    P->>U: L129 col
    P->>U: L129 col
    P->>U: L129 last_day
    P->>U: L130 col
    P->>U: L130 col().endswith
    P->>U: L132 print
    P->>U: L132 result.count
    P->>U: L133 result.show
    P->>U: L135 result.withColumn
    P->>U: L137 col
    P->>U: L137 when
    P->>U: L137 when().when
    P->>U: L137 when().when().when
    P->>U: L137 when().when().when().otherwise
    P->>U: L138 col
    P->>U: L138 col
    P->>U: L138 col
    P->>U: L139 col
    P->>U: L139 col
    P->>U: L142 print
    P->>U: L142 result_df.count
    P->>U: L143 result_df.show
    P->>U: L144 col
    P->>U: L144 result_df.filter
    P->>U: L144 result_df.filter().select
    P->>U: L144 result_df.filter().select().withColumnRenamed
    P->>U: L144 result_df.filter().select().withColumnRenamed().withColumnRenamed
    P->>U: L144 result_df.filter().select().withColumnRenamed().withColumnRenamed().withColumn
    P->>U: L144 result_df.filter().select().withColumnRenamed().withColumnRenamed().withColumn().withColumn
    P->>U: L148 col
    P->>U: L148 lower
    P->>U: L148 lower().startswith
    P->>U: L148 when
    P->>U: L148 when().otherwise
    P->>U: L149 lit
    P->>U: L152 logger.info
    P->>U: L162 batch_df.isEmpty
    P->>U: L164 batch_df.select
    P->>U: L164 batch_df.select().distinct
    P->>U: L164 batch_df.select().distinct().collect
    P->>U: L166 controllfilebase
    P->>U: L168 print
    P->>U: L171 get_etl_date
    P->>U: L172 print
    P->>U: L174 get_process_run_id
    P->>U: L174 len
    P->>U: L174 today.strftime
    P->>U: L175 get_run_id
    P->>U: L175 today.strftime
    P->>U: L177 setup_logger
    P->>U: L179 datetime.now
    P->>U: L181 get_oracle_properties
    P->>U: L184 timedelta
    P->>U: L185 today.strftime
    P->>U: L188 logger.info
    P->>U: L189 logger.info
    P->>U: L190 basename
    P->>U: L198 re.search
    P->>U: L201 match.group
    P->>U: L201 match.group
    P->>U: L205 today.strftime
    P->>U: L206 today.strftime
    P->>U: L208 yesterday.strftime
    P->>U: L210 print
    P->>U: L217 today.strftime
    P->>U: L220 paths_for_read
    P->>U: L223 tables_to_read
    P->>U: L226 print
    P->>U: L227 controllFile
    P->>U: L228 final_df.dropDuplicates
    P->>U: L229 final_df.count
    P->>U: L229 print
    P->>U: L230 logger.info
    P->>U: L232 logger.info
    P->>U: L233 failedFiles.append
    P->>U: L234 log_etl
    P->>U: L238 print
    P->>U: L239 write_oracle
    P->>U: L241 successFiles.append
    P->>U: L243 log_etl
    P->>U: L246 print
    P->>U: L265 print
    P->>U: L266 logger.info
    P->>U: L267 failedFiles.append
    P->>U: L268 log_etl
    P->>U: L272 print
    P->>U: L273 logger.info
    P->>U: L278 get_hdfs_base
    P->>U: L279 create_spark_session
    P->>U: L280 get_etl_date
    P->>U: L281 today.strftime
    P->>U: L283 paths_for_read
    P->>U: L284 get_process_run_id
    P->>U: L284 len
    P->>U: L284 today.strftime
    P->>U: L285 get_run_id
    P->>U: L285 today.strftime
    P->>U: L288 get_hdfs_base
    P->>U: L289 get_etl_date
    P->>U: L290 today.strftime
    P->>U: L291 paths_for_read
    P->>U: L292 get_process_run_id
    P->>U: L292 len
    P->>U: L292 today.strftime
    P->>U: L293 get_run_id
    P->>U: L293 today.strftime
    P->>U: L294 today.strftime
    P->>U: L298 log_etl
    P->>U: L299 get_oracle_properties
    P->>U: L305 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L310 conn.setAutoCommit
    P->>U: L311 conn.createStatement
    P->>U: L312 print
    P->>U: L313 statement.execute
    P->>U: L314 conn.commit
    P->>U: L316 log_etl
    P->>U: L319 log_etl
    P->>U: L320 spark.stop
    P->>U: L321 sys.exit
    P->>U: L349 log_etl
    P->>U: L351 setup_logger
    P->>U: L352 log_etl
    P->>U: L353 create_hdfs_dir
    P->>U: L354 log_etl
    P->>U: L355 spark.stop
    P->>U: L356 os._exit
    P->>U: L357 log_etl
    P->>U: L358 log_etl
    P->>U: L360 log_etl
    P->>U: L361 log_etl
    P->>U: L362 StructType
    P->>U: L363 StringType
    P->>U: L363 StructField
    P->>U: L364 StructField
    P->>U: L364 TimestampType
    P->>U: L365 LongType
    P->>U: L365 StructField
    P->>U: L366 BinaryType
    P->>U: L366 StructField
    P->>U: L369 spark.readStream.format
    P->>U: L369 spark.readStream.format().schema
    P->>U: L369 spark.readStream.format().schema().option
    P->>U: L369 spark.readStream.format().schema().option().load
    P->>U: L374 file_stream.select
    P->>U: L375 file_stream.writeStream.foreachBatch
    P->>U: L375 file_stream.writeStream.foreachBatch().option
    P->>U: L375 file_stream.writeStream.foreachBatch().option().start
    P->>U: L382 time.sleep
    P->>U: L385 print
    P->>U: L386 print
    P->>U: L387 log_etl
    P->>U: L388 log_etl
    P->>U: L389 query.stop
    P->>U: L390 query.awaitTermination
    P->>U: L391 spark.stop
    P->>U: L396 logger.info
    P->>U: L397 log_etl
    P->>U: L399 q.stop
    P->>U: L400 spark.stop
    P->>U: L401 os._exit
    P->>U: L409 Lock
    P->>U: L410 main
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
    N0["Control_File"]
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
    M0[src/Scripts/Control_File.py]
    M1[common/constants.py]
    M2[common/createSpark.py]
    M3[common/dateUtil.py]
    M4[common/fileUtil.py]
    M5[common/log_etl_modified.py]
    M6[common/logger.py]
    M7[common/processRun.py]
    M8[common/properties.py]
    M9[common/read_write_oracle.py]
    M10[common/utilites.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
