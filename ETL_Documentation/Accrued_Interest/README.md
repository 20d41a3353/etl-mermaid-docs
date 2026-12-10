# Accrued_Interest

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Accrued_Interest.py"]
    N1["common/constants.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/log_etl_modified.py"]
    N7["common/processRun.py"]
    N8["common/properties.py"]
    N9["common/read_write_oracle.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N6
    N0 --> N7
    N0 --> N8
    N4 --> N8
    N5 --> N4
    N5 --> N8
    N6 --> N8
    N6 --> N9
    N7 --> N8
    N9 --> N8
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L1 Import"]
    N2["L2 ImportFrom"]
    N3["L3 Import"]
    N4["L4 ImportFrom"]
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
    N15["L15 ImportFrom"]
    N16["L17 ImportFrom"]
    N17["L18 ImportFrom"]
    N18["L19 ImportFrom"]
    N19["L22 Import"]
    N20["L25 ImportFrom"]
    N21["L26 ImportFrom"]
    N22["L27 ImportFrom"]
    N23["L28 ImportFrom"]
    N24["L29 ImportFrom"]
    N25["L33 Assign get_oracle_properties"]
    N26["L35 Assign "]
    N27["L36 Assign "]
    N28["L37 Assign "]
    N29["L38 Assign "]
    N30["L41 FunctionDef read_oracle"]
    N31["L42 Expr "]
    N32["L43 Try"]
    N33["L44 Assign query_or_table.strip"]
    N34["L46 Return spark.read.format().option().option().option().option().option().option().load_ spark.read.format().option().option().option().option().opt"]
    N35["L54 Exception handler"]
    N36["L55 Expr print_ str"]
    N37["L56 Raise"]
    N38["L58 FunctionDef main"]
    N39["L59 Try"]
    N40["L60 Expr log_etl"]
    N41["L61 Assign etl_date.strftime"]
    N42["L62 Assign etl_date.strftime"]
    N43["L63 Assign etl_date.strftime"]
    N44["L64 Expr print"]
    N45["L65 Assign datetime.strptime"]
    N46["L66 Expr print"]
    N47["L67 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N48["L69 Expr print"]
    N49["L71 Assign "]
    N50["L75 Assign "]
    N51["L81 Assign spark.read.option().csv().toDF_ spark.read.option().csv_ spark.read.option"]
    N52["L85 Assign raw_df.count"]
    N53["L87 Expr log_etl"]
    N54["L90 Exception handler"]
    N55["L91 Expr print"]
    N56["L92 Expr log_etl"]
    N57["L93 Expr spark.stop"]
    N58["L94 Expr sys.exit"]
    N59["L96 Try"]
    N60["L98 Expr log_etl"]
    N61["L99 Assign raw_df.withColumn().withColumn().withColumn().withColumn().withColumn_ F.col().cast_ raw_df.withColumn().withColumn().withColumn().withColu"]
    N62["L107 Assign read_oracle"]
    N63["L108 Assign read_oracle"]
    N64["L109 Assign read_oracle"]
    N65["L113 Assign parsed_df.join().join().join_ F.broadcast_ parsed_df.join().join_ F.broadcast_ parsed_df.join_ F.broadcast"]
    N66["L118 Assign validated_df.withColumn().withColumn_ F.round_ validated_df.withColumn_ F.when().otherwise_ F.col_ F.col_ F.coalesce_ F.when_ F.col_ F.lit"]
    N67["L125 Assign result_df.cache"]
    N68["L129 Assign read_oracle"]
    N69["L130 Assign read_oracle"]
    N70["L131 Assign read_oracle"]
    N71["L135 Assign F.broadcast().join_ F.broadcast"]
    N72["L136 Expr head_cgl_map.show"]
    N73["L137 Assign head_cgl_map.cache"]
    N74["L139 Assign head_cgl_map.select().distinct_ head_cgl_map.select"]
    N75["L141 Assign head_df.cache"]
    N76["L142 Assign head_cgl_map.join().groupBy().agg_ F.sum().alias_ head_cgl_map.join().groupBy_ F.sum_ head_cgl_map.join"]
    N77["L145 Expr result_df.count"]
    N78["L150 Assign head_cgl_map.join().groupBy().agg_ F.sum().alias_ head_cgl_map.join().groupBy_ F.sum_ head_cgl_map.join"]
    N79["L155 Expr print"]
    N80["L157 Assign head_df.join().join().withColumn().withColumn().withColumn().filter_ head_df.join().join().withColumn().withColumn().withColumn_ F.col_ F."]
    N81["L168 Expr print"]
    N82["L171 Expr log_etl"]
    N83["L173 Exception handler"]
    N84["L174 Expr print"]
    N85["L175 Expr log_etl"]
    N86["L176 Expr spark.stop"]
    N87["L177 Expr sys.exit"]
    N88["L179 Try"]
    N89["L180 Expr log_etl"]
    N90["L183 Assign final_summary_df.orderBy().select().orderBy_ col().asc_ final_summary_df.orderBy().select_ F.col().alias_ F.col().alias_ F.format_string()"]
    N91["L193 Expr create_path_if_not_exists"]
    N92["L194 Expr print"]
    N93["L196 Assign "]
    N94["L198 Expr write_csv_with_filename"]
    N95["L205 Expr print"]
    N96["L209 Assign "]
    N97["L210 Assign etl_date.strftime"]
    N98["L211 Assign final_summary_df.select().collect_ final_summary_df.select"]
    N99["L213 Assign "]
    N100["L222 Assign str_ str_ float"]
    N101["L227 Assign spark.createDataFrame_ _.join_ _.join"]
    N102["L232 Expr write_csv_with_filename"]
    N103["L238 Expr print"]
    N104["L239 Expr log_etl"]
    N105["L241 Exception handler"]
    N106["L242 Expr print"]
    N107["L243 Expr log_etl"]
    N108["L244 Expr spark.stop"]
    N109["L245 Expr sys.exit"]
    N110["L252 Try"]
    N111["L255 Expr log_etl"]
    N112["L257 Assign read_oracle"]
    N113["L260 Assign result_df.join_ accr_int_interbank.select_ F.col().alias_ F.col"]
    N114["L267 Assign head_cgl_map.join().groupBy().agg_ F.sum().alias_ head_cgl_map.join().groupBy_ F.sum_ head_cgl_map.join"]
    N115["L273 Assign head_cgl_map.filter().withColumn().join().select().distinct_ head_cgl_map.filter().withColumn().join().select_ head_cgl_map.filter().withC"]
    N116["L286 Assign interbank_memo_cgl_map.join().groupBy().agg_ F.sum().alias_ interbank_memo_cgl_map.join().groupBy_ F.sum_ interbank_memo_cgl_map.join"]
    N117["L293 Assign head_df.join().join().withColumn().withColumn().withColumn().filter_ head_df.join().join().withColumn().withColumn().withColumn_ F.col_ F."]
    N118["L309 Assign interbank_summary_df.orderBy().select().sort_ col_ interbank_summary_df.orderBy().select_ F.col().alias_ F.col().alias_ F.format_string()."]
    N119["L315 Expr log_etl"]
    N120["L319 Exception handler"]
    N121["L320 Expr print"]
    N122["L321 Expr log_etl"]
    N123["L322 Expr spark.stop"]
    N124["L323 Expr sys.exit"]
    N125["L325 Try"]
    N126["L327 Expr log_etl"]
    N127["L329 Assign "]
    N128["L331 Expr write_csv_with_filename"]
    N129["L340 Assign interbank_summary_df.orderBy().select().collect_ interbank_summary_df.orderBy().select_ interbank_summary_df.orderBy_ F.col().asc_ F.col"]
    N130["L343 Assign "]
    N131["L352 Assign str_ str_ float"]
    N132["L357 Assign spark.createDataFrame_ _.join_ _.join"]
    N133["L362 Expr write_csv_with_filename"]
    N134["L368 Expr log_etl"]
    N135["L370 Exception handler"]
    N136["L371 Expr print"]
    N137["L372 Expr log_etl"]
    N138["L373 Expr spark.stop"]
    N139["L374 Expr sys.exit"]
    N140["L378 If condition (see source)"]
    N141["L386 Assign "]
    N142["L387 Assign get_hdfs_base"]
    N143["L388 Assign create_spark_session"]
    N144["L389 Assign get_etl_date"]
    N145["L391 Assign etl_date.strftime"]
    N146["L392 Assign get_process_run_id_ len"]
    N147["L394 Expr print"]
    N148["L398 Try"]
    N149["L399 Expr log_etl"]
    N150["L401 Expr main"]
    N151["L403 Expr log_etl"]
    N152["L398 finalbody"]
    N153["L410 Try"]
    N154["L411 Expr spark.stop"]
    N155["L412 Expr sys.exit"]
    N156["L413 Exception handler"]
    N157["L414 Pass"]
    N158["L404 Exception handler"]
    N159["L405 Assign str"]
    N160["L406 Expr log_etl"]
    N161["L407 Raise"]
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
    N30 --> N31
    N30 --> N32
    N32 --> N33
    N32 --> N34
    N30 --> N35
    N35 --> N36
    N35 --> N37
    N0 --> N38
    N38 --> N39
    N39 --> N40
    N39 --> N41
    N39 --> N42
    N39 --> N43
    N39 --> N44
    N39 --> N45
    N39 --> N46
    N39 --> N47
    N39 --> N48
    N39 --> N49
    N39 --> N50
    N39 --> N51
    N39 --> N52
    N39 --> N53
    N38 --> N54
    N54 --> N55
    N54 --> N56
    N54 --> N57
    N54 --> N58
    N38 --> N59
    N59 --> N60
    N59 --> N61
    N59 --> N62
    N59 --> N63
    N59 --> N64
    N59 --> N65
    N59 --> N66
    N59 --> N67
    N59 --> N68
    N59 --> N69
    N59 --> N70
    N59 --> N71
    N59 --> N72
    N59 --> N73
    N59 --> N74
    N59 --> N75
    N59 --> N76
    N59 --> N77
    N59 --> N78
    N59 --> N79
    N59 --> N80
    N59 --> N81
    N59 --> N82
    N38 --> N83
    N83 --> N84
    N83 --> N85
    N83 --> N86
    N83 --> N87
    N38 --> N88
    N88 --> N89
    N88 --> N90
    N88 --> N91
    N88 --> N92
    N88 --> N93
    N88 --> N94
    N88 --> N95
    N88 --> N96
    N88 --> N97
    N88 --> N98
    N88 --> N99
    N88 --> N100
    N88 --> N101
    N88 --> N102
    N88 --> N103
    N88 --> N104
    N38 --> N105
    N105 --> N106
    N105 --> N107
    N105 --> N108
    N105 --> N109
    N38 --> N110
    N110 --> N111
    N110 --> N112
    N110 --> N113
    N110 --> N114
    N110 --> N115
    N110 --> N116
    N110 --> N117
    N110 --> N118
    N110 --> N119
    N38 --> N120
    N120 --> N121
    N120 --> N122
    N120 --> N123
    N120 --> N124
    N38 --> N125
    N125 --> N126
    N125 --> N127
    N125 --> N128
    N125 --> N129
    N125 --> N130
    N125 --> N131
    N125 --> N132
    N125 --> N133
    N125 --> N134
    N38 --> N135
    N135 --> N136
    N135 --> N137
    N135 --> N138
    N135 --> N139
    N0 --> N140
    N140 --> N141
    N140 --> N142
    N140 --> N143
    N140 --> N144
    N140 --> N145
    N140 --> N146
    N140 --> N147
    N140 --> N148
    N148 --> N149
    N148 --> N150
    N148 --> N151
    N140 --> N152
    N152 --> N153
    N153 --> N154
    N153 --> N155
    N152 --> N156
    N156 --> N157
    N140 --> N158
    N158 --> N159
    N158 --> N160
    N158 --> N161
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
    P->>U: L33 get_oracle_properties
    P->>U: L44 query_or_table.strip
    P->>U: L46 spark.read.format
    P->>U: L46 spark.read.format().option
    P->>U: L46 spark.read.format().option().option
    P->>U: L46 spark.read.format().option().option().option
    P->>U: L46 spark.read.format().option().option().option().option
    P->>U: L46 spark.read.format().option().option().option().option().option
    P->>U: L46 spark.read.format().option().option().option().option().option().option
    P->>U: L46 spark.read.format().option().option().option().option().option().option().load
    P->>U: L55 print
    P->>U: L55 str
    P->>U: L60 log_etl
    P->>U: L61 etl_date.strftime
    P->>U: L62 etl_date.strftime
    P->>U: L63 etl_date.strftime
    P->>U: L64 print
    P->>U: L65 datetime.strptime
    P->>U: L66 print
    P->>U: L67 date_obj.strftime
    P->>U: L67 date_obj.strftime().upper
    P->>U: L69 print
    P->>U: L81 spark.read.option
    P->>U: L81 spark.read.option().csv
    P->>U: L81 spark.read.option().csv().toDF
    P->>U: L85 raw_df.count
    P->>U: L87 log_etl
    P->>U: L91 print
    P->>U: L92 log_etl
    P->>U: L93 spark.stop
    P->>U: L94 sys.exit
    P->>U: L98 log_etl
    P->>U: L99 F.col
    P->>U: L99 F.substring
    P->>U: L99 raw_df.withColumn
    P->>U: L99 raw_df.withColumn().withColumn
    P->>U: L99 raw_df.withColumn().withColumn().withColumn
    P->>U: L99 raw_df.withColumn().withColumn().withColumn().withColumn
    P->>U: L99 raw_df.withColumn().withColumn().withColumn().withColumn().withColumn
    P->>U: L100 F.col
    P->>U: L100 F.substring
    P->>U: L101 F.col
    P->>U: L101 F.substring
    P->>U: L102 F.col
    P->>U: L102 F.substring
    P->>U: L103 F.col
    P->>U: L103 F.col().cast
    P->>U: L107 read_oracle
    P->>U: L108 read_oracle
    P->>U: L109 read_oracle
    P->>U: L113 parsed_df.join
    P->>U: L113 parsed_df.join().join
    P->>U: L113 parsed_df.join().join().join
    P->>U: L114 F.broadcast
    P->>U: L115 F.broadcast
    P->>U: L116 F.broadcast
    P->>U: L118 validated_df.withColumn
    P->>U: L118 validated_df.withColumn().withColumn
    P->>U: L120 F.coalesce
    P->>U: L120 F.col
    P->>U: L120 F.col
    P->>U: L120 F.lit
    P->>U: L120 F.lit
    P->>U: L120 F.when
    P->>U: L120 F.when().otherwise
    P->>U: L123 F.col
    P->>U: L123 F.col
    P->>U: L123 F.round
    P->>U: L125 result_df.cache
    P->>U: L129 read_oracle
    P->>U: L130 read_oracle
    P->>U: L131 read_oracle
    P->>U: L135 F.broadcast
    P->>U: L135 F.broadcast().join
    P->>U: L136 head_cgl_map.show
    P->>U: L137 head_cgl_map.cache
    P->>U: L139 head_cgl_map.select
    P->>U: L139 head_cgl_map.select().distinct
    P->>U: L141 head_df.cache
    P->>U: L142 head_cgl_map.join
    P->>U: L142 head_cgl_map.join().groupBy
    P->>U: L142 head_cgl_map.join().groupBy().agg
    P->>U: L144 F.sum
    P->>U: L144 F.sum().alias
    P->>U: L145 result_df.count
    P->>U: L150 head_cgl_map.join
    P->>U: L150 head_cgl_map.join().groupBy
    P->>U: L150 head_cgl_map.join().groupBy().agg
    P->>U: L153 F.sum
    P->>U: L153 F.sum().alias
    P->>U: L155 print
    P->>U: L157 head_df.join
    P->>U: L157 head_df.join().join
    P->>U: L157 head_df.join().join().withColumn
    P->>U: L157 head_df.join().join().withColumn().withColumn
    P->>U: L157 head_df.join().join().withColumn().withColumn().withColumn
    P->>U: L157 head_df.join().join().withColumn().withColumn().withColumn().filter
    P->>U: L160 F.coalesce
    P->>U: L160 F.col
    P->>U: L160 F.lit
    P->>U: L161 F.coalesce
    P->>U: L161 F.col
    P->>U: L161 F.lit
    P->>U: L164 F.col
    P->>U: L164 F.col
    P->>U: L164 F.col
    P->>U: L164 F.when
    P->>U: L164 F.when().otherwise
    P->>U: L165 F.col
    P->>U: L167 F.col
    P->>U: L168 print
    P->>U: L171 log_etl
    P->>U: L174 print
    P->>U: L175 log_etl
    P->>U: L176 spark.stop
    P->>U: L177 sys.exit
    P->>U: L180 log_etl
    P->>U: L183 F.col
    P->>U: L183 F.col().asc
    P->>U: L183 final_summary_df.orderBy
    P->>U: L183 final_summary_df.orderBy().select
    P->>U: L183 final_summary_df.orderBy().select().orderBy
    P->>U: L184 F.col
    P->>U: L184 F.col().alias
    P->>U: L185 F.col
    P->>U: L185 F.col().alias
    P->>U: L186 F.col
    P->>U: L186 F.format_string
    P->>U: L186 F.format_string().alias
    P->>U: L187 col
    P->>U: L187 col().asc
    P->>U: L193 create_path_if_not_exists
    P->>U: L194 print
    P->>U: L198 write_csv_with_filename
    P->>U: L205 print
    P->>U: L210 etl_date.strftime
    P->>U: L211 final_summary_df.select
    P->>U: L211 final_summary_df.select().collect
    P->>U: L223 float
    P->>U: L223 str
    P->>U: L223 str
    P->>U: L227 spark.createDataFrame
    P->>U: L228 _.join
    P->>U: L228 _.join
    P->>U: L232 write_csv_with_filename
    P->>U: L238 print
    P->>U: L239 log_etl
    P->>U: L242 print
    P->>U: L243 log_etl
    P->>U: L244 spark.stop
    P->>U: L245 sys.exit
    P->>U: L255 log_etl
    P->>U: L257 read_oracle
    P->>U: L260 result_df.join
    P->>U: L261 F.col
    P->>U: L261 F.col().alias
    P->>U: L261 accr_int_interbank.select
    P->>U: L267 head_cgl_map.join
    P->>U: L267 head_cgl_map.join().groupBy
    P->>U: L267 head_cgl_map.join().groupBy().agg
    P->>U: L269 F.sum
    P->>U: L269 F.sum().alias
    P->>U: L273 F.col
    P->>U: L273 F.col().startswith
    P->>U: L273 head_cgl_map.filter
    P->>U: L273 head_cgl_map.filter().withColumn
    P->>U: L273 head_cgl_map.filter().withColumn().join
    P->>U: L273 head_cgl_map.filter().withColumn().join().select
    P->>U: L273 head_cgl_map.filter().withColumn().join().select().distinct
    P->>U: L274 F.col
    P->>U: L274 F.substring
    P->>U: L286 interbank_memo_cgl_map.join
    P->>U: L286 interbank_memo_cgl_map.join().groupBy
    P->>U: L286 interbank_memo_cgl_map.join().groupBy().agg
    P->>U: L289 F.sum
    P->>U: L289 F.sum().alias
    P->>U: L293 head_df.join
    P->>U: L293 head_df.join().join
    P->>U: L293 head_df.join().join().withColumn
    P->>U: L293 head_df.join().join().withColumn().withColumn
    P->>U: L293 head_df.join().join().withColumn().withColumn().withColumn
    P->>U: L293 head_df.join().join().withColumn().withColumn().withColumn().filter
    P->>U: L296 F.coalesce
    P->>U: L296 F.col
    P->>U: L296 F.lit
    P->>U: L297 F.coalesce
    P->>U: L297 F.col
    P->>U: L297 F.lit
    P->>U: L300 F.col
    P->>U: L300 F.col
    P->>U: L300 F.col
    P->>U: L300 F.when
    P->>U: L300 F.when().otherwise
    P->>U: L301 F.col
    P->>U: L303 F.col
    P->>U: L309 F.col
    P->>U: L309 F.col().asc
    P->>U: L309 interbank_summary_df.orderBy
    P->>U: L309 interbank_summary_df.orderBy().select
    P->>U: L309 interbank_summary_df.orderBy().select().sort
    P->>U: L310 F.col
    P->>U: L310 F.col().alias
    P->>U: L311 F.col
    P->>U: L311 F.col().alias
    P->>U: L312 F.col
    P->>U: L312 F.format_string
    P->>U: L312 F.format_string().alias
    P->>U: L313 col
    P->>U: L315 log_etl
    P->>U: L320 print
    P->>U: L321 log_etl
    P->>U: L322 spark.stop
    P->>U: L323 sys.exit
    P->>U: L327 log_etl
    P->>U: L331 write_csv_with_filename
    P->>U: L340 F.col
    P->>U: L340 F.col().asc
    P->>U: L340 interbank_summary_df.orderBy
    P->>U: L340 interbank_summary_df.orderBy().select
    P->>U: L340 interbank_summary_df.orderBy().select().collect
    P->>U: L353 float
    P->>U: L353 str
    P->>U: L353 str
    P->>U: L357 spark.createDataFrame
    P->>U: L358 _.join
    P->>U: L358 _.join
    P->>U: L362 write_csv_with_filename
    P->>U: L368 log_etl
    P->>U: L371 print
    P->>U: L372 log_etl
    P->>U: L373 spark.stop
    P->>U: L374 sys.exit
    P->>U: L387 get_hdfs_base
    P->>U: L388 create_spark_session
    P->>U: L389 get_etl_date
    P->>U: L391 etl_date.strftime
    P->>U: L392 get_process_run_id
    P->>U: L392 len
    P->>U: L394 print
    P->>U: L399 log_etl
    P->>U: L401 main
    P->>U: L403 log_etl
    P->>U: L405 str
    P->>U: L406 log_etl
    P->>U: L411 spark.stop
    P->>U: L412 sys.exit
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
    N0["Accrued_Interest"]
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
    M0[src/Scripts/Accrued_Interest.py]
    M1[common/constants.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/log_etl_modified.py]
    M7[common/processRun.py]
    M8[common/properties.py]
    M9[common/read_write_oracle.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
