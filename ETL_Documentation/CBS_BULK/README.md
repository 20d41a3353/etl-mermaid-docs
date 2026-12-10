# CBS_BULK

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/CBS_BULK.py"]
    N1["common/constants.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/log_etl_modified.py"]
    N7["common/logger.py"]
    N8["common/pattern.py"]
    N9["common/processRun.py"]
    N10["common/properties.py"]
    N11["common/read_write_oracle.py"]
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
    N4 --> N10
    N5 --> N4
    N5 --> N10
    N6 --> N10
    N6 --> N11
    N9 --> N10
    N11 --> N10
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 Import"]
    N4["L5 ImportFrom"]
    N5["L6 ImportFrom"]
    N6["L7 ImportFrom"]
    N7["L8 ImportFrom"]
    N8["L9 ImportFrom"]
    N9["L10 Import"]
    N10["L11 ImportFrom"]
    N11["L12 ImportFrom"]
    N12["L13 Import"]
    N13["L14 Import"]
    N14["L15 ImportFrom"]
    N15["L16 ImportFrom"]
    N16["L17 ImportFrom"]
    N17["L19 Import"]
    N18["L21 ImportFrom"]
    N19["L22 ImportFrom"]
    N20["L23 ImportFrom"]
    N21["L24 ImportFrom"]
    N22["L25 ImportFrom"]
    N23["L26 ImportFrom"]
    N24["L27 ImportFrom"]
    N25["L28 ImportFrom"]
    N26["L29 ImportFrom"]
    N27["L30 ImportFrom"]
    N28["L32 ImportFrom"]
    N29["L33 ImportFrom"]
    N30["L34 ImportFrom"]
    N31["L35 ImportFrom"]
    N32["L36 ImportFrom"]
    N33["L38 FunctionDef parse_financial_amount"]
    N34["L39 Expr "]
    N35["L43 Try"]
    N36["L45 Assign F.col"]
    N37["L48 Assign F.regexp_replace().cast_ F.regexp_replace"]
    N38["L49 Assign F.substring"]
    N39["L51 Assign F.when().when().otherwise_ F.when().when_ F.when_ amount_col.isNull"]
    N40["L56 If condition (see source)"]
    N41["L57 Assign "]
    N42["L56 orelse"]
    N43["L59 Assign "]
    N44["L61 Assign "]
    N45["L64 If condition (see source)"]
    N46["L66 Assign "]
    N47["L64 orelse"]
    N48["L70 Assign "]
    N49["L72 Return final_val.cast"]
    N50["L73 Exception handler"]
    N51["L74 Expr print"]
    N52["L76 FunctionDef main"]
    N53["L77 Try"]
    N54["L79 Expr print"]
    N55["L81 Assign "]
    N56["L82 Assign datetime.strptime"]
    N57["L83 Assign date_obj.strftime"]
    N58["L84 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N59["L85 Assign date_obj.strftime"]
    N60["L87 Assign date_obj.strftime"]
    N61["L89 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N62["L91 Assign "]
    N63["L92 Assign "]
    N64["L94 Expr print"]
    N65["L96 Expr log_etl"]
    N66["L99 Assign "]
    N67["L100 Assign read_oracle"]
    N68["L104 Assign control_file_master_df.select().collect_ control_file_master_df.select"]
    N69["L106 If condition (see source)"]
    N70["L107 Expr log_etl"]
    N71["L108 Expr print"]
    N72["L109 Expr log_etl"]
    N73["L110 Expr spark.stop"]
    N74["L111 Expr sys.exit"]
    N75["L113 Expr print"]
    N76["L114 Assign "]
    N77["L115 Assign defaultdict"]
    N78["L116 For"]
    N79["L118 Assign re.match"]
    N80["L119 If condition (see source)"]
    N81["L120 Assign match.group"]
    N82["L121 Expr _.append"]
    N83["L122 Assign "]
    N84["L123 For"]
    N85["L124 Assign "]
    N86["L125 Expr all_paths.extend"]
    N87["L127 Assign read_patterns"]
    N88["L129 If condition (see source)"]
    N89["L130 Expr log_etl"]
    N90["L131 Expr print"]
    N91["L132 Expr log_etl"]
    N92["L133 Expr spark.stop"]
    N93["L134 Expr sys.exit"]
    N94["L136 Expr log_etl"]
    N95["L138 Exception handler"]
    N96["L139 Expr log_etl"]
    N97["L140 Expr print"]
    N98["L141 Expr spark.stop"]
    N99["L142 Expr sys.exit"]
    N100["L145 Try"]
    N101["L146 Expr log_etl"]
    N102["L147 Expr print"]
    N103["L148 Assign spark.read.format().load().withColumn_ regexp_replace_ spark.read.format().load_ substring_index_ input_file_name_ spark.read.format"]
    N104["L149 Expr log_etl"]
    N105["L150 Exception handler"]
    N106["L151 Expr log_etl"]
    N107["L152 Expr print"]
    N108["L153 Expr spark.stop"]
    N109["L154 Expr sys.exit"]
    N110["L157 Try"]
    N111["L158 Expr log_etl"]
    N112["L159 Assign "]
    N113["L160 Assign read_oracle"]
    N114["L161 Assign parameters.collect"]
    N115["L162 Assign "]
    N116["L163 Assign "]
    N117["L164 For"]
    N118["L165 If condition (see source)"]
    N119["L166 Assign "]
    N120["L167 Expr columns.append"]
    N121["L168 Assign int"]
    N122["L169 Assign int"]
    N123["L170 Assign "]
    N124["L171 Assign transformed_df.withColumn_ trim_ substring_ col"]
    N125["L181 Assign transformed_df.drop"]
    N126["L182 Expr log_etl"]
    N127["L183 Exception handler"]
    N128["L184 Expr log_etl"]
    N129["L185 Expr print"]
    N130["L186 Expr spark.stop"]
    N131["L187 Expr sys.exit"]
    N132["L189 Try"]
    N133["L190 Expr log_etl"]
    N134["L191 If condition (see source)"]
    N135["L192 Assign "]
    N136["L193 If condition (see source)"]
    N137["L194 Expr print"]
    N138["L195 Assign "]
    N139["L196 If condition (see source)"]
    N140["L197 Assign "]
    N141["L198 Assign transformed_df.withColumn_ lit"]
    N142["L199 If condition (see source)"]
    N143["L200 Assign "]
    N144["L203 Assign parse_financial_amount().alias_ F.col_ parse_financial_amount"]
    N145["L208 Assign transformed_df.select"]
    N146["L210 Assign transformed_df.withColumn_ regexp_replace_ col"]
    N147["L213 If condition (see source)"]
    N148["L214 Assign transformed_df.select().withColumn_ to_date_ transformed_df.select_ lit"]
    N149["L213 orelse"]
    N150["L216 Assign transformed_df.select().withColumn_ to_date_ transformed_df.select_ lit"]
    N151["L217 Expr log_etl"]
    N152["L218 Exception handler"]
    N153["L219 Expr log_etl"]
    N154["L220 Expr print"]
    N155["L221 Expr spark.stop"]
    N156["L222 Expr sys.exit"]
    N157["L225 Try"]
    N158["L226 Expr log_etl"]
    N159["L227 Assign "]
    N160["L228 Assign create_path_if_not_exists"]
    N161["L229 Expr print"]
    N162["L231 Expr transformed_df.write.format().mode().option().save_ transformed_df.write.format().mode().option_ transformed_df.write.format().mode_ transfo"]
    N163["L232 Expr print"]
    N164["L233 Expr log_etl"]
    N165["L234 Exception handler"]
    N166["L235 Expr log_etl"]
    N167["L236 Expr print"]
    N168["L237 Expr spark.stop"]
    N169["L238 Expr sys.exit"]
    N170["L242 Try"]
    N171["L244 Assign spark.read.format().load_ spark.read.format"]
    N172["L245 Assign df_raw_datalake.groupBy().agg_ count().alias_ df_raw_datalake.groupBy_ count"]
    N173["L246 Assign file_count_df.agg().collect_ file_count_df.agg_ F.sum"]
    N174["L248 Assign control_file_master_df.alias().join().select_ col_ col().cast_ col().alias_ control_file_master_df.alias().join_ file_count_df.alias_ col_"]
    N175["L264 Assign comparison_df.withColumn_ F.when_ col_ col"]
    N176["L267 Assign comparison_df.filter_ col().isNotNull_ col().isNotNull_ col_ col"]
    N177["L269 Assign comparison_df.filter_ col().isNull_ col().isNull_ col().isNull_ col_ col_ col"]
    N178["L270 Assign unmatched_files.count"]
    N179["L271 Assign unmatched_files._jdf.showString"]
    N180["L274 Try"]
    N181["L275 Assign get_oracle_properties"]
    N182["L276 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N183["L281 Expr conn.setAutoCommit"]
    N184["L282 Assign "]
    N185["L290 Assign conn.prepareStatement"]
    N186["L291 Expr log_etl"]
    N187["L292 For"]
    N188["L293 Expr stmt.setInt_ int"]
    N189["L294 Expr stmt.setString"]
    N190["L295 Expr stmt.setString"]
    N191["L296 Expr stmt.setString"]
    N192["L297 Expr stmt.addBatch"]
    N193["L298 Expr stmt.executeBatch"]
    N194["L299 Expr conn.commit"]
    N195["L300 Expr log_etl"]
    N196["L301 Expr stmt.close"]
    N197["L302 Expr conn.close"]
    N198["L303 Exception handler"]
    N199["L304 Expr log_etl"]
    N200["L307 Expr log_etl"]
    N201["L309 Expr java_import"]
    N202["L310 Expr java_import"]
    N203["L311 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N204["L312 Assign "]
    N205["L313 Assign len"]
    N206["L314 Assign spark._jvm.Path"]
    N207["L315 Assign spark._jvm.Path"]
    N208["L316 If condition (see source)"]
    N209["L317 Expr fs.mkdirs"]
    N210["L318 Assign fs.create"]
    N211["L319 Assign _.join"]
    N212["L321 Assign "]
    N213["L323 Expr out_stream.write_ bytearray"]
    N214["L324 Expr out_stream.close"]
    N215["L325 Expr print"]
    N216["L327 If condition (see source)"]
    N217["L328 If condition (see source)"]
    N218["L329 Assign "]
    N219["L328 orelse"]
    N220["L331 Assign "]
    N221["L333 Expr print"]
    N222["L334 Expr print"]
    N223["L335 Expr spark.stop"]
    N224["L336 Expr sys.exit"]
    N225["L337 Expr log_etl"]
    N226["L338 Exception handler"]
    N227["L339 Expr log_etl"]
    N228["L340 Expr print"]
    N229["L341 Expr spark.stop"]
    N230["L342 Expr sys.exit"]
    N231["L347 If condition (see source)"]
    N232["L348 Try"]
    N233["L349 Assign get_hdfs_base"]
    N234["L350 Assign create_spark_session"]
    N235["L351 Expr spark.conf.set"]
    N236["L352 Assign "]
    N237["L354 Assign "]
    N238["L355 Assign get_etl_date"]
    N239["L356 Assign today.strftime"]
    N240["L357 Assign today.strftime"]
    N241["L358 Assign "]
    N242["L361 Assign datetime.strptime"]
    N243["L362 Assign datetime.strptime"]
    N244["L363 Assign "]
    N245["L364 Assign "]
    N246["L365 While condition (see source)"]
    N247["L366 Expr generated_dates.append_ current_date.strftime"]
    N248["L367 AugAssign"]
    N249["L368 Expr print"]
    N250["L370 Assign "]
    N251["L371 Assign get_run_id"]
    N252["L372 Assign get_process_run_id_ len"]
    N253["L374 Expr print"]
    N254["L377 For"]
    N255["L378 With"]
    N256["L379 Assign executor.submit"]
    N257["L380 For"]
    N258["L381 Try"]
    N259["L382 Expr future.result"]
    N260["L383 Exception handler"]
    N261["L384 Expr print"]
    N262["L385 Expr spark.stop"]
    N263["L386 Expr sys.exit"]
    N264["L387 Expr spark.stop"]
    N265["L388 Expr sys.exit"]
    N266["L389 Exception handler"]
    N267["L390 Expr print"]
    N268["L391 Expr spark.stop"]
    N269["L392 Expr sys.exit"]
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
    N35 --> N36
    N35 --> N37
    N35 --> N38
    N35 --> N39
    N35 --> N40
    N40 --> N41
    N35 --> N42
    N42 --> N43
    N35 --> N44
    N35 --> N45
    N45 --> N46
    N35 --> N47
    N47 --> N48
    N35 --> N49
    N33 --> N50
    N50 --> N51
    N0 --> N52
    N52 --> N53
    N53 --> N54
    N53 --> N55
    N53 --> N56
    N53 --> N57
    N53 --> N58
    N53 --> N59
    N53 --> N60
    N53 --> N61
    N53 --> N62
    N53 --> N63
    N53 --> N64
    N53 --> N65
    N53 --> N66
    N53 --> N67
    N53 --> N68
    N53 --> N69
    N69 --> N70
    N69 --> N71
    N69 --> N72
    N69 --> N73
    N69 --> N74
    N53 --> N75
    N53 --> N76
    N53 --> N77
    N53 --> N78
    N78 --> N79
    N78 --> N80
    N80 --> N81
    N80 --> N82
    N53 --> N83
    N53 --> N84
    N84 --> N85
    N84 --> N86
    N53 --> N87
    N53 --> N88
    N88 --> N89
    N88 --> N90
    N88 --> N91
    N88 --> N92
    N88 --> N93
    N53 --> N94
    N52 --> N95
    N95 --> N96
    N95 --> N97
    N95 --> N98
    N95 --> N99
    N52 --> N100
    N100 --> N101
    N100 --> N102
    N100 --> N103
    N100 --> N104
    N52 --> N105
    N105 --> N106
    N105 --> N107
    N105 --> N108
    N105 --> N109
    N52 --> N110
    N110 --> N111
    N110 --> N112
    N110 --> N113
    N110 --> N114
    N110 --> N115
    N110 --> N116
    N110 --> N117
    N117 --> N118
    N118 --> N119
    N118 --> N120
    N118 --> N121
    N118 --> N122
    N118 --> N123
    N118 --> N124
    N110 --> N125
    N110 --> N126
    N52 --> N127
    N127 --> N128
    N127 --> N129
    N127 --> N130
    N127 --> N131
    N52 --> N132
    N132 --> N133
    N132 --> N134
    N134 --> N135
    N132 --> N136
    N136 --> N137
    N136 --> N138
    N132 --> N139
    N139 --> N140
    N139 --> N141
    N132 --> N142
    N142 --> N143
    N132 --> N144
    N132 --> N145
    N132 --> N146
    N132 --> N147
    N147 --> N148
    N132 --> N149
    N149 --> N150
    N132 --> N151
    N52 --> N152
    N152 --> N153
    N152 --> N154
    N152 --> N155
    N152 --> N156
    N52 --> N157
    N157 --> N158
    N157 --> N159
    N157 --> N160
    N157 --> N161
    N157 --> N162
    N157 --> N163
    N157 --> N164
    N52 --> N165
    N165 --> N166
    N165 --> N167
    N165 --> N168
    N165 --> N169
    N52 --> N170
    N170 --> N171
    N170 --> N172
    N170 --> N173
    N170 --> N174
    N170 --> N175
    N170 --> N176
    N170 --> N177
    N170 --> N178
    N170 --> N179
    N170 --> N180
    N180 --> N181
    N180 --> N182
    N180 --> N183
    N180 --> N184
    N180 --> N185
    N180 --> N186
    N180 --> N187
    N187 --> N188
    N187 --> N189
    N187 --> N190
    N187 --> N191
    N187 --> N192
    N180 --> N193
    N180 --> N194
    N180 --> N195
    N180 --> N196
    N180 --> N197
    N170 --> N198
    N198 --> N199
    N170 --> N200
    N170 --> N201
    N170 --> N202
    N170 --> N203
    N170 --> N204
    N170 --> N205
    N170 --> N206
    N170 --> N207
    N170 --> N208
    N208 --> N209
    N170 --> N210
    N170 --> N211
    N170 --> N212
    N170 --> N213
    N170 --> N214
    N170 --> N215
    N170 --> N216
    N216 --> N217
    N217 --> N218
    N216 --> N219
    N219 --> N220
    N216 --> N221
    N216 --> N222
    N216 --> N223
    N216 --> N224
    N170 --> N225
    N52 --> N226
    N226 --> N227
    N226 --> N228
    N226 --> N229
    N226 --> N230
    N0 --> N231
    N231 --> N232
    N232 --> N233
    N232 --> N234
    N232 --> N235
    N232 --> N236
    N232 --> N237
    N232 --> N238
    N232 --> N239
    N232 --> N240
    N232 --> N241
    N232 --> N242
    N232 --> N243
    N232 --> N244
    N232 --> N245
    N232 --> N246
    N246 --> N247
    N246 --> N248
    N232 --> N249
    N232 --> N250
    N232 --> N251
    N232 --> N252
    N232 --> N253
    N232 --> N254
    N254 --> N255
    N255 --> N256
    N255 --> N257
    N257 --> N258
    N258 --> N259
    N257 --> N260
    N260 --> N261
    N260 --> N262
    N260 --> N263
    N232 --> N264
    N232 --> N265
    N231 --> N266
    N266 --> N267
    N266 --> N268
    N266 --> N269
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
    P->>U: L45 F.col
    P->>U: L48 F.regexp_replace
    P->>U: L48 F.regexp_replace().cast
    P->>U: L49 F.substring
    P->>U: L51 F.when
    P->>U: L51 F.when().when
    P->>U: L51 F.when().when().otherwise
    P->>U: L51 amount_col.isNull
    P->>U: L72 final_val.cast
    P->>U: L74 print
    P->>U: L79 print
    P->>U: L82 datetime.strptime
    P->>U: L83 date_obj.strftime
    P->>U: L84 date_obj.strftime
    P->>U: L84 date_obj.strftime().upper
    P->>U: L85 date_obj.strftime
    P->>U: L87 date_obj.strftime
    P->>U: L89 date_obj.strftime
    P->>U: L89 date_obj.strftime().upper
    P->>U: L94 print
    P->>U: L96 log_etl
    P->>U: L100 read_oracle
    P->>U: L104 control_file_master_df.select
    P->>U: L104 control_file_master_df.select().collect
    P->>U: L106 len
    P->>U: L107 log_etl
    P->>U: L108 print
    P->>U: L109 log_etl
    P->>U: L110 spark.stop
    P->>U: L111 sys.exit
    P->>U: L113 print
    P->>U: L115 defaultdict
    P->>U: L118 re.match
    P->>U: L120 match.group
    P->>U: L121 _.append
    P->>U: L123 grouped.items
    P->>U: L125 all_paths.extend
    P->>U: L127 read_patterns
    P->>U: L129 len
    P->>U: L130 log_etl
    P->>U: L131 print
    P->>U: L132 log_etl
    P->>U: L133 spark.stop
    P->>U: L134 sys.exit
    P->>U: L136 log_etl
    P->>U: L139 log_etl
    P->>U: L140 print
    P->>U: L141 spark.stop
    P->>U: L142 sys.exit
    P->>U: L146 log_etl
    P->>U: L147 print
    P->>U: L148 input_file_name
    P->>U: L148 regexp_replace
    P->>U: L148 spark.read.format
    P->>U: L148 spark.read.format().load
    P->>U: L148 spark.read.format().load().withColumn
    P->>U: L148 substring_index
    P->>U: L149 log_etl
    P->>U: L151 log_etl
    P->>U: L152 print
    P->>U: L153 spark.stop
    P->>U: L154 sys.exit
    P->>U: L158 log_etl
    P->>U: L160 read_oracle
    P->>U: L161 parameters.collect
    P->>U: L167 columns.append
    P->>U: L168 int
    P->>U: L169 int
    P->>U: L171 transformed_df.withColumn
    P->>U: L173 trim
    P->>U: L174 substring
    P->>U: L175 col
    P->>U: L181 transformed_df.drop
    P->>U: L182 log_etl
    P->>U: L184 log_etl
    P->>U: L185 print
    P->>U: L186 spark.stop
    P->>U: L187 sys.exit
    P->>U: L190 log_etl
    P->>U: L194 print
    P->>U: L198 lit
    P->>U: L198 transformed_df.withColumn
    P->>U: L204 F.col
    P->>U: L204 parse_financial_amount
    P->>U: L204 parse_financial_amount().alias
    P->>U: L208 transformed_df.select
    P->>U: L210 col
    P->>U: L210 regexp_replace
    P->>U: L210 transformed_df.withColumn
    P->>U: L214 lit
    P->>U: L214 to_date
    P->>U: L214 transformed_df.select
    P->>U: L214 transformed_df.select().withColumn
    P->>U: L216 lit
    P->>U: L216 to_date
    P->>U: L216 transformed_df.select
    P->>U: L216 transformed_df.select().withColumn
    P->>U: L217 log_etl
    P->>U: L219 log_etl
    P->>U: L220 print
    P->>U: L221 spark.stop
    P->>U: L222 sys.exit
    P->>U: L226 log_etl
    P->>U: L228 create_path_if_not_exists
    P->>U: L229 print
    P->>U: L231 transformed_df.write.format
    P->>U: L231 transformed_df.write.format().mode
    P->>U: L231 transformed_df.write.format().mode().option
    P->>U: L231 transformed_df.write.format().mode().option().save
    P->>U: L232 print
    P->>U: L233 log_etl
    P->>U: L235 log_etl
    P->>U: L236 print
    P->>U: L237 spark.stop
    P->>U: L238 sys.exit
    P->>U: L244 spark.read.format
    P->>U: L244 spark.read.format().load
    P->>U: L245 count
    P->>U: L245 count().alias
    P->>U: L245 df_raw_datalake.groupBy
    P->>U: L245 df_raw_datalake.groupBy().agg
    P->>U: L246 F.sum
    P->>U: L246 file_count_df.agg
    P->>U: L246 file_count_df.agg().collect
    P->>U: L249 control_file_master_df.alias
    P->>U: L249 control_file_master_df.alias().join
    P->>U: L249 control_file_master_df.alias().join().select
    P->>U: L251 file_count_df.alias
    P->>U: L256 col
    P->>U: L257 col
    P->>U: L257 col().cast
    P->>U: L258 col
    P->>U: L258 col().alias
    P->>U: L264 comparison_df.withColumn
    P->>U: L265 F.when
    P->>U: L265 col
    P->>U: L265 col
    P->>U: L267 col
    P->>U: L267 col
    P->>U: L267 col().isNotNull
    P->>U: L267 col().isNotNull
    P->>U: L267 comparison_df.filter
    P->>U: L269 col
    P->>U: L269 col
    P->>U: L269 col
    P->>U: L269 col().isNull
    P->>U: L269 col().isNull
    P->>U: L269 col().isNull
    P->>U: L269 comparison_df.filter
    P->>U: L270 unmatched_files.count
    P->>U: L271 unmatched_files._jdf.showString
    P->>U: L275 get_oracle_properties
    P->>U: L276 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L281 conn.setAutoCommit
    P->>U: L290 conn.prepareStatement
    P->>U: L291 log_etl
    P->>U: L292 existing_files_count.collect
    P->>U: L293 int
    P->>U: L293 stmt.setInt
    P->>U: L294 stmt.setString
    P->>U: L295 stmt.setString
    P->>U: L296 stmt.setString
    P->>U: L297 stmt.addBatch
    P->>U: L298 stmt.executeBatch
    P->>U: L299 conn.commit
    P->>U: L300 log_etl
    P->>U: L301 stmt.close
    P->>U: L302 conn.close
    P->>U: L304 log_etl
    P->>U: L307 log_etl
    P->>U: L309 java_import
    P->>U: L310 java_import
    P->>U: L311 spark._jsc.hadoopConfiguration
    P->>U: L311 spark._jvm.FileSystem.get
    P->>U: L313 len
    P->>U: L314 spark._jvm.Path
    P->>U: L315 spark._jvm.Path
    P->>U: L316 fs.exists
    P->>U: L317 fs.mkdirs
    P->>U: L318 fs.create
    P->>U: L319 _.join
    P->>U: L323 bytearray
    P->>U: L323 out_stream.write
    P->>U: L324 out_stream.close
    P->>U: L325 print
    P->>U: L327 len
    P->>U: L333 print
    P->>U: L334 print
    P->>U: L335 spark.stop
    P->>U: L336 sys.exit
    P->>U: L337 log_etl
    P->>U: L339 log_etl
    P->>U: L340 print
    P->>U: L341 spark.stop
    P->>U: L342 sys.exit
    P->>U: L349 get_hdfs_base
    P->>U: L350 create_spark_session
    P->>U: L351 spark.conf.set
    P->>U: L355 get_etl_date
    P->>U: L356 today.strftime
    P->>U: L357 today.strftime
    P->>U: L361 datetime.strptime
    P->>U: L362 datetime.strptime
    P->>U: L366 current_date.strftime
    P->>U: L366 generated_dates.append
    P->>U: L367 timedelta
    P->>U: L368 print
    P->>U: L371 get_run_id
    P->>U: L372 get_process_run_id
    P->>U: L372 len
    P->>U: L374 print
    P->>U: L378 concurrent.futures.ThreadPoolExecutor
    P->>U: L379 executor.submit
    P->>U: L380 concurrent.futures.as_completed
    P->>U: L382 future.result
    P->>U: L384 print
    P->>U: L385 spark.stop
    P->>U: L386 sys.exit
    P->>U: L387 spark.stop
    P->>U: L388 sys.exit
    P->>U: L390 print
    P->>U: L391 spark.stop
    P->>U: L392 sys.exit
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
    N0["CBS_BULK"]
    N1["Spark (reference)"]
    N2["Oracle (reference)"]
    N3["Kafka (reference)"]
    N4["Data lake (reference)"]
    N5["HDFS (reference)"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
```

## Mindmap

```mermaid
mindmap
  root((Pipeline))
    M0[src/Scripts/CBS_BULK.py]
    M1[common/constants.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/log_etl_modified.py]
    M7[common/logger.py]
    M8[common/pattern.py]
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
