# Product_wise

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/Product_wise.py"]
    N1["common/branch_util.py"]
    N2["common/create_path_if_not_exists.py"]
    N3["common/createSpark.py"]
    N4["common/dateUtil.py"]
    N5["common/fileUtil.py"]
    N6["common/properties.py"]
    N7["common/read_write_oracle.py"]
    N8["common/report_generation_mapping.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N4
    N0 --> N5
    N0 --> N8
    N1 --> N7
    N4 --> N6
    N5 --> N4
    N5 --> N6
    N7 --> N6
    N8 --> N7
```

## Flowchart

```mermaid
flowchart TD
    N0["Source outline"]
    N1["L3 Import"]
    N2["L4 ImportFrom"]
    N3["L6 ImportFrom"]
    N4["L7 ImportFrom"]
    N5["L8 ImportFrom"]
    N6["L9 ImportFrom"]
    N7["L11 ImportFrom"]
    N8["L14 ImportFrom"]
    N9["L15 ImportFrom"]
    N10["L16 ImportFrom"]
    N11["L17 Import"]
    N12["L19 FunctionDef main"]
    N13["L20 Expr print"]
    N14["L22 Assign "]
    N15["L24 Assign datetime.strptime"]
    N16["L25 Assign date_obj.strftime"]
    N17["L26 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N18["L27 Assign date_obj.strftime"]
    N19["L29 Assign datetime.strptime"]
    N20["L31 Assign date_obj.strftime().upper_ date_obj.strftime"]
    N21["L33 Expr print"]
    N22["L38 Assign "]
    N23["L40 Assign "]
    N24["L42 Assign "]
    N25["L44 Assign spark.read.format().load().select().withColumn_ lit_ spark.read.format().load().select_ spark.read.format().load_ spark.read.format"]
    N26["L45 Assign spark.read.format().load().select().withColumn_ lit_ spark.read.format().load().select_ spark.read.format().load_ spark.read.format"]
    N27["L46 Expr INV_data.cache"]
    N28["L47 Expr BOR_data.cache"]
    N29["L49 Assign INV_data.union"]
    N30["L51 Assign union_df.withColumns().select_ union_df.withColumns_ concat_ col_ col"]
    N31["L55 Assign filtered_df.withColumns_ substring_ substring_ substring_ col_ col_ col"]
    N32["L60 Expr filtered_df.cache"]
    N33["L62 Assign filtered_df.groupBy().agg().withColumn_ F.lit_ filtered_df.groupBy().agg_ F.sum().alias_ filtered_df.groupBy_ F.sum_ col"]
    N34["L66 Assign "]
    N35["L67 Assign create_path_if_not_exists"]
    N36["L68 Expr print"]
    N37["L70 Assign get_drill_down_branch_mapping"]
    N38["L71 Assign transformed_df.join"]
    N39["L73 Assign get_nwsa_bsa_mapping_list().select_ col_ col_ col_ col_ get_nwsa_bsa_mapping_list"]
    N40["L74 Assign circle_mapped_df.join"]
    N41["L75 Expr final_df.cache"]
    N42["L78 Expr final_df.write.format().mode().save_ final_df.write.format().mode_ final_df.write.format"]
    N43["L92 Assign filtered_df.groupBy().agg().withColumn_ F.lit_ filtered_df.groupBy().agg_ F.sum().alias_ filtered_df.groupBy_ F.sum_ col"]
    N44["L96 Assign "]
    N45["L98 Expr create_path_if_not_exists"]
    N46["L99 Assign cgl_dict.select"]
    N47["L100 Expr cgl_dict.write.format().mode().save_ cgl_dict.write.format().mode_ cgl_dict.write.format"]
    N48["L101 Expr print"]
    N49["L104 If condition (see source)"]
    N50["L106 Assign get_hdfs_base"]
    N51["L108 Assign create_spark_session"]
    N52["L109 Assign get_etl_date"]
    N53["L110 Assign today.strftime"]
    N54["L111 Assign "]
    N55["L113 Assign "]
    N56["L117 Assign datetime.strptime"]
    N57["L118 Assign datetime.strptime"]
    N58["L120 Assign "]
    N59["L122 Assign "]
    N60["L124 While condition (see source)"]
    N61["L125 Expr generated_dates.append_ current_date.strftime"]
    N62["L126 AugAssign"]
    N63["L128 Expr print"]
    N64["L131 Try"]
    N65["L132 For"]
    N66["L133 Expr main"]
    N67["L135 Expr spark.stop"]
    N68["L136 Expr sys.exit"]
    N69["L137 Exception handler"]
    N70["L138 Expr spark.stop"]
    N71["L139 Expr sys.exit"]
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
    N12 --> N13
    N12 --> N14
    N12 --> N15
    N12 --> N16
    N12 --> N17
    N12 --> N18
    N12 --> N19
    N12 --> N20
    N12 --> N21
    N12 --> N22
    N12 --> N23
    N12 --> N24
    N12 --> N25
    N12 --> N26
    N12 --> N27
    N12 --> N28
    N12 --> N29
    N12 --> N30
    N12 --> N31
    N12 --> N32
    N12 --> N33
    N12 --> N34
    N12 --> N35
    N12 --> N36
    N12 --> N37
    N12 --> N38
    N12 --> N39
    N12 --> N40
    N12 --> N41
    N12 --> N42
    N12 --> N43
    N12 --> N44
    N12 --> N45
    N12 --> N46
    N12 --> N47
    N12 --> N48
    N0 --> N49
    N49 --> N50
    N49 --> N51
    N49 --> N52
    N49 --> N53
    N49 --> N54
    N49 --> N55
    N49 --> N56
    N49 --> N57
    N49 --> N58
    N49 --> N59
    N49 --> N60
    N60 --> N61
    N60 --> N62
    N49 --> N63
    N49 --> N64
    N64 --> N65
    N65 --> N66
    N64 --> N67
    N64 --> N68
    N49 --> N69
    N69 --> N70
    N69 --> N71
```

## Class Diagram

```mermaid
classDiagram
    class NoClassesDetected
```

## Sequence Diagram

```mermaid
sequenceDiagram
    participant P as Pipeline source
    participant U as Call sites
    Note over P,U: Lexical order only - not runtime sequence
    P->>U: L20 print
    P->>U: L24 datetime.strptime
    P->>U: L25 date_obj.strftime
    P->>U: L26 date_obj.strftime
    P->>U: L26 date_obj.strftime().upper
    P->>U: L27 date_obj.strftime
    P->>U: L29 datetime.strptime
    P->>U: L31 date_obj.strftime
    P->>U: L31 date_obj.strftime().upper
    P->>U: L33 print
    P->>U: L44 lit
    P->>U: L44 spark.read.format
    P->>U: L44 spark.read.format().load
    P->>U: L44 spark.read.format().load().select
    P->>U: L44 spark.read.format().load().select().withColumn
    P->>U: L45 lit
    P->>U: L45 spark.read.format
    P->>U: L45 spark.read.format().load
    P->>U: L45 spark.read.format().load().select
    P->>U: L45 spark.read.format().load().select().withColumn
    P->>U: L46 INV_data.cache
    P->>U: L47 BOR_data.cache
    P->>U: L49 INV_data.union
    P->>U: L51 union_df.withColumns
    P->>U: L51 union_df.withColumns().select
    P->>U: L52 col
    P->>U: L52 col
    P->>U: L52 concat
    P->>U: L55 filtered_df.withColumns
    P->>U: L56 col
    P->>U: L56 substring
    P->>U: L57 col
    P->>U: L57 substring
    P->>U: L58 col
    P->>U: L58 substring
    P->>U: L60 filtered_df.cache
    P->>U: L62 filtered_df.groupBy
    P->>U: L62 filtered_df.groupBy().agg
    P->>U: L62 filtered_df.groupBy().agg().withColumn
    P->>U: L63 F.sum
    P->>U: L63 F.sum().alias
    P->>U: L63 col
    P->>U: L64 F.lit
    P->>U: L67 create_path_if_not_exists
    P->>U: L68 print
    P->>U: L70 get_drill_down_branch_mapping
    P->>U: L71 transformed_df.join
    P->>U: L73 col
    P->>U: L73 col
    P->>U: L73 col
    P->>U: L73 col
    P->>U: L73 get_nwsa_bsa_mapping_list
    P->>U: L73 get_nwsa_bsa_mapping_list().select
    P->>U: L74 circle_mapped_df.join
    P->>U: L75 final_df.cache
    P->>U: L78 final_df.write.format
    P->>U: L78 final_df.write.format().mode
    P->>U: L78 final_df.write.format().mode().save
    P->>U: L92 filtered_df.groupBy
    P->>U: L92 filtered_df.groupBy().agg
    P->>U: L92 filtered_df.groupBy().agg().withColumn
    P->>U: L93 F.sum
    P->>U: L93 F.sum().alias
    P->>U: L93 col
    P->>U: L94 F.lit
    P->>U: L98 create_path_if_not_exists
    P->>U: L99 cgl_dict.select
    P->>U: L100 cgl_dict.write.format
    P->>U: L100 cgl_dict.write.format().mode
    P->>U: L100 cgl_dict.write.format().mode().save
    P->>U: L101 print
    P->>U: L106 get_hdfs_base
    P->>U: L108 create_spark_session
    P->>U: L109 get_etl_date
    P->>U: L110 today.strftime
    P->>U: L117 datetime.strptime
    P->>U: L118 datetime.strptime
    P->>U: L125 current_date.strftime
    P->>U: L125 generated_dates.append
    P->>U: L126 timedelta
    P->>U: L128 print
    P->>U: L133 main
    P->>U: L135 spark.stop
    P->>U: L136 sys.exit
    P->>U: L138 spark.stop
    P->>U: L139 sys.exit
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
    N0["Product_wise"]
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
    M0[src/Scripts/Product_wise.py]
    M1[common/branch_util.py]
    M2[common/create_path_if_not_exists.py]
    M3[common/createSpark.py]
    M4[common/dateUtil.py]
    M5[common/fileUtil.py]
    M6[common/properties.py]
    M7[common/read_write_oracle.py]
    M8[common/report_generation_mapping.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
