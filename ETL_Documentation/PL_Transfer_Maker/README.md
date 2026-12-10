# PL_Transfer_Maker

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/PL_Transfer_Maker.py"]
    N1["common/check_monthend.py"]
    N2["common/constants.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/log_etl_modified.py"]
    N7["common/logger.py"]
    N8["common/pattern.py"]
    N9["common/Precheck.py"]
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
    N1 --> N3
    N1 --> N4
    N1 --> N5
    N1 --> N10
    N4 --> N11
    N5 --> N4
    N5 --> N11
    N6 --> N11
    N6 --> N12
    N9 --> N3
    N9 --> N4
    N9 --> N5
    N9 --> N7
    N9 --> N10
    N9 --> N11
    N10 --> N11
    N12 --> N11
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L2 Import"]
    N2["L3 ImportFrom"]
    N3["L4 Import"]
    N4["L5 ImportFrom"]
    N5["L6 ImportFrom"]
    N6["L7 ImportFrom"]
    N7["L8 ImportFrom"]
    N8["L9 Import"]
    N9["L10 ImportFrom"]
    N10["L11 Import"]
    N11["L12 Import"]
    N12["L13 ImportFrom"]
    N13["L14 Import"]
    N14["L16 ImportFrom"]
    N15["L17 ImportFrom"]
    N16["L18 ImportFrom"]
    N17["L19 ImportFrom"]
    N18["L20 ImportFrom"]
    N19["L21 ImportFrom"]
    N20["L22 ImportFrom"]
    N21["L23 ImportFrom"]
    N22["L24 ImportFrom"]
    N23["L25 ImportFrom"]
    N24["L26 ImportFrom"]
    N25["L27 ImportFrom"]
    N26["L28 ImportFrom"]
    N27["L29 ImportFrom"]
    N28["L30 ImportFrom"]
    N29["L31 ImportFrom"]
    N30["L32 ImportFrom"]
    N31["L33 ImportFrom"]
    N32["L37 FunctionDef transfer"]
    N33["L38 Assign df_without_circle.select().select_ df_without_circle.select_ F.explode().alias_ F.explode_ F.array_ F.struct_ F.struct_ F.struct_ F.struct_"]
    N34["L86 Return "]
    N35["L88 FunctionDef main"]
    N36["L89 Try"]
    N37["L90 Assign get_hdfs_base"]
    N38["L91 Assign create_spark_session"]
    N39["L94 Assign get_etl_date"]
    N40["L95 Assign timedelta"]
    N41["L97 Assign today.strftime"]
    N42["L98 Assign "]
    N43["L99 Assign get_process_run_id_ len"]
    N44["L100 Assign get_run_id"]
    N45["L101 Assign "]
    N46["L102 Assign yesterday.strftime"]
    N47["L103 Assign today.strftime"]
    N48["L105 Assign setup_logger"]
    N49["L107 Expr logger.info"]
    N50["L108 Expr logger.info"]
    N51["L109 Expr log_etl"]
    N52["L110 Expr logger.info"]
    N53["L113 Assign paths_for_read"]
    N54["L115 Assign "]
    N55["L116 Assign "]
    N56["L117 Assign "]
    N57["L118 Assign "]
    N58["L119 Assign "]
    N59["L123 Assign get_oracle_properties"]
    N60["L124 Expr logger.info"]
    N61["L126 Assign "]
    N62["L127 Assign "]
    N63["L128 Assign "]
    N64["L129 Assign "]
    N65["L130 Assign "]
    N66["L134 Assign tables_to_read"]
    N67["L135 Assign "]
    N68["L136 Assign "]
    N69["L137 Assign "]
    N70["L138 Assign "]
    N71["L139 Assign "]
    N72["L140 Assign "]
    N73["L141 Assign "]
    N74["L144 Assign "]
    N75["L145 Try"]
    N76["L146 Assign "]
    N77["L147 Assign read_oracle"]
    N78["L149 Assign df_batch_id.collect"]
    N79["L150 Assign int"]
    N80["L151 Exception handler"]
    N81["L152 Expr spark.stop"]
    N82["L153 Expr sys.exit"]
    N83["L156 Assign "]
    N84["L157 Try"]
    N85["L158 Assign "]
    N86["L159 Assign read_oracle"]
    N87["L161 Assign df_journal_id.collect"]
    N88["L162 Assign int"]
    N89["L163 Exception handler"]
    N90["L164 Expr logger.error"]
    N91["L165 Expr spark.stop"]
    N92["L166 Expr sys.exit"]
    N93["L168 Assign "]
    N94["L169 Try"]
    N95["L170 Expr log_etl"]
    N96["L171 Expr log_etl"]
    N97["L172 Assign "]
    N98["L178 Assign read_oracle"]
    N99["L179 Expr logger.info"]
    N100["L180 Assign "]
    N101["L182 Exception handler"]
    N102["L183 Try"]
    N103["L184 Expr log_etl"]
    N104["L185 Assign spark.read.format().load().filter_ col_ spark.read.format().load_ spark.read.format"]
    N105["L186 Assign df_gl.select().collect_ df_gl.select_ max"]
    N106["L189 Assign df_gl.filter().select_ col_ col().alias_ col_ df_gl.filter_ col_ substring().isin_ col_ substring_ col"]
    N107["L198 Assign df_gl.select_ col().cast().alias_ col_ col().cast_ col"]
    N108["L199 Expr logger.info"]
    N109["L200 Assign "]
    N110["L202 Exception handler"]
    N111["L203 Expr log_etl"]
    N112["L204 Assign spark.createDataFrame"]
    N113["L205 Expr logger.info"]
    N114["L206 Expr spark.stop"]
    N115["L207 Expr sys.exit"]
    N116["L211 Assign df_gl.withColumn().withColumn().withColumn_ F.substring_ df_gl.withColumn().withColumn_ F.col_ F.substring_ df_gl.withColumn_ F.col_ F.sub"]
    N117["L218 Try"]
    N118["L219 Assign "]
    N119["L220 Assign read_oracle"]
    N120["L221 Exception handler"]
    N121["L222 Expr print"]
    N122["L223 Expr spark.stop"]
    N123["L224 Expr sys.exit"]
    N124["L226 Assign df_gl_balance_final.join_ F.broadcast"]
    N125["L232 Assign df_with_all_branches.groupBy().agg().select().drop_ df_with_all_branches.groupBy().agg().select_ df_with_all_branches.groupBy().agg_ F.sum"]
    N126["L236 Assign df_with_all_PL.select().withColumn_ F.to_date_ df_with_all_PL.select_ F.lit_ col().alias_ col().alias_ col_ col"]
    N127["L240 Try"]
    N128["L241 Expr log_etl"]
    N129["L242 Assign "]
    N130["L244 Assign read_oracle"]
    N131["L245 Expr log_etl"]
    N132["L246 Exception handler"]
    N133["L247 Expr log_etl"]
    N134["L249 Expr print"]
    N135["L250 Expr spark.stop"]
    N136["L251 Expr sys.exit"]
    N137["L254 Assign df_gl_balance_final.join().filter_ col().isNotNull_ df_gl_balance_final.join_ F.broadcast_ col"]
    N138["L260 Assign df_with_circle.groupBy().agg().select().drop_ df_with_circle.groupBy().agg().select_ df_with_circle.groupBy().agg_ F.sum().alias_ df_with_"]
    N139["L264 Assign df_with_circle.withColumn().withColumn().withColumn_ F.to_date_ df_with_circle.withColumn().withColumn_ F.lit_ F.lit_ df_with_circle.withC"]
    N140["L272 Assign df_with_circle.select().withColumn_ F.lit_ df_with_circle.select"]
    N141["L274 Try"]
    N142["L275 Assign "]
    N143["L280 Assign read_oracle"]
    N144["L281 Exception handler"]
    N145["L282 Expr print"]
    N146["L283 Expr spark.stop"]
    N147["L284 Expr sys.exit"]
    N148["L286 Expr df_gl_balance_final.cache"]
    N149["L287 Assign df_gl_balance_final.join().filter_ col().isNotNull_ df_gl_balance_final.join_ F.broadcast_ col"]
    N150["L294 Assign df_without_circle.groupBy().agg().select_ df_without_circle.groupBy().agg_ F.sum().alias_ df_without_circle.groupBy_ F.sum_ F.col"]
    N151["L299 Assign transfer"]
    N152["L301 Assign res.withColumn().withColumn().withColumn().withColumn_ concat_ res.withColumn().withColumn().withColumn_ F.lit_ col_ lit_ res.withColumn()"]
    N153["L308 Try"]
    N154["L309 Expr log_etl"]
    N155["L310 Expr overwrite_oracle"]
    N156["L311 If condition (see source)"]
    N157["L312 Expr print"]
    N158["L313 Expr log_etl"]
    N159["L311 orelse"]
    N160["L315 Expr print"]
    N161["L316 Expr log_etl"]
    N162["L317 Expr log_etl"]
    N163["L318 Exception handler"]
    N164["L319 Expr print"]
    N165["L320 Expr log_etl"]
    N166["L321 Expr spark.stop"]
    N167["L322 Expr sys.exit"]
    N168["L324 Assign res.select().withColumn_ F.lit_ res.select_ col().alias_ _.alias_ col_ F.col_ F.col"]
    N169["L325 Assign transaction_balance.groupBy().agg().select().withColumn_ col_ transaction_balance.groupBy().agg().select_ transaction_balance.groupBy().ag"]
    N170["L330 Try"]
    N171["L331 Expr log_etl"]
    N172["L332 Expr overwrite_oracle"]
    N173["L333 Expr log_etl"]
    N174["L334 Exception handler"]
    N175["L335 Expr print"]
    N176["L336 Expr log_etl"]
    N177["L337 Expr spark.stop"]
    N178["L338 Expr sys.exit"]
    N179["L340 Try"]
    N180["L342 Assign "]
    N181["L345 Assign read_oracle"]
    N182["L346 Exception handler"]
    N183["L347 Expr print"]
    N184["L348 Expr spark.stop"]
    N185["L349 Expr sys.exit"]
    N186["L358 Try"]
    N187["L359 Expr log_etl"]
    N188["L360 Expr overwrite_oracle"]
    N189["L361 Expr log_etl"]
    N190["L362 Expr log_etl"]
    N191["L363 Exception handler"]
    N192["L364 Expr print"]
    N193["L365 Expr log_etl"]
    N194["L366 Expr spark.stop"]
    N195["L367 Expr sys.exit"]
    N196["L368 Exception handler"]
    N197["L369 Expr print"]
    N198["L370 Expr log_etl"]
    N199["L371 Expr spark.stop"]
    N200["L372 Expr sys.exit"]
    N201["L375 If condition (see source)"]
    N202["L377 Expr main"]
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
    N32 --> N34
    N0 --> N35
    N35 --> N36
    N36 --> N37
    N36 --> N38
    N36 --> N39
    N36 --> N40
    N36 --> N41
    N36 --> N42
    N36 --> N43
    N36 --> N44
    N36 --> N45
    N36 --> N46
    N36 --> N47
    N36 --> N48
    N36 --> N49
    N36 --> N50
    N36 --> N51
    N36 --> N52
    N36 --> N53
    N36 --> N54
    N36 --> N55
    N36 --> N56
    N36 --> N57
    N36 --> N58
    N36 --> N59
    N36 --> N60
    N36 --> N61
    N36 --> N62
    N36 --> N63
    N36 --> N64
    N36 --> N65
    N36 --> N66
    N36 --> N67
    N36 --> N68
    N36 --> N69
    N36 --> N70
    N36 --> N71
    N36 --> N72
    N36 --> N73
    N36 --> N74
    N36 --> N75
    N75 --> N76
    N75 --> N77
    N75 --> N78
    N75 --> N79
    N36 --> N80
    N80 --> N81
    N80 --> N82
    N36 --> N83
    N36 --> N84
    N84 --> N85
    N84 --> N86
    N84 --> N87
    N84 --> N88
    N36 --> N89
    N89 --> N90
    N89 --> N91
    N89 --> N92
    N36 --> N93
    N36 --> N94
    N94 --> N95
    N94 --> N96
    N94 --> N97
    N94 --> N98
    N94 --> N99
    N94 --> N100
    N36 --> N101
    N101 --> N102
    N102 --> N103
    N102 --> N104
    N102 --> N105
    N102 --> N106
    N102 --> N107
    N102 --> N108
    N102 --> N109
    N101 --> N110
    N110 --> N111
    N110 --> N112
    N110 --> N113
    N110 --> N114
    N110 --> N115
    N36 --> N116
    N36 --> N117
    N117 --> N118
    N117 --> N119
    N36 --> N120
    N120 --> N121
    N120 --> N122
    N120 --> N123
    N36 --> N124
    N36 --> N125
    N36 --> N126
    N36 --> N127
    N127 --> N128
    N127 --> N129
    N127 --> N130
    N127 --> N131
    N36 --> N132
    N132 --> N133
    N132 --> N134
    N132 --> N135
    N132 --> N136
    N36 --> N137
    N36 --> N138
    N36 --> N139
    N36 --> N140
    N36 --> N141
    N141 --> N142
    N141 --> N143
    N36 --> N144
    N144 --> N145
    N144 --> N146
    N144 --> N147
    N36 --> N148
    N36 --> N149
    N36 --> N150
    N36 --> N151
    N36 --> N152
    N36 --> N153
    N153 --> N154
    N153 --> N155
    N153 --> N156
    N156 --> N157
    N156 --> N158
    N153 --> N159
    N159 --> N160
    N159 --> N161
    N153 --> N162
    N36 --> N163
    N163 --> N164
    N163 --> N165
    N163 --> N166
    N163 --> N167
    N36 --> N168
    N36 --> N169
    N36 --> N170
    N170 --> N171
    N170 --> N172
    N170 --> N173
    N36 --> N174
    N174 --> N175
    N174 --> N176
    N174 --> N177
    N174 --> N178
    N36 --> N179
    N179 --> N180
    N179 --> N181
    N36 --> N182
    N182 --> N183
    N182 --> N184
    N182 --> N185
    N36 --> N186
    N186 --> N187
    N186 --> N188
    N186 --> N189
    N186 --> N190
    N36 --> N191
    N191 --> N192
    N191 --> N193
    N36 --> N194
    N36 --> N195
    N35 --> N196
    N196 --> N197
    N196 --> N198
    N196 --> N199
    N196 --> N200
    N0 --> N201
    N201 --> N202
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
    P->>U: L38 df_without_circle.select
    P->>U: L38 df_without_circle.select().select
    P->>U: L39 F.array
    P->>U: L39 F.explode
    P->>U: L39 F.explode().alias
    P->>U: L40 F.struct
    P->>U: L41 F.col
    P->>U: L41 F.col().alias
    P->>U: L42 F.lit
    P->>U: L42 F.lit().alias
    P->>U: L44 F.lit
    P->>U: L44 F.lit().alias
    P->>U: L45 F.col
    P->>U: L46 F.lit
    P->>U: L46 F.lit().alias
    P->>U: L47 F.lit
    P->>U: L47 F.lit().alias
    P->>U: L48 _.alias
    P->>U: L48 F.col
    P->>U: L48 F.least
    P->>U: L48 F.lit
    P->>U: L49 _.alias
    P->>U: L49 F.col
    P->>U: L49 F.greatest
    P->>U: L49 F.lit
    P->>U: L51 F.struct
    P->>U: L52 F.col
    P->>U: L52 F.col().alias
    P->>U: L53 F.lit
    P->>U: L53 F.lit().alias
    P->>U: L56 F.lit
    P->>U: L56 F.lit().alias
    P->>U: L57 F.col
    P->>U: L58 F.lit
    P->>U: L58 F.lit().alias
    P->>U: L59 F.lit
    P->>U: L59 F.lit().alias
    P->>U: L60 F.col
    P->>U: L60 F.greatest
    P->>U: L60 F.greatest().alias
    P->>U: L60 F.lit
    P->>U: L61 F.col
    P->>U: L61 F.least
    P->>U: L61 F.least().alias
    P->>U: L61 F.lit
    P->>U: L63 F.struct
    P->>U: L64 F.col
    P->>U: L64 F.col().alias
    P->>U: L65 F.lit
    P->>U: L65 F.lit().alias
    P->>U: L68 F.lit
    P->>U: L68 F.lit().alias
    P->>U: L69 F.col
    P->>U: L69 F.col().alias
    P->>U: L70 F.lit
    P->>U: L70 F.lit().alias
    P->>U: L71 F.lit
    P->>U: L71 F.lit().alias
    P->>U: L72 _.alias
    P->>U: L72 F.col
    P->>U: L72 F.least
    P->>U: L72 F.lit
    P->>U: L73 _.alias
    P->>U: L73 F.col
    P->>U: L73 F.greatest
    P->>U: L73 F.lit
    P->>U: L75 F.struct
    P->>U: L76 F.col
    P->>U: L76 F.col().alias
    P->>U: L77 F.lit
    P->>U: L77 F.lit().alias
    P->>U: L79 F.lit
    P->>U: L79 F.lit().alias
    P->>U: L80 F.col
    P->>U: L80 F.col().alias
    P->>U: L81 F.lit
    P->>U: L81 F.lit().alias
    P->>U: L82 F.lit
    P->>U: L82 F.lit().alias
    P->>U: L83 F.col
    P->>U: L83 F.greatest
    P->>U: L83 F.greatest().alias
    P->>U: L83 F.lit
    P->>U: L84 F.col
    P->>U: L84 F.least
    P->>U: L84 F.least().alias
    P->>U: L84 F.lit
    P->>U: L90 get_hdfs_base
    P->>U: L91 create_spark_session
    P->>U: L94 get_etl_date
    P->>U: L95 timedelta
    P->>U: L97 today.strftime
    P->>U: L99 get_process_run_id
    P->>U: L99 len
    P->>U: L100 get_run_id
    P->>U: L102 yesterday.strftime
    P->>U: L103 today.strftime
    P->>U: L105 setup_logger
    P->>U: L107 logger.info
    P->>U: L108 logger.info
    P->>U: L109 log_etl
    P->>U: L110 logger.info
    P->>U: L113 paths_for_read
    P->>U: L123 get_oracle_properties
    P->>U: L124 logger.info
    P->>U: L134 tables_to_read
    P->>U: L147 read_oracle
    P->>U: L149 df_batch_id.collect
    P->>U: L150 int
    P->>U: L152 spark.stop
    P->>U: L153 sys.exit
    P->>U: L159 read_oracle
    P->>U: L161 df_journal_id.collect
    P->>U: L162 int
    P->>U: L164 logger.error
    P->>U: L165 spark.stop
    P->>U: L166 sys.exit
    P->>U: L170 log_etl
    P->>U: L171 log_etl
    P->>U: L178 read_oracle
    P->>U: L179 logger.info
    P->>U: L184 log_etl
    P->>U: L185 col
    P->>U: L185 spark.read.format
    P->>U: L185 spark.read.format().load
    P->>U: L185 spark.read.format().load().filter
    P->>U: L186 df_gl.select
    P->>U: L186 df_gl.select().collect
    P->>U: L186 max
    P->>U: L189 df_gl.filter
    P->>U: L189 df_gl.filter().select
    P->>U: L190 col
    P->>U: L191 col
    P->>U: L191 substring
    P->>U: L191 substring().isin
    P->>U: L193 col
    P->>U: L194 col
    P->>U: L194 col().alias
    P->>U: L195 col
    P->>U: L198 col
    P->>U: L198 col
    P->>U: L198 col().cast
    P->>U: L198 col().cast().alias
    P->>U: L198 df_gl.select
    P->>U: L199 logger.info
    P->>U: L203 log_etl
    P->>U: L204 spark.createDataFrame
    P->>U: L205 logger.info
    P->>U: L206 spark.stop
    P->>U: L207 sys.exit
    P->>U: L212 df_gl.withColumn
    P->>U: L212 df_gl.withColumn().withColumn
    P->>U: L212 df_gl.withColumn().withColumn().withColumn
    P->>U: L213 F.col
    P->>U: L213 F.substring
    P->>U: L214 F.col
    P->>U: L214 F.substring
    P->>U: L215 F.col
    P->>U: L215 F.substring
    P->>U: L220 read_oracle
    P->>U: L222 print
    P->>U: L223 spark.stop
    P->>U: L224 sys.exit
    P->>U: L226 df_gl_balance_final.join
    P->>U: L227 F.broadcast
    P->>U: L232 df_with_all_branches.groupBy
    P->>U: L232 df_with_all_branches.groupBy().agg
    P->>U: L232 df_with_all_branches.groupBy().agg().select
    P->>U: L232 df_with_all_branches.groupBy().agg().select().drop
    P->>U: L233 F.col
    P->>U: L233 F.sum
    P->>U: L233 F.sum().alias
    P->>U: L236 col
    P->>U: L236 col
    P->>U: L236 col().alias
    P->>U: L236 col().alias
    P->>U: L236 df_with_all_PL.select
    P->>U: L236 df_with_all_PL.select().withColumn
    P->>U: L237 F.lit
    P->>U: L237 F.to_date
    P->>U: L241 log_etl
    P->>U: L244 read_oracle
    P->>U: L245 log_etl
    P->>U: L247 log_etl
    P->>U: L249 print
    P->>U: L250 spark.stop
    P->>U: L251 sys.exit
    P->>U: L254 df_gl_balance_final.join
    P->>U: L254 df_gl_balance_final.join().filter
    P->>U: L255 F.broadcast
    P->>U: L258 col
    P->>U: L258 col().isNotNull
    P->>U: L260 df_with_circle.groupBy
    P->>U: L260 df_with_circle.groupBy().agg
    P->>U: L260 df_with_circle.groupBy().agg().select
    P->>U: L260 df_with_circle.groupBy().agg().select().drop
    P->>U: L261 F.col
    P->>U: L261 F.sum
    P->>U: L261 F.sum().alias
    P->>U: L264 df_with_circle.withColumn
    P->>U: L264 df_with_circle.withColumn().withColumn
    P->>U: L264 df_with_circle.withColumn().withColumn().withColumn
    P->>U: L265 F.lit
    P->>U: L266 F.lit
    P->>U: L268 F.lit
    P->>U: L268 F.to_date
    P->>U: L272 F.lit
    P->>U: L272 df_with_circle.select
    P->>U: L272 df_with_circle.select().withColumn
    P->>U: L280 read_oracle
    P->>U: L282 print
    P->>U: L283 spark.stop
    P->>U: L284 sys.exit
    P->>U: L286 df_gl_balance_final.cache
    P->>U: L287 df_gl_balance_final.join
    P->>U: L287 df_gl_balance_final.join().filter
    P->>U: L288 F.broadcast
    P->>U: L291 col
    P->>U: L291 col().isNotNull
    P->>U: L294 df_without_circle.groupBy
    P->>U: L294 df_without_circle.groupBy().agg
    P->>U: L294 df_without_circle.groupBy().agg().select
    P->>U: L295 F.col
    P->>U: L295 F.sum
    P->>U: L295 F.sum().alias
    P->>U: L299 transfer
    P->>U: L301 res.withColumn
    P->>U: L301 res.withColumn().withColumn
    P->>U: L301 res.withColumn().withColumn().withColumn
    P->>U: L301 res.withColumn().withColumn().withColumn().withColumn
    P->>U: L302 F.lit
    P->>U: L302 F.to_date
    P->>U: L303 F.lit
    P->>U: L303 col
    P->>U: L303 concat
    P->>U: L303 lit
    P->>U: L303 lit
    P->>U: L309 log_etl
    P->>U: L310 overwrite_oracle
    P->>U: L312 print
    P->>U: L313 log_etl
    P->>U: L315 print
    P->>U: L316 log_etl
    P->>U: L317 log_etl
    P->>U: L319 print
    P->>U: L320 log_etl
    P->>U: L321 spark.stop
    P->>U: L322 sys.exit
    P->>U: L324 _.alias
    P->>U: L324 F.col
    P->>U: L324 F.col
    P->>U: L324 F.lit
    P->>U: L324 col
    P->>U: L324 col().alias
    P->>U: L324 res.select
    P->>U: L324 res.select().withColumn
    P->>U: L325 transaction_balance.groupBy
    P->>U: L325 transaction_balance.groupBy().agg
    P->>U: L325 transaction_balance.groupBy().agg().select
    P->>U: L325 transaction_balance.groupBy().agg().select().withColumn
    P->>U: L326 F.col
    P->>U: L326 F.sum
    P->>U: L326 F.sum().alias
    P->>U: L327 F.first
    P->>U: L327 F.first().alias
    P->>U: L327 col
    P->>U: L328 col
    P->>U: L331 log_etl
    P->>U: L332 overwrite_oracle
    P->>U: L333 log_etl
    P->>U: L335 print
    P->>U: L336 log_etl
    P->>U: L337 spark.stop
    P->>U: L338 sys.exit
    P->>U: L345 read_oracle
    P->>U: L347 print
    P->>U: L348 spark.stop
    P->>U: L349 sys.exit
    P->>U: L359 log_etl
    P->>U: L360 overwrite_oracle
    P->>U: L361 log_etl
    P->>U: L362 log_etl
    P->>U: L364 print
    P->>U: L365 log_etl
    P->>U: L366 spark.stop
    P->>U: L367 sys.exit
    P->>U: L369 print
    P->>U: L370 log_etl
    P->>U: L371 spark.stop
    P->>U: L372 sys.exit
    P->>U: L377 main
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
    N0["PL_Transfer_Maker"]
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
    M0[src/Scripts/PL_Transfer_Maker.py]
    M1[common/check_monthend.py]
    M2[common/constants.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/log_etl_modified.py]
    M7[common/logger.py]
    M8[common/pattern.py]
    M9[common/Precheck.py]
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
