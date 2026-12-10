# BGL_pipeline

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/BGL_pipeline.py"]
    N1["common/constants.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/pattern.py"]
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
    N0 --> N9
    N4 --> N8
    N5 --> N4
    N5 --> N8
    N7 --> N8
    N9 --> N8
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L3 Import"]
    N2["L4 Import"]
    N3["L5 Import"]
    N4["L6 ImportFrom"]
    N5["L7 ImportFrom"]
    N6["L8 ImportFrom"]
    N7["L9 ImportFrom"]
    N8["L10 ImportFrom"]
    N9["L11 ImportFrom"]
    N10["L12 ImportFrom"]
    N11["L13 ImportFrom"]
    N12["L14 ImportFrom"]
    N13["L15 ImportFrom"]
    N14["L16 ImportFrom"]
    N15["L17 ImportFrom"]
    N16["L18 ImportFrom"]
    N17["L19 ImportFrom"]
    N18["L21 ImportFrom"]
    N19["L25 FunctionDef get_last_processed_date"]
    N20["L27 Assign "]
    N21["L35 Assign read_oracle"]
    N22["L37 Assign tracker_df.collect"]
    N23["L38 Return "]
    N24["L45 FunctionDef is_processed"]
    N25["L47 Assign "]
    N26["L55 Assign read_oracle"]
    N27["L56 Return tracker_df.collect"]
    N28["L62 FunctionDef main"]
    N29["L63 Try"]
    N30["L64 Expr print"]
    N31["L65 Assign "]
    N32["L66 Assign get_hdfs_base"]
    N33["L67 Expr print"]
    N34["L68 Assign create_spark_session"]
    N35["L70 Assign get_etl_date"]
    N36["L73 Assign today.strftime"]
    N37["L74 Assign today.strftime"]
    N38["L75 Assign today.strftime"]
    N39["L76 Assign "]
    N40["L78 Assign get_process_run_id_ len"]
    N41["L83 Assign get_run_id"]
    N42["L85 Expr print"]
    N43["L86 Expr print"]
    N44["L87 Expr print"]
    N45["L90 Expr print"]
    N46["L91 Expr print"]
    N47["L96 Expr print"]
    N48["L97 Assign get_last_processed_date"]
    N49["L98 Expr print"]
    N50["L99 Expr print"]
    N51["L101 If condition (see source)"]
    N52["L102 Expr print"]
    N53["L106 Assign "]
    N54["L101 orelse"]
    N55["L108 Assign timedelta"]
    N56["L110 Assign "]
    N57["L112 Expr print"]
    N58["L113 Expr print"]
    N59["L118 If condition (see source)"]
    N60["L119 Expr print"]
    N61["L124 Expr print"]
    N62["L129 Raise"]
    N63["L118 orelse"]
    N64["L133 Expr print"]
    N65["L134 Expr print"]
    N66["L139 Expr java_import"]
    N67["L140 Expr java_import"]
    N68["L141 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N69["L144 Assign from_date.strftime"]
    N70["L145 Assign "]
    N71["L147 Assign today.strftime"]
    N72["L148 Assign "]
    N73["L150 Assign datetime.strptime"]
    N74["L151 Assign datetime.strptime"]
    N75["L152 Assign "]
    N76["L153 Assign "]
    N77["L154 While condition (see source)"]
    N78["L155 Expr generated_dates.append_ current_date.strftime"]
    N79["L156 AugAssign"]
    N80["L157 Expr print"]
    N81["L160 For"]
    N82["L162 Assign "]
    N83["L164 Assign "]
    N84["L165 Assign "]
    N85["L166 Expr allpaths.append"]
    N86["L168 Assign read_patterns"]
    N87["L170 Expr print"]
    N88["L171 Expr print"]
    N89["L176 Assign "]
    N90["L177 Assign datetime.strptime"]
    N91["L178 Assign date_obj.strftime"]
    N92["L179 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N93["L180 Assign date_obj.strftime"]
    N94["L181 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N95["L183 Assign "]
    N96["L184 Assign "]
    N97["L185 Expr create_path_if_not_exists"]
    N98["L186 Expr create_path_if_not_exists"]
    N99["L189 If condition (see source)"]
    N100["L193 Assign "]
    N101["L202 Assign read_oracle"]
    N102["L203 Assign check_df.collect"]
    N103["L205 If condition (see source)"]
    N104["L207 Expr print"]
    N105["L208 Assign spark.createDataFrame"]
    N106["L210 Expr write_oracle"]
    N107["L211 Expr print"]
    N108["L205 orelse"]
    N109["L214 Expr print"]
    N110["L189 orelse"]
    N111["L218 Try"]
    N112["L222 Expr print"]
    N113["L223 Assign spark.read.format().load().withColumn_ regexp_replace_ spark.read.format().load_ substring_index_ input_file_name_ spark.read.format"]
    N114["L224 Assign file_df.select().first_ file_df.select"]
    N115["L225 Assign _.upper_ file_name.split"]
    N116["L226 Assign datetime.strptime().strftime_ datetime.strptime_ file_name.split"]
    N117["L232 Assign split_ col"]
    N118["L238 Assign file_df.select_ concat().alias_ parts.getItem().alias_ parts.getItem().alias_ parts.getItem().alias_ parts.getItem().alias_ parts.getItem("]
    N119["L249 Assign parsed_df.count"]
    N120["L250 Expr print"]
    N121["L252 Assign parsed_df.withColumn_ F.lit"]
    N122["L253 Expr parsed_df.cache"]
    N123["L259 Expr parsed_df.write.format().mode().option().option().save_ parsed_df.write.format().mode().option().option_ parsed_df.write.format().mode().opt"]
    N124["L265 Expr print"]
    N125["L268 Try"]
    N126["L270 Assign _.upper_ file_name.split"]
    N127["L271 Assign datetime.strptime().strftime_ datetime.strptime_ file_name.split"]
    N128["L275 Assign parsed_df.withColumn().withColumn().withColumn().withColumn().withColumn().groupBy().agg().select_ parsed_df.withColumn().withColumn().wit"]
    N129["L284 Expr summary_df.cache"]
    N130["L286 Expr print"]
    N131["L294 Expr print"]
    N132["L297 Expr summary_df.write.format().mode().option().option().save_ summary_df.write.format().mode().option().option_ summary_df.write.format().mode()."]
    N133["L304 Expr print"]
    N134["L307 Exception handler"]
    N135["L309 Expr print"]
    N136["L310 Expr spark.stop"]
    N137["L311 Expr sys.exit"]
    N138["L317 Try"]
    N139["L320 Assign "]
    N140["L329 Assign read_oracle"]
    N141["L330 Assign check_df.collect"]
    N142["L332 If condition (see source)"]
    N143["L339 Expr print"]
    N144["L341 Assign "]
    N145["L350 Expr print"]
    N146["L352 Expr update_oracle"]
    N147["L354 Expr print"]
    N148["L332 orelse"]
    N149["L363 Expr print"]
    N150["L365 Assign spark.createDataFrame"]
    N151["L368 Expr write_oracle"]
    N152["L370 Expr summary_df.printSchema"]
    N153["L371 Expr parsed_df.printSchema"]
    N154["L374 Expr print"]
    N155["L376 Exception handler"]
    N156["L378 Expr print"]
    N157["L379 Expr spark.stop"]
    N158["L380 Expr sys.exit"]
    N159["L384 Exception handler"]
    N160["L386 Expr print"]
    N161["L387 Expr spark.stop"]
    N162["L388 Expr sys.exit"]
    N163["L389 Expr print"]
    N164["L390 Expr print"]
    N165["L391 Expr print"]
    N166["L393 Exception handler"]
    N167["L395 Expr print"]
    N168["L396 Expr print"]
    N169["L397 Assign spark.createDataFrame"]
    N170["L398 Expr write_oracle"]
    N171["L63 finalbody"]
    N172["L407 Try"]
    N173["L408 Expr print"]
    N174["L409 Expr spark.stop"]
    N175["L410 Expr print"]
    N176["L411 Exception handler"]
    N177["L412 Pass"]
    N178["L400 Exception handler"]
    N179["L401 Assign str"]
    N180["L402 Expr print"]
    N181["L403 Raise"]
    N182["L415 If condition (see source)"]
    N183["L416 Expr main"]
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
    N19 --> N20
    N19 --> N21
    N19 --> N22
    N19 --> N23
    N0 --> N24
    N24 --> N25
    N24 --> N26
    N24 --> N27
    N0 --> N28
    N28 --> N29
    N29 --> N30
    N29 --> N31
    N29 --> N32
    N29 --> N33
    N29 --> N34
    N29 --> N35
    N29 --> N36
    N29 --> N37
    N29 --> N38
    N29 --> N39
    N29 --> N40
    N29 --> N41
    N29 --> N42
    N29 --> N43
    N29 --> N44
    N29 --> N45
    N29 --> N46
    N29 --> N47
    N29 --> N48
    N29 --> N49
    N29 --> N50
    N29 --> N51
    N51 --> N52
    N51 --> N53
    N29 --> N54
    N54 --> N55
    N29 --> N56
    N29 --> N57
    N29 --> N58
    N29 --> N59
    N59 --> N60
    N59 --> N61
    N59 --> N62
    N29 --> N63
    N63 --> N64
    N63 --> N65
    N29 --> N66
    N29 --> N67
    N29 --> N68
    N29 --> N69
    N29 --> N70
    N29 --> N71
    N29 --> N72
    N29 --> N73
    N29 --> N74
    N29 --> N75
    N29 --> N76
    N29 --> N77
    N77 --> N78
    N77 --> N79
    N29 --> N80
    N29 --> N81
    N81 --> N82
    N81 --> N83
    N81 --> N84
    N81 --> N85
    N81 --> N86
    N81 --> N87
    N81 --> N88
    N81 --> N89
    N81 --> N90
    N81 --> N91
    N81 --> N92
    N81 --> N93
    N81 --> N94
    N81 --> N95
    N81 --> N96
    N81 --> N97
    N81 --> N98
    N81 --> N99
    N99 --> N100
    N99 --> N101
    N99 --> N102
    N99 --> N103
    N103 --> N104
    N103 --> N105
    N103 --> N106
    N103 --> N107
    N99 --> N108
    N108 --> N109
    N81 --> N110
    N110 --> N111
    N111 --> N112
    N111 --> N113
    N111 --> N114
    N111 --> N115
    N111 --> N116
    N111 --> N117
    N111 --> N118
    N111 --> N119
    N111 --> N120
    N111 --> N121
    N111 --> N122
    N111 --> N123
    N111 --> N124
    N111 --> N125
    N125 --> N126
    N125 --> N127
    N125 --> N128
    N125 --> N129
    N125 --> N130
    N125 --> N131
    N125 --> N132
    N125 --> N133
    N111 --> N134
    N134 --> N135
    N134 --> N136
    N134 --> N137
    N111 --> N138
    N138 --> N139
    N138 --> N140
    N138 --> N141
    N138 --> N142
    N142 --> N143
    N142 --> N144
    N142 --> N145
    N142 --> N146
    N142 --> N147
    N138 --> N148
    N148 --> N149
    N148 --> N150
    N148 --> N151
    N148 --> N152
    N148 --> N153
    N148 --> N154
    N111 --> N155
    N155 --> N156
    N155 --> N157
    N155 --> N158
    N111 --> N159
    N159 --> N160
    N159 --> N161
    N159 --> N162
    N111 --> N163
    N111 --> N164
    N111 --> N165
    N110 --> N166
    N166 --> N167
    N166 --> N168
    N166 --> N169
    N166 --> N170
    N28 --> N171
    N171 --> N172
    N172 --> N173
    N172 --> N174
    N172 --> N175
    N171 --> N176
    N176 --> N177
    N28 --> N178
    N178 --> N179
    N178 --> N180
    N178 --> N181
    N0 --> N182
    N182 --> N183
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
    P->>U: L35 read_oracle
    P->>U: L37 tracker_df.collect
    P->>U: L55 read_oracle
    P->>U: L56 tracker_df.collect
    P->>U: L64 print
    P->>U: L66 get_hdfs_base
    P->>U: L67 print
    P->>U: L68 create_spark_session
    P->>U: L70 get_etl_date
    P->>U: L73 today.strftime
    P->>U: L74 today.strftime
    P->>U: L75 today.strftime
    P->>U: L79 len
    P->>U: L80 get_process_run_id
    P->>U: L83 get_run_id
    P->>U: L85 print
    P->>U: L86 print
    P->>U: L87 print
    P->>U: L90 print
    P->>U: L91 print
    P->>U: L96 print
    P->>U: L97 get_last_processed_date
    P->>U: L98 print
    P->>U: L99 print
    P->>U: L102 print
    P->>U: L108 timedelta
    P->>U: L112 print
    P->>U: L113 print
    P->>U: L119 print
    P->>U: L124 print
    P->>U: L129 Exception
    P->>U: L133 print
    P->>U: L134 print
    P->>U: L139 java_import
    P->>U: L140 java_import
    P->>U: L141 spark._jsc.hadoopConfiguration
    P->>U: L141 spark._jvm.FileSystem.get
    P->>U: L144 from_date.strftime
    P->>U: L147 today.strftime
    P->>U: L150 datetime.strptime
    P->>U: L151 datetime.strptime
    P->>U: L155 current_date.strftime
    P->>U: L155 generated_dates.append
    P->>U: L156 timedelta
    P->>U: L157 print
    P->>U: L166 allpaths.append
    P->>U: L168 read_patterns
    P->>U: L170 print
    P->>U: L171 print
    P->>U: L177 datetime.strptime
    P->>U: L178 date_obj.strftime
    P->>U: L179 date_obj.strftime
    P->>U: L179 date_obj.strftime().upper
    P->>U: L180 date_obj.strftime
    P->>U: L181 date_obj.strftime
    P->>U: L181 date_obj.strftime().upper
    P->>U: L185 create_path_if_not_exists
    P->>U: L186 create_path_if_not_exists
    P->>U: L189 len
    P->>U: L202 read_oracle
    P->>U: L203 check_df.collect
    P->>U: L207 print
    P->>U: L208 spark.createDataFrame
    P->>U: L210 write_oracle
    P->>U: L211 print
    P->>U: L214 print
    P->>U: L222 print
    P->>U: L223 input_file_name
    P->>U: L223 regexp_replace
    P->>U: L223 spark.read.format
    P->>U: L223 spark.read.format().load
    P->>U: L223 spark.read.format().load().withColumn
    P->>U: L223 substring_index
    P->>U: L224 file_df.select
    P->>U: L224 file_df.select().first
    P->>U: L225 _.upper
    P->>U: L225 file_name.split
    P->>U: L226 datetime.strptime
    P->>U: L226 datetime.strptime().strftime
    P->>U: L227 file_name.split
    P->>U: L232 col
    P->>U: L232 split
    P->>U: L238 file_df.select
    P->>U: L239 concat
    P->>U: L239 concat().alias
    P->>U: L239 parts.getItem
    P->>U: L239 parts.getItem
    P->>U: L239 substring
    P->>U: L240 parts.getItem
    P->>U: L240 parts.getItem().alias
    P->>U: L241 parts.getItem
    P->>U: L241 parts.getItem().alias
    P->>U: L242 parts.getItem
    P->>U: L242 parts.getItem().alias
    P->>U: L243 parts.getItem
    P->>U: L243 parts.getItem().alias
    P->>U: L244 parts.getItem
    P->>U: L244 parts.getItem().alias
    P->>U: L245 parts.getItem
    P->>U: L245 parts.getItem().alias
    P->>U: L246 parts.getItem
    P->>U: L246 parts.getItem
    P->>U: L246 regexp_replace
    P->>U: L246 regexp_replace
    P->>U: L246 when
    P->>U: L246 when().otherwise
    P->>U: L246 when().otherwise().alias
    P->>U: L249 parsed_df.count
    P->>U: L250 print
    P->>U: L252 F.lit
    P->>U: L252 parsed_df.withColumn
    P->>U: L253 parsed_df.cache
    P->>U: L259 parsed_df.write.format
    P->>U: L259 parsed_df.write.format().mode
    P->>U: L259 parsed_df.write.format().mode().option
    P->>U: L259 parsed_df.write.format().mode().option().option
    P->>U: L259 parsed_df.write.format().mode().option().option().save
    P->>U: L265 print
    P->>U: L270 _.upper
    P->>U: L270 file_name.split
    P->>U: L271 datetime.strptime
    P->>U: L271 datetime.strptime().strftime
    P->>U: L272 file_name.split
    P->>U: L275 col
    P->>U: L275 parsed_df.withColumn
    P->>U: L275 parsed_df.withColumn().withColumn
    P->>U: L275 parsed_df.withColumn().withColumn().withColumn
    P->>U: L275 parsed_df.withColumn().withColumn().withColumn().withColumn
    P->>U: L275 parsed_df.withColumn().withColumn().withColumn().withColumn().withColumn
    P->>U: L275 parsed_df.withColumn().withColumn().withColumn().withColumn().withColumn().groupBy
    P->>U: L275 parsed_df.withColumn().withColumn().withColumn().withColumn().withColumn().groupBy().agg
    P->>U: L275 parsed_df.withColumn().withColumn().withColumn().withColumn().withColumn().groupBy().agg().select
    P->>U: L275 substring
    P->>U: L276 col
    P->>U: L276 substring
    P->>U: L277 lit
    P->>U: L278 F.lit
    P->>U: L279 col
    P->>U: L279 col().cast
    P->>U: L281 sum
    P->>U: L281 sum().alias
    P->>U: L284 summary_df.cache
    P->>U: L286 print
    P->>U: L294 print
    P->>U: L297 summary_df.write.format
    P->>U: L297 summary_df.write.format().mode
    P->>U: L297 summary_df.write.format().mode().option
    P->>U: L297 summary_df.write.format().mode().option().option
    P->>U: L297 summary_df.write.format().mode().option().option().save
    P->>U: L304 print
    P->>U: L309 print
    P->>U: L310 spark.stop
    P->>U: L311 sys.exit
    P->>U: L329 read_oracle
    P->>U: L330 check_df.collect
    P->>U: L339 print
    P->>U: L350 print
    P->>U: L352 update_oracle
    P->>U: L354 print
    P->>U: L363 print
    P->>U: L365 spark.createDataFrame
    P->>U: L368 write_oracle
    P->>U: L370 summary_df.printSchema
    P->>U: L371 parsed_df.printSchema
    P->>U: L374 print
    P->>U: L378 print
    P->>U: L379 spark.stop
    P->>U: L380 sys.exit
    P->>U: L386 print
    P->>U: L387 spark.stop
    P->>U: L388 sys.exit
    P->>U: L389 print
    P->>U: L390 print
    P->>U: L391 print
    P->>U: L395 print
    P->>U: L396 print
    P->>U: L397 spark.createDataFrame
    P->>U: L398 write_oracle
    P->>U: L401 str
    P->>U: L402 print
    P->>U: L408 print
    P->>U: L409 spark.stop
    P->>U: L410 print
    P->>U: L416 main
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
    N0["BGL_pipeline"]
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
    M0[src/Scripts/BGL_pipeline.py]
    M1[common/constants.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/pattern.py]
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
