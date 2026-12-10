# GL_BALANCE_AVERAGE

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/GL_BALANCE_AVERAGE.py"]
    N1["common/constants.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/log_etl_modified.py"]
    N7["common/processRun.py"]
    N8["common/properties.py"]
    N9["common/read_write_oracle.py"]
    N10["common/sql_deletion.py"]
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
    N4 --> N8
    N5 --> N4
    N5 --> N8
    N6 --> N8
    N6 --> N9
    N7 --> N8
    N9 --> N8
    N10 --> N8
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
    N9["L9 Import"]
    N10["L10 ImportFrom"]
    N11["L11 ImportFrom"]
    N12["L12 Import"]
    N13["L13 Import"]
    N14["L14 ImportFrom"]
    N15["L16 Import"]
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
    N27["L30 ImportFrom"]
    N28["L31 ImportFrom"]
    N29["L34 FunctionDef main"]
    N30["L35 Try"]
    N31["L36 Assign "]
    N32["L37 Assign timedelta"]
    N33["L39 Assign today.strftime"]
    N34["L40 Assign today.strftime"]
    N35["L41 Assign yesterday.strftime"]
    N36["L43 Assign datetime.strptime"]
    N37["L44 Assign datetime.strptime"]
    N38["L46 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N39["L47 Assign yesterday_date_obj.strftime().upper_ yesterday_date_obj.strftime"]
    N40["L49 Assign "]
    N41["L50 Expr create_path_if_not_exists"]
    N42["L52 Assign "]
    N43["L53 Assign get_etl_date"]
    N44["L54 Assign today_date.strftime"]
    N45["L55 Assign get_run_id"]
    N46["L57 Assign get_process_run_id_ len"]
    N47["L58 Expr log_etl"]
    N48["L60 Try"]
    N49["L61 Assign get_oracle_properties"]
    N50["L62 Assign "]
    N51["L63 Assign "]
    N52["L64 Assign "]
    N53["L65 Assign "]
    N54["L66 Assign spark._sc._gateway.jvm.java.sql.DriverManager.getConnection"]
    N55["L67 Assign "]
    N56["L70 Expr delete_table_data_by_query"]
    N57["L72 Exception handler"]
    N58["L73 Expr print"]
    N59["L74 Assign "]
    N60["L75 Expr print"]
    N61["L77 Exception handler"]
    N62["L78 Expr log_etl"]
    N63["L79 Expr print"]
    N64["L80 Expr spark.stop"]
    N65["L81 Expr sys.exit"]
    N66["L83 Try"]
    N67["L85 Assign today.strftime"]
    N68["L86 Expr log_etl"]
    N69["L87 Expr print"]
    N70["L88 Assign "]
    N71["L89 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N72["L90 Assign today_gl_df.select_ col().alias_ col"]
    N73["L91 Expr today_gl_df.show"]
    N74["L92 Assign today_gl_df.dropDuplicates"]
    N75["L93 Expr log_etl"]
    N76["L95 Exception handler"]
    N77["L96 Expr log_etl"]
    N78["L97 Expr print"]
    N79["L98 Expr print"]
    N80["L99 Expr log_etl"]
    N81["L100 Assign "]
    N82["L102 Try"]
    N83["L103 Assign read_oracle"]
    N84["L104 Assign today_gl_df.withColumn().select_ today_gl_df.withColumn_ concat_ col_ col_ col"]
    N85["L105 Assign today_gl_df.dropDuplicates"]
    N86["L106 Exception handler"]
    N87["L107 Expr print"]
    N88["L108 Expr log_etl"]
    N89["L110 Expr log_etl"]
    N90["L112 Try"]
    N91["L113 Expr print"]
    N92["L114 Expr log_etl"]
    N93["L115 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N94["L116 Expr yester_avg_gl.printSchema"]
    N95["L117 Assign yester_avg_gl.withColumn().select_ yester_avg_gl.withColumn_ concat_ col_ col_ col"]
    N96["L118 Assign yester_avg_gl.dropDuplicates"]
    N97["L119 Expr yester_avg_gl.show"]
    N98["L120 Expr log_etl"]
    N99["L121 Exception handler"]
    N100["L122 Expr log_etl"]
    N101["L123 Expr print"]
    N102["L124 Expr print"]
    N103["L125 Assign "]
    N104["L126 Try"]
    N105["L127 Expr log_etl"]
    N106["L128 Assign read_oracle"]
    N107["L129 Assign yester_avg_gl.withColumn().select_ yester_avg_gl.withColumn_ concat_ col_ col_ col"]
    N108["L130 Assign yester_avg_gl.dropDuplicates"]
    N109["L131 Expr log_etl"]
    N110["L132 Exception handler"]
    N111["L133 Expr log_etl"]
    N112["L134 Expr print"]
    N113["L136 Try"]
    N114["L137 Expr log_etl"]
    N115["L138 Expr yester_avg_gl.cache"]
    N116["L139 Expr today_gl_df.cache"]
    N117["L141 Assign today_gl_df.join"]
    N118["L143 Assign join_df.withColumn().withColumn().withColumn_ when().otherwise_ join_df.withColumn().withColumn_ col_ when().otherwise_ when_ join_df.with"]
    N119["L145 Assign join_df.withColumn().withColumn_ F.to_date_ join_df.withColumn_ F.lit_ col_ col_ col_ col"]
    N120["L149 Assign avg_bal_calc.withColumns().select_ col().cast_ col().cast_ avg_bal_calc.withColumns_ DecimalType_ DecimalType_ col_ col_ substring_ substr"]
    N121["L155 Expr final_df.dropDuplicates"]
    N122["L158 Try"]
    N123["L159 Assign "]
    N124["L164 Assign read_oracle"]
    N125["L165 Exception handler"]
    N126["L166 Expr print"]
    N127["L167 Expr spark.stop"]
    N128["L168 Expr sys.exit"]
    N129["L170 Assign final_df.join().select().withColumn().withColumn_ round().cast_ final_df.join().select().withColumn_ DecimalType_ when().otherwise_ round_"]
    N130["L198 Assign df_converted.select"]
    N131["L207 Expr balance_df.cache"]
    N132["L208 Expr balance_df.printSchema"]
    N133["L209 Expr balance_df.show"]
    N134["L211 Try"]
    N135["L212 Expr log_etl"]
    N136["L213 Expr print"]
    N137["L214 Expr write_oracle"]
    N138["L215 Expr log_etl"]
    N139["L216 Exception handler"]
    N140["L217 Expr log_etl"]
    N141["L218 Expr print"]
    N142["L225 Try"]
    N143["L226 Expr print"]
    N144["L227 Expr log_etl"]
    N145["L228 Expr balance_df.write.format().mode().option().option().save_ balance_df.write.format().mode().option().option_ balance_df.write.format().mode()."]
    N146["L229 Expr log_etl"]
    N147["L231 Exception handler"]
    N148["L232 Expr log_etl"]
    N149["L233 Expr print"]
    N150["L234 Expr balance_df.show"]
    N151["L235 Expr print_ today_gl_df.count_ balance_df.count"]
    N152["L237 Expr log_etl"]
    N153["L238 Expr log_etl"]
    N154["L239 Exception handler"]
    N155["L240 Expr log_etl"]
    N156["L241 Expr log_etl"]
    N157["L242 Expr print"]
    N158["L246 If condition (see source)"]
    N159["L248 Assign get_hdfs_base"]
    N160["L250 Assign create_spark_session"]
    N161["L251 Assign get_etl_date"]
    N162["L252 Assign today.strftime"]
    N163["L253 Assign "]
    N164["L255 Assign "]
    N165["L259 Assign datetime.strptime"]
    N166["L260 Assign datetime.strptime"]
    N167["L262 Assign "]
    N168["L264 Assign "]
    N169["L266 While condition (see source)"]
    N170["L267 Expr generated_dates.append"]
    N171["L268 AugAssign"]
    N172["L270 Expr print"]
    N173["L272 Try"]
    N174["L273 For"]
    N175["L274 Expr main"]
    N176["L275 Expr spark.stop"]
    N177["L276 Expr sys.exit"]
    N178["L277 Exception handler"]
    N179["L278 Expr print"]
    N180["L279 Expr spark.stop"]
    N181["L280 Expr sys.exit"]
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
    N29 --> N30
    N30 --> N31
    N30 --> N32
    N30 --> N33
    N30 --> N34
    N30 --> N35
    N30 --> N36
    N30 --> N37
    N30 --> N38
    N30 --> N39
    N30 --> N40
    N30 --> N41
    N30 --> N42
    N30 --> N43
    N30 --> N44
    N30 --> N45
    N30 --> N46
    N30 --> N47
    N30 --> N48
    N48 --> N49
    N48 --> N50
    N48 --> N51
    N48 --> N52
    N48 --> N53
    N48 --> N54
    N48 --> N55
    N48 --> N56
    N30 --> N57
    N57 --> N58
    N57 --> N59
    N57 --> N60
    N29 --> N61
    N61 --> N62
    N61 --> N63
    N61 --> N64
    N61 --> N65
    N29 --> N66
    N66 --> N67
    N66 --> N68
    N66 --> N69
    N66 --> N70
    N66 --> N71
    N66 --> N72
    N66 --> N73
    N66 --> N74
    N66 --> N75
    N29 --> N76
    N76 --> N77
    N76 --> N78
    N76 --> N79
    N76 --> N80
    N76 --> N81
    N76 --> N82
    N82 --> N83
    N82 --> N84
    N82 --> N85
    N76 --> N86
    N86 --> N87
    N86 --> N88
    N76 --> N89
    N29 --> N90
    N90 --> N91
    N90 --> N92
    N90 --> N93
    N90 --> N94
    N90 --> N95
    N90 --> N96
    N90 --> N97
    N90 --> N98
    N29 --> N99
    N99 --> N100
    N99 --> N101
    N99 --> N102
    N99 --> N103
    N99 --> N104
    N104 --> N105
    N104 --> N106
    N104 --> N107
    N104 --> N108
    N104 --> N109
    N99 --> N110
    N110 --> N111
    N110 --> N112
    N29 --> N113
    N113 --> N114
    N113 --> N115
    N113 --> N116
    N113 --> N117
    N113 --> N118
    N113 --> N119
    N113 --> N120
    N113 --> N121
    N113 --> N122
    N122 --> N123
    N122 --> N124
    N113 --> N125
    N125 --> N126
    N125 --> N127
    N125 --> N128
    N113 --> N129
    N113 --> N130
    N113 --> N131
    N113 --> N132
    N113 --> N133
    N113 --> N134
    N134 --> N135
    N134 --> N136
    N134 --> N137
    N134 --> N138
    N113 --> N139
    N139 --> N140
    N139 --> N141
    N113 --> N142
    N142 --> N143
    N142 --> N144
    N142 --> N145
    N142 --> N146
    N113 --> N147
    N147 --> N148
    N147 --> N149
    N113 --> N150
    N113 --> N151
    N113 --> N152
    N113 --> N153
    N29 --> N154
    N154 --> N155
    N154 --> N156
    N154 --> N157
    N0 --> N158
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
    N169 --> N170
    N169 --> N171
    N158 --> N172
    N158 --> N173
    N173 --> N174
    N174 --> N175
    N173 --> N176
    N173 --> N177
    N158 --> N178
    N178 --> N179
    N178 --> N180
    N178 --> N181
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
    P->>U: L37 timedelta
    P->>U: L39 today.strftime
    P->>U: L40 today.strftime
    P->>U: L41 yesterday.strftime
    P->>U: L43 datetime.strptime
    P->>U: L44 datetime.strptime
    P->>U: L46 date_obj.strftime
    P->>U: L46 date_obj.strftime().upper
    P->>U: L47 yesterday_date_obj.strftime
    P->>U: L47 yesterday_date_obj.strftime().upper
    P->>U: L50 create_path_if_not_exists
    P->>U: L53 get_etl_date
    P->>U: L54 today_date.strftime
    P->>U: L55 get_run_id
    P->>U: L57 get_process_run_id
    P->>U: L57 len
    P->>U: L58 log_etl
    P->>U: L61 get_oracle_properties
    P->>U: L66 spark._sc._gateway.jvm.java.sql.DriverManager.getConnection
    P->>U: L70 delete_table_data_by_query
    P->>U: L73 print
    P->>U: L75 print
    P->>U: L78 log_etl
    P->>U: L79 print
    P->>U: L80 spark.stop
    P->>U: L81 sys.exit
    P->>U: L85 today.strftime
    P->>U: L86 log_etl
    P->>U: L87 print
    P->>U: L89 col
    P->>U: L89 spark.read.format
    P->>U: L89 spark.read.format().load
    P->>U: L89 spark.read.format().load().filter
    P->>U: L90 col
    P->>U: L90 col().alias
    P->>U: L90 today_gl_df.select
    P->>U: L91 today_gl_df.show
    P->>U: L92 today_gl_df.dropDuplicates
    P->>U: L93 log_etl
    P->>U: L96 log_etl
    P->>U: L97 print
    P->>U: L98 print
    P->>U: L99 log_etl
    P->>U: L103 read_oracle
    P->>U: L104 col
    P->>U: L104 col
    P->>U: L104 col
    P->>U: L104 concat
    P->>U: L104 today_gl_df.withColumn
    P->>U: L104 today_gl_df.withColumn().select
    P->>U: L105 today_gl_df.dropDuplicates
    P->>U: L107 print
    P->>U: L108 log_etl
    P->>U: L110 log_etl
    P->>U: L113 print
    P->>U: L114 log_etl
    P->>U: L115 col
    P->>U: L115 spark.read.format
    P->>U: L115 spark.read.format().load
    P->>U: L115 spark.read.format().load().filter
    P->>U: L116 yester_avg_gl.printSchema
    P->>U: L117 col
    P->>U: L117 col
    P->>U: L117 col
    P->>U: L117 concat
    P->>U: L117 yester_avg_gl.withColumn
    P->>U: L117 yester_avg_gl.withColumn().select
    P->>U: L118 yester_avg_gl.dropDuplicates
    P->>U: L119 yester_avg_gl.show
    P->>U: L120 log_etl
    P->>U: L122 log_etl
    P->>U: L123 print
    P->>U: L124 print
    P->>U: L127 log_etl
    P->>U: L128 read_oracle
    P->>U: L129 col
    P->>U: L129 col
    P->>U: L129 col
    P->>U: L129 concat
    P->>U: L129 yester_avg_gl.withColumn
    P->>U: L129 yester_avg_gl.withColumn().select
    P->>U: L130 yester_avg_gl.dropDuplicates
    P->>U: L131 log_etl
    P->>U: L133 log_etl
    P->>U: L134 print
    P->>U: L137 log_etl
    P->>U: L138 yester_avg_gl.cache
    P->>U: L139 today_gl_df.cache
    P->>U: L141 today_gl_df.join
    P->>U: L143 col
    P->>U: L143 col
    P->>U: L143 col
    P->>U: L143 col
    P->>U: L143 col
    P->>U: L143 col
    P->>U: L143 col().isNull
    P->>U: L143 col().isNull
    P->>U: L143 col().isNull
    P->>U: L143 join_df.withColumn
    P->>U: L143 join_df.withColumn().withColumn
    P->>U: L143 join_df.withColumn().withColumn().withColumn
    P->>U: L143 lit
    P->>U: L143 lit
    P->>U: L143 lit
    P->>U: L143 when
    P->>U: L143 when
    P->>U: L143 when
    P->>U: L143 when().otherwise
    P->>U: L143 when().otherwise
    P->>U: L143 when().otherwise
    P->>U: L145 join_df.withColumn
    P->>U: L145 join_df.withColumn().withColumn
    P->>U: L146 F.lit
    P->>U: L146 F.to_date
    P->>U: L146 col
    P->>U: L146 col
    P->>U: L146 col
    P->>U: L146 col
    P->>U: L149 avg_bal_calc.withColumns
    P->>U: L149 avg_bal_calc.withColumns().select
    P->>U: L150 col
    P->>U: L150 substring
    P->>U: L151 col
    P->>U: L151 substring
    P->>U: L152 col
    P->>U: L152 substring
    P->>U: L153 DecimalType
    P->>U: L153 DecimalType
    P->>U: L153 col
    P->>U: L153 col
    P->>U: L153 col().cast
    P->>U: L153 col().cast
    P->>U: L155 final_df.dropDuplicates
    P->>U: L164 read_oracle
    P->>U: L166 print
    P->>U: L167 spark.stop
    P->>U: L168 sys.exit
    P->>U: L171 final_df.join
    P->>U: L171 final_df.join().select
    P->>U: L171 final_df.join().select().withColumn
    P->>U: L171 final_df.join().select().withColumn().withColumn
    P->>U: L173 broadcast
    P->>U: L178 col
    P->>U: L179 col
    P->>U: L180 col
    P->>U: L181 col
    P->>U: L182 col
    P->>U: L183 col
    P->>U: L184 col
    P->>U: L188 col
    P->>U: L188 lit
    P->>U: L188 when
    P->>U: L188 when().otherwise
    P->>U: L189 coalesce
    P->>U: L189 col
    P->>U: L189 lit
    P->>U: L193 DecimalType
    P->>U: L193 col
    P->>U: L193 col
    P->>U: L193 round
    P->>U: L193 round().cast
    P->>U: L198 df_converted.select
    P->>U: L207 balance_df.cache
    P->>U: L208 balance_df.printSchema
    P->>U: L209 balance_df.show
    P->>U: L212 log_etl
    P->>U: L213 print
    P->>U: L214 write_oracle
    P->>U: L215 log_etl
    P->>U: L217 log_etl
    P->>U: L218 print
    P->>U: L226 print
    P->>U: L227 log_etl
    P->>U: L228 balance_df.write.format
    P->>U: L228 balance_df.write.format().mode
    P->>U: L228 balance_df.write.format().mode().option
    P->>U: L228 balance_df.write.format().mode().option().option
    P->>U: L228 balance_df.write.format().mode().option().option().save
    P->>U: L229 log_etl
    P->>U: L232 log_etl
    P->>U: L233 print
    P->>U: L234 balance_df.show
    P->>U: L235 balance_df.count
    P->>U: L235 print
    P->>U: L235 today_gl_df.count
    P->>U: L237 log_etl
    P->>U: L238 log_etl
    P->>U: L240 log_etl
    P->>U: L241 log_etl
    P->>U: L242 print
    P->>U: L248 get_hdfs_base
    P->>U: L250 create_spark_session
    P->>U: L251 get_etl_date
    P->>U: L252 today.strftime
    P->>U: L259 datetime.strptime
    P->>U: L260 datetime.strptime
    P->>U: L267 generated_dates.append
    P->>U: L268 timedelta
    P->>U: L270 print
    P->>U: L274 main
    P->>U: L275 spark.stop
    P->>U: L276 sys.exit
    P->>U: L278 print
    P->>U: L279 spark.stop
    P->>U: L280 sys.exit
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
    N0["GL_BALANCE_AVERAGE"]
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
    M0[src/Scripts/GL_BALANCE_AVERAGE.py]
    M1[common/constants.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/log_etl_modified.py]
    M7[common/processRun.py]
    M8[common/properties.py]
    M9[common/read_write_oracle.py]
    M10[common/sql_deletion.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
