# CBS_Balance

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/CBS_Balance.py"]
    N1["common/constants.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/logger.py"]
    N7["common/processRun.py"]
    N8["common/properties.py"]
    N9["common/utilites.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N6
    N0 --> N7
    N0 --> N8
    N0 --> N9
    N4 --> N8
    N5 --> N4
    N5 --> N8
    N7 --> N8
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L2 ImportFrom"]
    N2["L3 Import"]
    N3["L4 Import"]
    N4["L5 Import"]
    N5["L6 ImportFrom"]
    N6["L7 Import"]
    N7["L8 ImportFrom"]
    N8["L9 ImportFrom"]
    N9["L10 ImportFrom"]
    N10["L11 ImportFrom"]
    N11["L12 ImportFrom"]
    N12["L13 ImportFrom"]
    N13["L15 ImportFrom"]
    N14["L16 ImportFrom"]
    N15["L17 ImportFrom"]
    N16["L18 ImportFrom"]
    N17["L19 ImportFrom"]
    N18["L20 ImportFrom"]
    N19["L21 ImportFrom"]
    N20["L22 ImportFrom"]
    N21["L23 ImportFrom"]
    N22["L25 ImportFrom"]
    N23["L26 ImportFrom"]
    N24["L27 ImportFrom"]
    N25["L29 ImportFrom"]
    N26["L31 Assign get_hdfs_base"]
    N27["L32 Assign create_spark_session"]
    N28["L33 Assign get_etl_date"]
    N29["L35 Expr print"]
    N30["L36 Assign timedelta"]
    N31["L37 Assign today.strftime"]
    N32["L38 Assign "]
    N33["L39 Expr print"]
    N34["L40 Assign get_oracle_properties"]
    N35["L42 Assign today.strftime"]
    N36["L43 Assign timedelta"]
    N37["L44 Assign timedelta"]
    N38["L46 Assign today.strftime"]
    N39["L47 Assign "]
    N40["L48 Assign get_process_run_id_ len"]
    N41["L49 Assign get_run_id"]
    N42["L50 Assign setup_logger"]
    N43["L52 Assign paths_for_read"]
    N44["L54 Assign "]
    N45["L55 Assign "]
    N46["L56 Assign "]
    N47["L57 Assign "]
    N48["L58 Assign "]
    N49["L60 Assign "]
    N50["L61 Assign datetime.strptime"]
    N51["L62 Assign date_obj.strftime"]
    N52["L63 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N53["L64 Assign date_obj.strftime"]
    N54["L66 Assign "]
    N55["L67 Expr create_path_if_not_exists"]
    N56["L68 Assign "]
    N57["L69 Assign "]
    N58["L70 Assign "]
    N59["L71 Assign "]
    N60["L73 Assign tables_to_read"]
    N61["L74 Assign "]
    N62["L76 Expr spark.conf.set"]
    N63["L78 Assign today.strftime"]
    N64["L81 If condition (see source)"]
    N65["L83 Expr spark.stop"]
    N66["L84 Expr os._exit"]
    N67["L87 If condition (see source)"]
    N68["L89 Try"]
    N69["L90 Assign get_oracle_properties"]
    N70["L92 Assign "]
    N71["L93 Assign "]
    N72["L94 Assign "]
    N73["L95 Assign "]
    N74["L96 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N75["L98 Assign "]
    N76["L101 Expr conn.setAutoCommit"]
    N77["L102 Assign conn.createStatement"]
    N78["L103 Expr print"]
    N79["L104 Expr statement.execute"]
    N80["L105 Expr conn.commit"]
    N81["L106 Expr logger.info"]
    N82["L108 Exception handler"]
    N83["L109 Expr logger.error"]
    N84["L112 Expr spark.stop"]
    N85["L113 Expr sys.exit"]
    N86["L115 Try"]
    N87["L117 Assign DeltaTable.forPath"]
    N88["L118 Expr delta_table.delete"]
    N89["L120 Exception handler"]
    N90["L121 Expr logger.info"]
    N91["L124 Expr spark.stop"]
    N92["L125 Expr sys.exit"]
    N93["L127 FunctionDef invtogl"]
    N94["L128 Try"]
    N95["L129 Assign "]
    N96["L130 Expr logger.info"]
    N97["L131 Try"]
    N98["L134 Assign spark.read.format().load().select_ col_ col_ spark.read.format().load_ spark.read.format"]
    N99["L136 Expr logger.info"]
    N100["L137 Expr df_raw.printSchema"]
    N101["L140 Exception handler"]
    N102["L141 Expr print"]
    N103["L143 Expr spark.stop"]
    N104["L144 Expr exit"]
    N105["L147 Return "]
    N106["L150 Exception handler"]
    N107["L151 Expr logger.info"]
    N108["L154 Expr spark.stop"]
    N109["L155 Expr exit"]
    N110["L158 FunctionDef bortogl"]
    N111["L159 Try"]
    N112["L161 Assign "]
    N113["L162 Expr logger.info"]
    N114["L163 Try"]
    N115["L164 Assign spark.read.format().load().select_ col_ col_ spark.read.format().load_ spark.read.format"]
    N116["L166 Expr logger.info"]
    N117["L167 Expr df_raw.printSchema"]
    N118["L170 Exception handler"]
    N119["L171 Expr print"]
    N120["L173 Expr spark.stop"]
    N121["L174 Expr exit"]
    N122["L177 Return "]
    N123["L179 Exception handler"]
    N124["L180 Expr logger.info"]
    N125["L182 Expr spark.stop"]
    N126["L183 Expr exit"]
    N127["L185 FunctionDef glccgen"]
    N128["L186 Try"]
    N129["L188 Assign "]
    N130["L189 Expr logger.info"]
    N131["L190 Try"]
    N132["L191 Assign spark.read.format().load().select_ col_ col_ spark.read.format().load_ spark.read.format"]
    N133["L193 Expr logger.info"]
    N134["L194 Expr df_raw.printSchema"]
    N135["L197 Exception handler"]
    N136["L199 Raise"]
    N137["L201 Return "]
    N138["L203 Exception handler"]
    N139["L204 Expr logger.info"]
    N140["L206 Expr spark.stop"]
    N141["L208 FunctionDef glcccta"]
    N142["L209 Try"]
    N143["L211 Assign "]
    N144["L212 Try"]
    N145["L214 Assign spark.read.format().load().select_ col_ col_ spark.read.format().load_ spark.read.format"]
    N146["L216 Exception handler"]
    N147["L217 Expr print"]
    N148["L219 Expr spark.stop"]
    N149["L220 Expr sys.exit"]
    N150["L223 Return "]
    N151["L226 Exception handler"]
    N152["L227 Expr logger.info"]
    N153["L229 Expr spark.stop"]
    N154["L230 Expr sys.exit"]
    N155["L232 FunctionDef glccinv"]
    N156["L233 Assign StructType_ StructField_ StructField_ StringType_ DecimalType"]
    N157["L237 Try"]
    N158["L239 Assign "]
    N159["L241 Try"]
    N160["L243 Assign spark.read.format().load().select_ col_ col_ spark.read.format().load_ spark.read.format"]
    N161["L245 Exception handler"]
    N162["L247 Return spark.createDataFrame"]
    N163["L248 Expr spark.stop"]
    N164["L249 Expr sys.exit"]
    N165["L251 Return "]
    N166["L254 Exception handler"]
    N167["L255 Expr logger.info"]
    N168["L257 Return spark.createDataFrame"]
    N169["L262 FunctionDef main"]
    N170["L264 Assign get_hdfs_base"]
    N171["L267 Assign create_spark_session"]
    N172["L268 Assign datetime.now"]
    N173["L271 Expr logger.info"]
    N174["L273 Expr logger.info"]
    N175["L274 Expr logger.info"]
    N176["L278 Expr logger.info"]
    N177["L279 Expr logger.info"]
    N178["L281 Try"]
    N179["L282 With"]
    N180["L283 Assign executor.submit"]
    N181["L284 Assign executor.submit"]
    N182["L285 Assign executor.submit"]
    N183["L286 Assign executor.submit"]
    N184["L287 Assign executor.submit"]
    N185["L289 Assign f1.result"]
    N186["L290 Assign f2.result"]
    N187["L291 Assign f4.result"]
    N188["L292 Assign f5.result"]
    N189["L293 Assign f3.result"]
    N190["L298 Assign df_invtogl.unionByName().unionByName().unionByName().unionByName_ df_invtogl.unionByName().unionByName().unionByName_ df_invtogl.unionByNa"]
    N191["L301 Assign final_df.groupBy().agg().select_ final_df.groupBy().agg_ F.sum().alias_ F.count().alias_ final_df.groupBy_ F.sum_ F.count_ F.col"]
    N192["L303 Expr logger.info"]
    N193["L305 Exception handler"]
    N194["L306 Expr logger.info"]
    N195["L308 Raise"]
    N196["L312 Try"]
    N197["L313 Assign final_result_df.select().withColumn_ to_date_ final_result_df.select_ lit_ col().alias_ col().alias_ col().cast().alias_ col_ col_ col().c"]
    N198["L324 Try"]
    N199["L326 Expr create_path_if_not_exists"]
    N200["L327 Expr final_aggregated_df.write.format().mode().option().save_ final_aggregated_df.write.format().mode().option_ final_aggregated_df.write.format("]
    N201["L332 Expr logger.info"]
    N202["L346 Exception handler"]
    N203["L347 Expr logger.error"]
    N204["L350 Expr spark.stop"]
    N205["L351 Expr exit"]
    N206["L352 Exception handler"]
    N207["L353 Expr logger.error"]
    N208["L356 Expr spark.stop"]
    N209["L390 Assign "]
    N210["L391 Try"]
    N211["L393 Assign today.strftime"]
    N212["L394 Assign "]
    N213["L397 Expr java_import"]
    N214["L398 Expr java_import"]
    N215["L399 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N216["L402 Assign "]
    N217["L403 Assign spark._jvm.Path"]
    N218["L408 Assign spark._jvm.Path"]
    N219["L409 If condition (see source)"]
    N220["L410 Expr fs.mkdirs"]
    N221["L414 Assign fs.create"]
    N222["L415 Expr out_stream.write_ bytearray"]
    N223["L416 Expr out_stream.close"]
    N224["L418 Expr logger.info"]
    N225["L421 Exception handler"]
    N226["L422 Expr logger.error"]
    N227["L431 Assign final_aggregated_df.withColumn().withColumn().withColumn_ substring_ final_aggregated_df.withColumn().withColumn_ col_ substring_ final_ag"]
    N228["L438 Assign df_mapped.select_ col().alias_ col"]
    N229["L444 Expr processed_df.printSchema"]
    N230["L445 Try"]
    N231["L447 Expr processed_df.write.format().option().option().option().option().option().mode().save_ processed_df.write.format().option().option().option()"]
    N232["L456 Expr logger.info"]
    N233["L459 Exception handler"]
    N234["L460 Expr logger.info"]
    N235["L463 Expr spark.stop"]
    N236["L465 Expr spark.stop"]
    N237["L469 If condition (see source)"]
    N238["L470 Expr main"]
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
    N0 --> N52
    N0 --> N53
    N0 --> N54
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
    N64 --> N65
    N64 --> N66
    N0 --> N67
    N67 --> N68
    N68 --> N69
    N68 --> N70
    N68 --> N71
    N68 --> N72
    N68 --> N73
    N68 --> N74
    N68 --> N75
    N68 --> N76
    N68 --> N77
    N68 --> N78
    N68 --> N79
    N68 --> N80
    N68 --> N81
    N67 --> N82
    N82 --> N83
    N82 --> N84
    N82 --> N85
    N67 --> N86
    N86 --> N87
    N86 --> N88
    N67 --> N89
    N89 --> N90
    N89 --> N91
    N89 --> N92
    N0 --> N93
    N93 --> N94
    N94 --> N95
    N94 --> N96
    N94 --> N97
    N97 --> N98
    N97 --> N99
    N97 --> N100
    N94 --> N101
    N101 --> N102
    N101 --> N103
    N101 --> N104
    N94 --> N105
    N93 --> N106
    N106 --> N107
    N106 --> N108
    N106 --> N109
    N0 --> N110
    N110 --> N111
    N111 --> N112
    N111 --> N113
    N111 --> N114
    N114 --> N115
    N114 --> N116
    N114 --> N117
    N111 --> N118
    N118 --> N119
    N118 --> N120
    N118 --> N121
    N111 --> N122
    N110 --> N123
    N123 --> N124
    N123 --> N125
    N123 --> N126
    N0 --> N127
    N127 --> N128
    N128 --> N129
    N128 --> N130
    N128 --> N131
    N131 --> N132
    N131 --> N133
    N131 --> N134
    N128 --> N135
    N135 --> N136
    N128 --> N137
    N127 --> N138
    N138 --> N139
    N138 --> N140
    N0 --> N141
    N141 --> N142
    N142 --> N143
    N142 --> N144
    N144 --> N145
    N142 --> N146
    N146 --> N147
    N146 --> N148
    N146 --> N149
    N142 --> N150
    N141 --> N151
    N151 --> N152
    N151 --> N153
    N151 --> N154
    N0 --> N155
    N155 --> N156
    N155 --> N157
    N157 --> N158
    N157 --> N159
    N159 --> N160
    N157 --> N161
    N161 --> N162
    N161 --> N163
    N161 --> N164
    N157 --> N165
    N155 --> N166
    N166 --> N167
    N166 --> N168
    N0 --> N169
    N169 --> N170
    N169 --> N171
    N169 --> N172
    N169 --> N173
    N169 --> N174
    N169 --> N175
    N169 --> N176
    N169 --> N177
    N169 --> N178
    N178 --> N179
    N179 --> N180
    N179 --> N181
    N179 --> N182
    N179 --> N183
    N179 --> N184
    N179 --> N185
    N179 --> N186
    N179 --> N187
    N179 --> N188
    N179 --> N189
    N178 --> N190
    N178 --> N191
    N178 --> N192
    N169 --> N193
    N193 --> N194
    N193 --> N195
    N169 --> N196
    N196 --> N197
    N196 --> N198
    N198 --> N199
    N198 --> N200
    N198 --> N201
    N196 --> N202
    N202 --> N203
    N202 --> N204
    N202 --> N205
    N169 --> N206
    N206 --> N207
    N206 --> N208
    N169 --> N209
    N169 --> N210
    N210 --> N211
    N210 --> N212
    N210 --> N213
    N210 --> N214
    N210 --> N215
    N210 --> N216
    N210 --> N217
    N210 --> N218
    N210 --> N219
    N219 --> N220
    N210 --> N221
    N210 --> N222
    N210 --> N223
    N210 --> N224
    N169 --> N225
    N225 --> N226
    N169 --> N227
    N169 --> N228
    N169 --> N229
    N169 --> N230
    N230 --> N231
    N230 --> N232
    N169 --> N233
    N233 --> N234
    N233 --> N235
    N169 --> N236
    N0 --> N237
    N237 --> N238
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
    P->>U: L32 create_spark_session
    P->>U: L33 get_etl_date
    P->>U: L35 print
    P->>U: L36 timedelta
    P->>U: L37 today.strftime
    P->>U: L39 print
    P->>U: L40 get_oracle_properties
    P->>U: L42 today.strftime
    P->>U: L43 timedelta
    P->>U: L44 timedelta
    P->>U: L46 today.strftime
    P->>U: L48 get_process_run_id
    P->>U: L48 len
    P->>U: L49 get_run_id
    P->>U: L50 setup_logger
    P->>U: L52 paths_for_read
    P->>U: L61 datetime.strptime
    P->>U: L62 date_obj.strftime
    P->>U: L63 date_obj.strftime
    P->>U: L63 date_obj.strftime().upper
    P->>U: L64 date_obj.strftime
    P->>U: L67 create_path_if_not_exists
    P->>U: L73 tables_to_read
    P->>U: L76 spark.conf.set
    P->>U: L78 today.strftime
    P->>U: L81 create_hdfs_dir
    P->>U: L83 spark.stop
    P->>U: L84 os._exit
    P->>U: L90 get_oracle_properties
    P->>U: L96 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L101 conn.setAutoCommit
    P->>U: L102 conn.createStatement
    P->>U: L103 print
    P->>U: L104 statement.execute
    P->>U: L105 conn.commit
    P->>U: L106 logger.info
    P->>U: L109 logger.error
    P->>U: L112 spark.stop
    P->>U: L113 sys.exit
    P->>U: L117 DeltaTable.forPath
    P->>U: L118 delta_table.delete
    P->>U: L121 logger.info
    P->>U: L124 spark.stop
    P->>U: L125 sys.exit
    P->>U: L130 logger.info
    P->>U: L134 col
    P->>U: L134 col
    P->>U: L134 spark.read.format
    P->>U: L134 spark.read.format().load
    P->>U: L134 spark.read.format().load().select
    P->>U: L136 logger.info
    P->>U: L137 df_raw.printSchema
    P->>U: L141 print
    P->>U: L143 spark.stop
    P->>U: L144 exit
    P->>U: L151 logger.info
    P->>U: L154 spark.stop
    P->>U: L155 exit
    P->>U: L162 logger.info
    P->>U: L164 col
    P->>U: L164 col
    P->>U: L164 spark.read.format
    P->>U: L164 spark.read.format().load
    P->>U: L164 spark.read.format().load().select
    P->>U: L166 logger.info
    P->>U: L167 df_raw.printSchema
    P->>U: L171 print
    P->>U: L173 spark.stop
    P->>U: L174 exit
    P->>U: L180 logger.info
    P->>U: L182 spark.stop
    P->>U: L183 exit
    P->>U: L189 logger.info
    P->>U: L191 col
    P->>U: L191 col
    P->>U: L191 spark.read.format
    P->>U: L191 spark.read.format().load
    P->>U: L191 spark.read.format().load().select
    P->>U: L193 logger.info
    P->>U: L194 df_raw.printSchema
    P->>U: L204 logger.info
    P->>U: L206 spark.stop
    P->>U: L214 col
    P->>U: L214 col
    P->>U: L214 spark.read.format
    P->>U: L214 spark.read.format().load
    P->>U: L214 spark.read.format().load().select
    P->>U: L217 print
    P->>U: L219 spark.stop
    P->>U: L220 sys.exit
    P->>U: L227 logger.info
    P->>U: L229 spark.stop
    P->>U: L230 sys.exit
    P->>U: L233 StructType
    P->>U: L234 StringType
    P->>U: L234 StructField
    P->>U: L235 DecimalType
    P->>U: L235 StructField
    P->>U: L243 col
    P->>U: L243 col
    P->>U: L243 spark.read.format
    P->>U: L243 spark.read.format().load
    P->>U: L243 spark.read.format().load().select
    P->>U: L247 spark.createDataFrame
    P->>U: L248 spark.stop
    P->>U: L249 sys.exit
    P->>U: L255 logger.info
    P->>U: L257 spark.createDataFrame
    P->>U: L264 get_hdfs_base
    P->>U: L267 create_spark_session
    P->>U: L268 datetime.now
    P->>U: L271 logger.info
    P->>U: L273 logger.info
    P->>U: L274 logger.info
    P->>U: L278 logger.info
    P->>U: L279 logger.info
    P->>U: L282 concurrent.futures.ThreadPoolExecutor
    P->>U: L283 executor.submit
    P->>U: L284 executor.submit
    P->>U: L285 executor.submit
    P->>U: L286 executor.submit
    P->>U: L287 executor.submit
    P->>U: L289 f1.result
    P->>U: L290 f2.result
    P->>U: L291 f4.result
    P->>U: L292 f5.result
    P->>U: L293 f3.result
    P->>U: L298 df_invtogl.unionByName
    P->>U: L298 df_invtogl.unionByName().unionByName
    P->>U: L298 df_invtogl.unionByName().unionByName().unionByName
    P->>U: L298 df_invtogl.unionByName().unionByName().unionByName().unionByName
    P->>U: L301 F.col
    P->>U: L301 F.count
    P->>U: L301 F.count().alias
    P->>U: L301 F.sum
    P->>U: L301 F.sum().alias
    P->>U: L301 final_df.groupBy
    P->>U: L301 final_df.groupBy().agg
    P->>U: L301 final_df.groupBy().agg().select
    P->>U: L303 logger.info
    P->>U: L306 logger.info
    P->>U: L314 final_result_df.select
    P->>U: L314 final_result_df.select().withColumn
    P->>U: L315 col
    P->>U: L315 col().alias
    P->>U: L316 col
    P->>U: L316 col().alias
    P->>U: L317 DecimalType
    P->>U: L317 col
    P->>U: L317 col().cast
    P->>U: L317 col().cast().alias
    P->>U: L319 lit
    P->>U: L319 to_date
    P->>U: L326 create_path_if_not_exists
    P->>U: L327 final_aggregated_df.write.format
    P->>U: L327 final_aggregated_df.write.format().mode
    P->>U: L327 final_aggregated_df.write.format().mode().option
    P->>U: L327 final_aggregated_df.write.format().mode().option().save
    P->>U: L332 logger.info
    P->>U: L347 logger.error
    P->>U: L350 spark.stop
    P->>U: L351 exit
    P->>U: L353 logger.error
    P->>U: L356 spark.stop
    P->>U: L393 today.strftime
    P->>U: L397 java_import
    P->>U: L398 java_import
    P->>U: L399 spark._jsc.hadoopConfiguration
    P->>U: L399 spark._jvm.FileSystem.get
    P->>U: L403 spark._jvm.Path
    P->>U: L408 spark._jvm.Path
    P->>U: L409 fs.exists
    P->>U: L410 fs.mkdirs
    P->>U: L414 fs.create
    P->>U: L415 bytearray
    P->>U: L415 out_stream.write
    P->>U: L416 out_stream.close
    P->>U: L418 logger.info
    P->>U: L422 logger.error
    P->>U: L432 final_aggregated_df.withColumn
    P->>U: L432 final_aggregated_df.withColumn().withColumn
    P->>U: L432 final_aggregated_df.withColumn().withColumn().withColumn
    P->>U: L433 col
    P->>U: L433 substring
    P->>U: L434 col
    P->>U: L434 substring
    P->>U: L435 col
    P->>U: L435 substring
    P->>U: L438 df_mapped.select
    P->>U: L440 col
    P->>U: L440 col().alias
    P->>U: L444 processed_df.printSchema
    P->>U: L447 processed_df.write.format
    P->>U: L447 processed_df.write.format().option
    P->>U: L447 processed_df.write.format().option().option
    P->>U: L447 processed_df.write.format().option().option().option
    P->>U: L447 processed_df.write.format().option().option().option().option
    P->>U: L447 processed_df.write.format().option().option().option().option().option
    P->>U: L447 processed_df.write.format().option().option().option().option().option().mode
    P->>U: L447 processed_df.write.format().option().option().option().option().option().mode().save
    P->>U: L456 logger.info
    P->>U: L460 logger.info
    P->>U: L463 spark.stop
    P->>U: L465 spark.stop
    P->>U: L470 main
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
    N0["CBS_Balance"]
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
    M0[src/Scripts/CBS_Balance.py]
    M1[common/constants.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/logger.py]
    M7[common/processRun.py]
    M8[common/properties.py]
    M9[common/utilites.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
