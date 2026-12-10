# GLIF_Balance

Static analysis; diagrams are evidence inventories, not verified runtime behavior.

[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)

## Dependency

```mermaid
flowchart LR
    N0["src/Scripts/GLIF_Balance.py"]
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
    N13["common/Precheck.py"]
    N14["common/processRun.py"]
    N15["common/properties.py"]
    N16["common/provision.py"]
    N17["common/read_write_oracle.py"]
    N18["common/sql_deletion.py"]
    N0 --> N1
    N0 --> N2
    N0 --> N3
    N0 --> N5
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
    N1 --> N17
    N2 --> N5
    N2 --> N7
    N2 --> N8
    N2 --> N14
    N7 --> N15
    N8 --> N7
    N8 --> N15
    N9 --> N15
    N9 --> N17
    N12 --> N4
    N12 --> N5
    N12 --> N6
    N12 --> N7
    N12 --> N8
    N12 --> N15
    N12 --> N17
    N13 --> N5
    N13 --> N7
    N13 --> N8
    N13 --> N10
    N13 --> N14
    N13 --> N15
    N14 --> N15
    N16 --> N1
    N16 --> N2
    N16 --> N5
    N16 --> N7
    N16 --> N8
    N16 --> N10
    N16 --> N11
    N16 --> N14
    N16 --> N15
    N16 --> N17
    N17 --> N15
    N18 --> N15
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
    N16["L17 ImportFrom"]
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
    N32["L34 ImportFrom"]
    N33["L35 ImportFrom"]
    N34["L36 ImportFrom"]
    N35["L37 ImportFrom"]
    N36["L38 ImportFrom"]
    N37["L39 ImportFrom"]
    N38["L40 ImportFrom"]
    N39["L41 ImportFrom"]
    N40["L42 ImportFrom"]
    N41["L43 ImportFrom"]
    N42["L44 ImportFrom"]
    N43["L45 ImportFrom"]
    N44["L47 FunctionDef main"]
    N45["L48 Assign get_hdfs_base"]
    N46["L49 Assign create_spark_session"]
    N47["L51 Assign get_etl_date"]
    N48["L52 Assign "]
    N49["L53 Assign "]
    N50["L54 Assign timedelta"]
    N51["L55 Assign today.strftime"]
    N52["L56 Assign "]
    N53["L57 Assign yesterday.strftime"]
    N54["L58 Assign today.strftime"]
    N55["L59 Assign "]
    N56["L60 Assign get_run_id"]
    N57["L61 Assign setup_logger"]
    N58["L62 Assign date.today"]
    N59["L63 Expr logger.info"]
    N60["L64 Expr logger.info"]
    N61["L66 Assign get_process_run_id_ len"]
    N62["L69 Expr log_etl"]
    N63["L71 Assign "]
    N64["L73 Assign read_oracle"]
    N65["L75 Assign "]
    N66["L77 Assign read_oracle"]
    N67["L81 Assign "]
    N68["L82 Try"]
    N69["L83 Assign get_batch_id"]
    N70["L84 Exception handler"]
    N71["L85 Expr print"]
    N72["L86 Expr spark.stop"]
    N73["L87 Expr sys.exit"]
    N74["L90 Assign "]
    N75["L92 Assign "]
    N76["L93 Assign "]
    N77["L94 Assign jvm.org.apache.hadoop.fs.FileSystem.get_ jsc.hadoopConfiguration"]
    N78["L95 Assign "]
    N79["L98 Assign paths_for_read"]
    N80["L100 Assign "]
    N81["L101 Assign "]
    N82["L102 Assign "]
    N83["L103 Assign "]
    N84["L106 Assign file_processing_paths"]
    N85["L107 Assign "]
    N86["L108 Assign "]
    N87["L112 Assign tables_to_read"]
    N88["L114 Assign "]
    N89["L115 Assign "]
    N90["L116 Assign "]
    N91["L117 Assign "]
    N92["L118 Assign "]
    N93["L119 Assign "]
    N94["L121 Expr logger.info"]
    N95["L122 Expr logger.info"]
    N96["L129 If condition (see source)"]
    N97["L130 Expr log_etl"]
    N98["L131 Try"]
    N99["L132 Assign "]
    N100["L135 Expr delete_table_data_by_query"]
    N101["L136 Expr log_etl"]
    N102["L137 Exception handler"]
    N103["L138 Expr logger.error"]
    N104["L139 Expr log_etl"]
    N105["L140 Expr spark.stop"]
    N106["L141 Expr sys.exit"]
    N107["L142 Try"]
    N108["L143 Assign "]
    N109["L148 Expr delete_table_data_by_query"]
    N110["L149 Expr log_etl"]
    N111["L150 Exception handler"]
    N112["L151 Expr logger.error"]
    N113["L152 Expr log_etl"]
    N114["L153 Expr spark.stop"]
    N115["L154 Expr sys.exit"]
    N116["L155 Try"]
    N117["L156 Assign "]
    N118["L160 Expr delete_table_data_by_query"]
    N119["L162 Expr logger.info"]
    N120["L163 Expr log_etl"]
    N121["L164 Exception handler"]
    N122["L165 Expr logger.error"]
    N123["L166 Expr log_etl"]
    N124["L167 Expr spark.stop"]
    N125["L168 Expr sys.exit"]
    N126["L169 Try"]
    N127["L170 Expr log_etl"]
    N128["L171 Assign DeltaTable.forPath"]
    N129["L172 Expr delta_table.delete"]
    N130["L173 Expr print"]
    N131["L174 Expr log_etl"]
    N132["L175 Exception handler"]
    N133["L176 Expr logger.info"]
    N134["L177 Expr log_etl"]
    N135["L178 Expr log_etl"]
    N136["L179 Expr log_etl"]
    N137["L180 Expr spark.stop"]
    N138["L181 Expr sys.exit"]
    N139["L182 Try"]
    N140["L183 Expr log_etl"]
    N141["L184 Assign spark.read.format().load_ spark.read.format"]
    N142["L185 Expr print"]
    N143["L188 Assign "]
    N144["L189 Assign read_oracle"]
    N145["L190 Expr provision_file_type.show"]
    N146["L191 Assign provision_file_type.select().rdd.flatMap().collect_ provision_file_type.select().rdd.flatMap_ provision_file_type.select"]
    N147["L193 Assign _.join_ re.escape().replace_ re.escape"]
    N148["L197 Assign df_raw.filter_ F.col().rlike_ F.col"]
    N149["L206 Exception handler"]
    N150["L207 Expr logger.info"]
    N151["L208 Expr log_etl"]
    N152["L209 Expr log_etl"]
    N153["L210 Expr spark.stop"]
    N154["L211 Expr sys.exit"]
    N155["L214 Expr logger.info"]
    N156["L215 Assign df_raw.withColumn().select_ df_raw.withColumn_ concat_ col_ col_ col"]
    N157["L217 Assign df_final.withColumns_ when().otherwise_ when().otherwise_ when_ when"]
    N158["L222 Try"]
    N159["L224 Assign df_with_signed_amount.groupBy().agg_ sum().alias_ sum().alias_ count().alias_ df_with_signed_amount.groupBy_ sum_ sum_ count_ col_ col_ co"]
    N160["L230 Exception handler"]
    N161["L231 Expr logger.info"]
    N162["L232 Expr log_etl"]
    N163["L233 Expr log_etl"]
    N164["L234 Expr spark.stop"]
    N165["L235 Expr sys.exit"]
    N166["L237 Assign df_agg.withColumns_ lit().cast_ lit().cast_ substring_ substring_ substring_ lit().cast_ lit().cast_ StringType_ StringType_ col_ col_ col"]
    N167["L247 Assign df_mapped.select"]
    N168["L259 Expr logger.info"]
    N169["L262 If condition (see source)"]
    N170["L263 Assign process_provision_data"]
    N171["L264 Assign df_final_schema.unionByName"]
    N172["L266 Expr df_final_schema.cache"]
    N173["L273 Try"]
    N174["L274 Assign "]
    N175["L279 Assign read_oracle"]
    N176["L280 Expr logger.info"]
    N177["L281 Exception handler"]
    N178["L282 Expr logger.error"]
    N179["L283 Expr log_etl"]
    N180["L284 Expr log_etl"]
    N181["L285 Expr spark.stop"]
    N182["L286 Expr sys.exit"]
    N183["L287 Try"]
    N184["L288 Assign df_final_schema.join_ broadcast_ branch_list.select().withColumn_ lit_ branch_list.select_ col().alias_ col"]
    N185["L293 Exception handler"]
    N186["L294 Expr logger.error"]
    N187["L295 Expr log_etl"]
    N188["L296 Expr log_etl"]
    N189["L297 Expr spark.stop"]
    N190["L298 Expr sys.exit"]
    N191["L300 Assign df_validated_branch.filter().withColumn().select_ df_validated_branch.filter().withColumn_ lit_ df_validated_branch.filter_ col().isNull_ "]
    N192["L313 Assign df_validated_branch.filter_ col().isNotNull_ col"]
    N193["L318 Try"]
    N194["L319 Assign "]
    N195["L324 Assign read_oracle"]
    N196["L325 Expr logger.info"]
    N197["L326 Exception handler"]
    N198["L327 Expr logger.error"]
    N199["L328 Expr log_etl"]
    N200["L329 Expr log_etl"]
    N201["L330 Expr spark.stop"]
    N202["L331 Expr sys.exit"]
    N203["L334 Assign df_valid_branches.join().withColumn_ when().otherwise_ df_valid_branches.join_ lit_ broadcast_ when_ currency_list.select().withColumn_ co"]
    N204["L345 Assign df_validated_currency.where().withColumn().select_ df_validated_currency.where().withColumn_ lit_ df_validated_currency.where_ col"]
    N205["L358 Assign df_validated_currency.where_ col"]
    N206["L360 Assign df_valid_currency.drop_ col_ col"]
    N207["L363 Assign df_invalid_branches.unionByName().withColumn_ F.to_date_ df_invalid_branches.unionByName_ F.lit"]
    N208["L368 Try"]
    N209["L369 Assign "]
    N210["L375 Assign read_oracle"]
    N211["L376 Expr logger.info"]
    N212["L377 Exception handler"]
    N213["L378 Expr logger.error"]
    N214["L379 Expr log_etl"]
    N215["L380 Expr log_etl"]
    N216["L381 Expr spark.stop"]
    N217["L382 Expr sys.exit"]
    N218["L384 Try"]
    N219["L385 Assign df_valid_currency.join().withColumn().withColumn_ when().otherwise_ df_valid_currency.join().withColumn_ col_ when().when().otherwise_ whe"]
    N220["L401 Exception handler"]
    N221["L402 Expr logger.error"]
    N222["L403 Expr log_etl"]
    N223["L404 Expr log_etl"]
    N224["L405 Expr spark.stop"]
    N225["L406 Expr sys.exit"]
    N226["L408 Try"]
    N227["L409 Assign df_validated.groupBy().agg().select_ col().alias_ df_validated.groupBy().agg_ sum().alias_ sum().alias_ sum().alias_ first().alias_ first("]
    N228["L418 Exception handler"]
    N229["L419 Expr logger.error"]
    N230["L420 Expr log_etl"]
    N231["L422 Expr log_etl"]
    N232["L423 Expr spark.stop"]
    N233["L424 Expr sys.exit"]
    N234["L431 Assign result.withColumn_ when().otherwise_ lit_ when_ lit_ substring_ col"]
    N235["L437 Try"]
    N236["L439 Assign result_net1.groupBy().agg().withColumn_ result_net1.groupBy().agg_ col_ col_ sum().alias_ sum().alias_ first().alias_ first().alias_ first"]
    N237["L451 Exception handler"]
    N238["L452 Expr logger.error"]
    N239["L453 Expr log_etl"]
    N240["L455 Expr log_etl"]
    N241["L456 Expr spark.stop"]
    N242["L457 Expr sys.exit"]
    N243["L460 Assign new_result.filter().select_ col_ col_ col_ when().otherwise().alias_ when().otherwise().alias_ col_ lit().alias_ col_ col_ col_ new_result"]
    N244["L470 Try"]
    N245["L471 Assign result.unionByName"]
    N246["L472 Exception handler"]
    N247["L473 Expr logger.error"]
    N248["L474 Expr log_etl"]
    N249["L476 Expr log_etl"]
    N250["L477 Expr spark.stop"]
    N251["L478 Expr sys.exit"]
    N252["L480 Try"]
    N253["L481 Assign get_journal_id"]
    N254["L482 Exception handler"]
    N255["L483 Expr print"]
    N256["L484 Expr spark.stop"]
    N257["L485 Expr sys.exit"]
    N258["L487 Assign ppf_postings().withColumn_ lit_ ppf_postings"]
    N259["L489 Assign final_balanced.unionByName"]
    N260["L491 Assign PPF_Posting_df.withColumn_ F.to_date_ F.lit"]
    N261["L498 Assign "]
    N262["L501 If condition (see source)"]
    N263["L502 Assign "]
    N264["L507 Assign "]
    N265["L512 Try"]
    N266["L513 If condition (see source)"]
    N267["L514 Expr print"]
    N268["L515 Assign read_oracle"]
    N269["L516 If condition (see source)"]
    N270["L517 Expr print"]
    N271["L518 Assign read_oracle"]
    N272["L520 Expr logger.info"]
    N273["L521 Exception handler"]
    N274["L522 Expr logger.error"]
    N275["L523 Expr log_etl"]
    N276["L524 Expr log_etl"]
    N277["L525 Expr spark.stop"]
    N278["L526 Expr sys.exit"]
    N279["L528 Assign PPF_Posting_df.unionByName().groupBy().agg().select_ PPF_Posting_df.unionByName().groupBy().agg_ sum().alias_ sum().alias_ sum().alias_ fi"]
    N280["L537 Assign PPF_Posting_df.withColumn().select_ PPF_Posting_df.withColumn_ col_ col"]
    N281["L547 Assign processed_df.select_ concat().alias_ col_ concat_ col_ col_ col"]
    N282["L553 Assign "]
    N283["L554 If condition (see source)"]
    N284["L555 If condition (see source)"]
    N285["L556 Try"]
    N286["L557 Expr print"]
    N287["L558 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N288["L559 Assign df_gl.select_ col_ col().cast().alias_ col().cast_ DecimalType_ col"]
    N289["L560 Expr logger.info"]
    N290["L562 Exception handler"]
    N291["L563 Expr logger.error"]
    N292["L564 Expr log_etl"]
    N293["L565 Try"]
    N294["L566 Assign "]
    N295["L567 Assign read_oracle"]
    N296["L569 Expr print"]
    N297["L570 Expr print"]
    N298["L571 Assign gl_yesterday.select_ concat().alias_ col_ concat_ col_ col_ col"]
    N299["L573 Exception handler"]
    N300["L575 Assign spark.createDataFrame"]
    N301["L576 Expr logger.error"]
    N302["L577 Expr log_etl"]
    N303["L579 Expr log_etl"]
    N304["L580 Expr spark.stop"]
    N305["L555 orelse"]
    N306["L584 Try"]
    N307["L585 Assign spark.read.format().load().filter_ spark.read.format().load_ col_ spark.read.format"]
    N308["L586 Assign df_gl.select_ col_ col().cast().alias_ col().cast_ DecimalType_ col"]
    N309["L588 Expr logger.info"]
    N310["L589 Exception handler"]
    N311["L590 Expr logger.error"]
    N312["L591 Expr log_etl"]
    N313["L592 Try"]
    N314["L593 Assign "]
    N315["L594 Assign read_oracle"]
    N316["L596 Expr print"]
    N317["L597 Assign gl_yesterday.select_ concat().alias_ col_ concat_ col_ col_ col"]
    N318["L599 Exception handler"]
    N319["L601 Assign spark.createDataFrame"]
    N320["L602 Expr logger.error"]
    N321["L603 Expr log_etl"]
    N322["L604 Expr log_etl"]
    N323["L605 Expr spark.stop"]
    N324["L554 orelse"]
    N325["L607 Assign "]
    N326["L608 Assign read_oracle"]
    N327["L609 Expr print"]
    N328["L610 Expr print"]
    N329["L611 Assign gl_yesterday.select_ concat().alias_ col_ concat_ col_ col_ col"]
    N330["L614 Try"]
    N331["L616 Assign processed_df.unionByName"]
    N332["L620 Exception handler"]
    N333["L621 Expr logger.error"]
    N334["L622 Expr log_etl"]
    N335["L623 Expr log_etl"]
    N336["L624 Expr spark.stop"]
    N337["L625 Expr sys.exit"]
    N338["L627 Assign combined_df.groupBy().agg_ sum().alias_ combined_df.groupBy_ sum"]
    N339["L629 Assign final_aggregated_df.withColumn_ F.to_date_ F.lit"]
    N340["L631 Assign final_aggregated_df.select_ col().alias().cast_ DecimalType_ col().alias_ col"]
    N341["L639 Assign check_MonthEnd"]
    N342["L642 Expr logger.info"]
    N343["L643 Assign spark.createDataFrame_ StructType"]
    N344["L644 If condition (see source)"]
    N345["L645 Expr logger.info"]
    N346["L646 Try"]
    N347["L647 Assign get_journal_id"]
    N348["L648 Exception handler"]
    N349["L649 Expr print"]
    N350["L650 Assign monthend_posting().withColumn().withColumn_ lit_ monthend_posting().withColumn_ lit_ monthend_posting"]
    N351["L651 Assign FCNB_transactions.withColumn().select().withColumn_ F.to_date_ FCNB_transactions.withColumn().select_ F.lit_ concat().alias_ col().alias_ "]
    N352["L655 Assign dl_df.unionAll"]
    N353["L661 Assign dl_df.groupBy().agg().select_ dl_df.groupBy().agg_ sum().alias_ first().alias_ dl_df.groupBy_ sum_ first"]
    N354["L667 Assign dl_df.withColumns().select_ dl_df.withColumns_ substring_ substring_ substring_ col_ col_ col"]
    N355["L673 Expr df_gl_balance_final.cache"]
    N356["L677 Assign df_gl_balance_final.join().select().withColumn().withColumn_ round().cast_ df_gl_balance_final.join().select().withColumn_ DecimalType_ wh"]
    N357["L702 Assign df_converted.select"]
    N358["L715 Assign balance_df.select().withColumn_ F.to_date_ balance_df.select_ F.lit_ concat().alias_ col().cast().alias_ col().cast_ DecimalType_ concat_ "]
    N359["L723 Try"]
    N360["L725 Assign date.today"]
    N361["L726 Assign get_etl_date().strftime_ get_etl_date"]
    N362["L727 Assign "]
    N363["L730 Expr java_import"]
    N364["L731 Expr java_import"]
    N365["L732 Assign spark._jvm.FileSystem.get_ spark._jsc.hadoopConfiguration"]
    N366["L735 Assign "]
    N367["L736 Assign spark._jvm.Path"]
    N368["L738 Expr log_etl"]
    N369["L741 Assign spark._jvm.Path"]
    N370["L742 If condition (see source)"]
    N371["L743 Expr fs.mkdirs"]
    N372["L747 Assign fs.create"]
    N373["L748 Expr out_stream.write_ bytearray"]
    N374["L749 Expr out_stream.close"]
    N375["L751 Expr logger.info"]
    N376["L752 Expr log_etl"]
    N377["L754 Exception handler"]
    N378["L755 Expr logger.error"]
    N379["L756 Expr log_etl"]
    N380["L760 Try"]
    N381["L762 If condition (see source)"]
    N382["L764 Try"]
    N383["L765 Assign "]
    N384["L769 Expr delete_table_data_by_query"]
    N385["L771 Exception handler"]
    N386["L772 Expr print"]
    N387["L773 Expr spark.stop"]
    N388["L774 Expr sys.exit"]
    N389["L777 Expr write_oracle"]
    N390["L779 Expr logger.info"]
    N391["L780 Expr log_etl"]
    N392["L781 Exception handler"]
    N393["L782 Expr logger.info"]
    N394["L783 Expr log_etl"]
    N395["L784 Expr log_etl"]
    N396["L785 Expr spark.stop"]
    N397["L786 Expr sys.exit"]
    N398["L788 Try"]
    N399["L790 Expr write_oracle"]
    N400["L792 Expr logger.info"]
    N401["L793 Expr log_etl"]
    N402["L794 Exception handler"]
    N403["L795 Expr logger.info"]
    N404["L796 Expr log_etl"]
    N405["L797 Expr log_etl"]
    N406["L799 Expr spark.stop"]
    N407["L800 Expr sys.exit"]
    N408["L801 Try"]
    N409["L803 Expr write_oracle"]
    N410["L805 Expr logger.info"]
    N411["L806 Expr log_etl"]
    N412["L807 Exception handler"]
    N413["L808 Expr logger.error"]
    N414["L809 Expr log_etl"]
    N415["L810 Expr log_etl"]
    N416["L811 Expr spark.stop"]
    N417["L812 Expr sys.exit"]
    N418["L814 Try"]
    N419["L816 Expr write_oracle"]
    N420["L817 Expr logger.info"]
    N421["L818 Exception handler"]
    N422["L819 Expr logger.info"]
    N423["L820 Expr log_etl"]
    N424["L821 Expr log_etl"]
    N425["L822 Expr spark.stop"]
    N426["L823 Expr sys.exit"]
    N427["L826 Try"]
    N428["L827 If condition (see source)"]
    N429["L828 Expr deltalake_final.write.format().mode().option().save_ deltalake_final.write.format().mode().option_ deltalake_final.write.format().mode_ delt"]
    N430["L829 Expr log_etl"]
    N431["L827 orelse"]
    N432["L832 Expr deltalake_final.write.format().mode().save_ deltalake_final.write.format().mode_ deltalake_final.write.format"]
    N433["L833 Expr log_etl"]
    N434["L834 Exception handler"]
    N435["L835 Expr logger.info"]
    N436["L836 Expr log_etl"]
    N437["L837 Expr log_etl"]
    N438["L838 Expr spark.stop"]
    N439["L839 Expr sys.exit"]
    N440["L842 Expr log_etl"]
    N441["L843 Expr log_etl"]
    N442["L845 Try"]
    N443["L846 If condition (see source)"]
    N444["L847 Try"]
    N445["L848 Expr trickel_feed_func"]
    N446["L849 Exception handler"]
    N447["L850 Expr print"]
    N448["L853 Exception handler"]
    N449["L854 Expr print"]
    N450["L857 Expr spark.stop"]
    N451["L858 Expr exit"]
    N452["L860 If condition (see source)"]
    N453["L861 Expr main"]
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
    N44 --> N45
    N44 --> N46
    N44 --> N47
    N44 --> N48
    N44 --> N49
    N44 --> N50
    N44 --> N51
    N44 --> N52
    N44 --> N53
    N44 --> N54
    N44 --> N55
    N44 --> N56
    N44 --> N57
    N44 --> N58
    N44 --> N59
    N44 --> N60
    N44 --> N61
    N44 --> N62
    N44 --> N63
    N44 --> N64
    N44 --> N65
    N44 --> N66
    N44 --> N67
    N44 --> N68
    N68 --> N69
    N44 --> N70
    N70 --> N71
    N70 --> N72
    N70 --> N73
    N44 --> N74
    N44 --> N75
    N44 --> N76
    N44 --> N77
    N44 --> N78
    N44 --> N79
    N44 --> N80
    N44 --> N81
    N44 --> N82
    N44 --> N83
    N44 --> N84
    N44 --> N85
    N44 --> N86
    N44 --> N87
    N44 --> N88
    N44 --> N89
    N44 --> N90
    N44 --> N91
    N44 --> N92
    N44 --> N93
    N44 --> N94
    N44 --> N95
    N44 --> N96
    N96 --> N97
    N96 --> N98
    N98 --> N99
    N98 --> N100
    N98 --> N101
    N96 --> N102
    N102 --> N103
    N102 --> N104
    N102 --> N105
    N102 --> N106
    N96 --> N107
    N107 --> N108
    N107 --> N109
    N107 --> N110
    N96 --> N111
    N111 --> N112
    N111 --> N113
    N111 --> N114
    N111 --> N115
    N96 --> N116
    N116 --> N117
    N116 --> N118
    N116 --> N119
    N116 --> N120
    N96 --> N121
    N121 --> N122
    N121 --> N123
    N121 --> N124
    N121 --> N125
    N96 --> N126
    N126 --> N127
    N126 --> N128
    N126 --> N129
    N126 --> N130
    N126 --> N131
    N96 --> N132
    N132 --> N133
    N132 --> N134
    N132 --> N135
    N132 --> N136
    N132 --> N137
    N132 --> N138
    N44 --> N139
    N139 --> N140
    N139 --> N141
    N139 --> N142
    N139 --> N143
    N139 --> N144
    N139 --> N145
    N139 --> N146
    N139 --> N147
    N139 --> N148
    N44 --> N149
    N149 --> N150
    N149 --> N151
    N149 --> N152
    N149 --> N153
    N149 --> N154
    N44 --> N155
    N44 --> N156
    N44 --> N157
    N44 --> N158
    N158 --> N159
    N44 --> N160
    N160 --> N161
    N160 --> N162
    N160 --> N163
    N160 --> N164
    N160 --> N165
    N44 --> N166
    N44 --> N167
    N44 --> N168
    N44 --> N169
    N169 --> N170
    N169 --> N171
    N44 --> N172
    N44 --> N173
    N173 --> N174
    N173 --> N175
    N173 --> N176
    N44 --> N177
    N177 --> N178
    N177 --> N179
    N177 --> N180
    N177 --> N181
    N177 --> N182
    N44 --> N183
    N183 --> N184
    N44 --> N185
    N185 --> N186
    N185 --> N187
    N185 --> N188
    N185 --> N189
    N185 --> N190
    N44 --> N191
    N44 --> N192
    N44 --> N193
    N193 --> N194
    N193 --> N195
    N193 --> N196
    N44 --> N197
    N197 --> N198
    N197 --> N199
    N197 --> N200
    N197 --> N201
    N197 --> N202
    N44 --> N203
    N44 --> N204
    N44 --> N205
    N44 --> N206
    N44 --> N207
    N44 --> N208
    N208 --> N209
    N208 --> N210
    N208 --> N211
    N44 --> N212
    N212 --> N213
    N212 --> N214
    N212 --> N215
    N212 --> N216
    N212 --> N217
    N44 --> N218
    N218 --> N219
    N44 --> N220
    N220 --> N221
    N220 --> N222
    N220 --> N223
    N220 --> N224
    N220 --> N225
    N44 --> N226
    N226 --> N227
    N44 --> N228
    N228 --> N229
    N228 --> N230
    N228 --> N231
    N228 --> N232
    N228 --> N233
    N44 --> N234
    N44 --> N235
    N235 --> N236
    N44 --> N237
    N237 --> N238
    N237 --> N239
    N237 --> N240
    N237 --> N241
    N237 --> N242
    N44 --> N243
    N44 --> N244
    N244 --> N245
    N44 --> N246
    N246 --> N247
    N246 --> N248
    N246 --> N249
    N246 --> N250
    N246 --> N251
    N44 --> N252
    N252 --> N253
    N44 --> N254
    N254 --> N255
    N254 --> N256
    N254 --> N257
    N44 --> N258
    N44 --> N259
    N44 --> N260
    N44 --> N261
    N44 --> N262
    N262 --> N263
    N262 --> N264
    N262 --> N265
    N265 --> N266
    N266 --> N267
    N266 --> N268
    N265 --> N269
    N269 --> N270
    N269 --> N271
    N265 --> N272
    N262 --> N273
    N273 --> N274
    N273 --> N275
    N273 --> N276
    N273 --> N277
    N273 --> N278
    N262 --> N279
    N44 --> N280
    N44 --> N281
    N44 --> N282
    N44 --> N283
    N283 --> N284
    N284 --> N285
    N285 --> N286
    N285 --> N287
    N285 --> N288
    N285 --> N289
    N284 --> N290
    N290 --> N291
    N290 --> N292
    N290 --> N293
    N293 --> N294
    N293 --> N295
    N293 --> N296
    N293 --> N297
    N293 --> N298
    N290 --> N299
    N299 --> N300
    N299 --> N301
    N299 --> N302
    N299 --> N303
    N299 --> N304
    N283 --> N305
    N305 --> N306
    N306 --> N307
    N306 --> N308
    N306 --> N309
    N305 --> N310
    N310 --> N311
    N310 --> N312
    N310 --> N313
    N313 --> N314
    N313 --> N315
    N313 --> N316
    N313 --> N317
    N310 --> N318
    N318 --> N319
    N318 --> N320
    N318 --> N321
    N318 --> N322
    N318 --> N323
    N44 --> N324
    N324 --> N325
    N324 --> N326
    N324 --> N327
    N324 --> N328
    N324 --> N329
    N44 --> N330
    N330 --> N331
    N44 --> N332
    N332 --> N333
    N332 --> N334
    N332 --> N335
    N332 --> N336
    N332 --> N337
    N44 --> N338
    N44 --> N339
    N44 --> N340
    N44 --> N341
    N44 --> N342
    N44 --> N343
    N44 --> N344
    N344 --> N345
    N344 --> N346
    N346 --> N347
    N344 --> N348
    N348 --> N349
    N344 --> N350
    N344 --> N351
    N344 --> N352
    N44 --> N353
    N44 --> N354
    N44 --> N355
    N44 --> N356
    N44 --> N357
    N44 --> N358
    N44 --> N359
    N359 --> N360
    N359 --> N361
    N359 --> N362
    N359 --> N363
    N359 --> N364
    N359 --> N365
    N359 --> N366
    N359 --> N367
    N359 --> N368
    N359 --> N369
    N359 --> N370
    N370 --> N371
    N359 --> N372
    N359 --> N373
    N359 --> N374
    N359 --> N375
    N359 --> N376
    N44 --> N377
    N377 --> N378
    N377 --> N379
    N44 --> N380
    N380 --> N381
    N381 --> N382
    N382 --> N383
    N382 --> N384
    N381 --> N385
    N385 --> N386
    N385 --> N387
    N385 --> N388
    N380 --> N389
    N380 --> N390
    N380 --> N391
    N44 --> N392
    N392 --> N393
    N392 --> N394
    N392 --> N395
    N392 --> N396
    N392 --> N397
    N44 --> N398
    N398 --> N399
    N398 --> N400
    N398 --> N401
    N44 --> N402
    N402 --> N403
    N402 --> N404
    N402 --> N405
    N402 --> N406
    N402 --> N407
    N44 --> N408
    N408 --> N409
    N408 --> N410
    N408 --> N411
    N44 --> N412
    N412 --> N413
    N412 --> N414
    N412 --> N415
    N412 --> N416
    N412 --> N417
    N44 --> N418
    N418 --> N419
    N418 --> N420
    N44 --> N421
    N421 --> N422
    N421 --> N423
    N421 --> N424
    N421 --> N425
    N421 --> N426
    N44 --> N427
    N427 --> N428
    N428 --> N429
    N428 --> N430
    N427 --> N431
    N431 --> N432
    N431 --> N433
    N44 --> N434
    N434 --> N435
    N434 --> N436
    N434 --> N437
    N434 --> N438
    N434 --> N439
    N44 --> N440
    N44 --> N441
    N44 --> N442
    N442 --> N443
    N443 --> N444
    N444 --> N445
    N443 --> N446
    N446 --> N447
    N44 --> N448
    N448 --> N449
    N44 --> N450
    N44 --> N451
    N0 --> N452
    N452 --> N453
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
    P->>U: L48 get_hdfs_base
    P->>U: L49 create_spark_session
    P->>U: L51 get_etl_date
    P->>U: L54 timedelta
    P->>U: L55 today.strftime
    P->>U: L57 yesterday.strftime
    P->>U: L58 today.strftime
    P->>U: L60 get_run_id
    P->>U: L61 setup_logger
    P->>U: L62 date.today
    P->>U: L63 logger.info
    P->>U: L64 logger.info
    P->>U: L66 get_process_run_id
    P->>U: L66 len
    P->>U: L69 log_etl
    P->>U: L73 read_oracle
    P->>U: L77 read_oracle
    P->>U: L83 get_batch_id
    P->>U: L85 print
    P->>U: L86 spark.stop
    P->>U: L87 sys.exit
    P->>U: L94 jsc.hadoopConfiguration
    P->>U: L94 jvm.org.apache.hadoop.fs.FileSystem.get
    P->>U: L98 paths_for_read
    P->>U: L106 file_processing_paths
    P->>U: L112 tables_to_read
    P->>U: L121 logger.info
    P->>U: L122 logger.info
    P->>U: L130 log_etl
    P->>U: L135 delete_table_data_by_query
    P->>U: L136 log_etl
    P->>U: L138 logger.error
    P->>U: L139 log_etl
    P->>U: L140 spark.stop
    P->>U: L141 sys.exit
    P->>U: L148 delete_table_data_by_query
    P->>U: L149 log_etl
    P->>U: L151 logger.error
    P->>U: L152 log_etl
    P->>U: L153 spark.stop
    P->>U: L154 sys.exit
    P->>U: L160 delete_table_data_by_query
    P->>U: L162 logger.info
    P->>U: L163 log_etl
    P->>U: L165 logger.error
    P->>U: L166 log_etl
    P->>U: L167 spark.stop
    P->>U: L168 sys.exit
    P->>U: L170 log_etl
    P->>U: L171 DeltaTable.forPath
    P->>U: L172 delta_table.delete
    P->>U: L173 print
    P->>U: L174 log_etl
    P->>U: L176 logger.info
    P->>U: L177 log_etl
    P->>U: L178 log_etl
    P->>U: L179 log_etl
    P->>U: L180 spark.stop
    P->>U: L181 sys.exit
    P->>U: L183 log_etl
    P->>U: L184 spark.read.format
    P->>U: L184 spark.read.format().load
    P->>U: L185 print
    P->>U: L189 read_oracle
    P->>U: L190 provision_file_type.show
    P->>U: L191 provision_file_type.select
    P->>U: L191 provision_file_type.select().rdd.flatMap
    P->>U: L191 provision_file_type.select().rdd.flatMap().collect
    P->>U: L193 _.join
    P->>U: L193 re.escape
    P->>U: L193 re.escape().replace
    P->>U: L197 F.col
    P->>U: L197 F.col().rlike
    P->>U: L197 df_raw.filter
    P->>U: L207 logger.info
    P->>U: L208 log_etl
    P->>U: L209 log_etl
    P->>U: L210 spark.stop
    P->>U: L211 sys.exit
    P->>U: L214 logger.info
    P->>U: L215 col
    P->>U: L215 col
    P->>U: L215 col
    P->>U: L215 concat
    P->>U: L215 df_raw.withColumn
    P->>U: L215 df_raw.withColumn().select
    P->>U: L217 df_final.withColumns
    P->>U: L218 when
    P->>U: L218 when().otherwise
    P->>U: L219 when
    P->>U: L219 when().otherwise
    P->>U: L224 df_with_signed_amount.groupBy
    P->>U: L224 df_with_signed_amount.groupBy().agg
    P->>U: L225 col
    P->>U: L225 sum
    P->>U: L225 sum().alias
    P->>U: L226 col
    P->>U: L226 sum
    P->>U: L226 sum().alias
    P->>U: L227 col
    P->>U: L227 count
    P->>U: L227 count().alias
    P->>U: L231 logger.info
    P->>U: L232 log_etl
    P->>U: L233 log_etl
    P->>U: L234 spark.stop
    P->>U: L235 sys.exit
    P->>U: L237 df_agg.withColumns
    P->>U: L238 StringType
    P->>U: L238 lit
    P->>U: L238 lit().cast
    P->>U: L239 StringType
    P->>U: L239 lit
    P->>U: L239 lit().cast
    P->>U: L240 col
    P->>U: L240 substring
    P->>U: L241 col
    P->>U: L241 substring
    P->>U: L242 col
    P->>U: L242 substring
    P->>U: L243 StringType
    P->>U: L243 lit
    P->>U: L243 lit().cast
    P->>U: L244 StringType
    P->>U: L244 lit
    P->>U: L244 lit().cast
    P->>U: L247 df_mapped.select
    P->>U: L259 logger.info
    P->>U: L262 check_MonthEnd
    P->>U: L263 process_provision_data
    P->>U: L264 df_final_schema.unionByName
    P->>U: L266 df_final_schema.cache
    P->>U: L279 read_oracle
    P->>U: L280 logger.info
    P->>U: L282 logger.error
    P->>U: L283 log_etl
    P->>U: L284 log_etl
    P->>U: L285 spark.stop
    P->>U: L286 sys.exit
    P->>U: L288 df_final_schema.join
    P->>U: L289 branch_list.select
    P->>U: L289 branch_list.select().withColumn
    P->>U: L289 broadcast
    P->>U: L289 col
    P->>U: L289 col().alias
    P->>U: L289 lit
    P->>U: L294 logger.error
    P->>U: L295 log_etl
    P->>U: L296 log_etl
    P->>U: L297 spark.stop
    P->>U: L298 sys.exit
    P->>U: L300 col
    P->>U: L300 col().isNull
    P->>U: L300 df_validated_branch.filter
    P->>U: L300 df_validated_branch.filter().withColumn
    P->>U: L300 df_validated_branch.filter().withColumn().select
    P->>U: L300 lit
    P->>U: L313 col
    P->>U: L313 col().isNotNull
    P->>U: L313 df_validated_branch.filter
    P->>U: L324 read_oracle
    P->>U: L325 logger.info
    P->>U: L327 logger.error
    P->>U: L328 log_etl
    P->>U: L329 log_etl
    P->>U: L330 spark.stop
    P->>U: L331 sys.exit
    P->>U: L334 df_valid_branches.join
    P->>U: L334 df_valid_branches.join().withColumn
    P->>U: L335 broadcast
    P->>U: L335 col
    P->>U: L335 col().alias
    P->>U: L335 currency_list.select
    P->>U: L335 currency_list.select().withColumn
    P->>U: L335 lit
    P->>U: L340 col
    P->>U: L340 col
    P->>U: L340 col().isNotNull
    P->>U: L340 when
    P->>U: L340 when().otherwise
    P->>U: L341 lit
    P->>U: L345 col
    P->>U: L345 df_validated_currency.where
    P->>U: L345 df_validated_currency.where().withColumn
    P->>U: L345 df_validated_currency.where().withColumn().select
    P->>U: L345 lit
    P->>U: L358 col
    P->>U: L358 df_validated_currency.where
    P->>U: L360 col
    P->>U: L360 col
    P->>U: L360 df_valid_currency.drop
    P->>U: L363 F.lit
    P->>U: L363 F.to_date
    P->>U: L363 df_invalid_branches.unionByName
    P->>U: L363 df_invalid_branches.unionByName().withColumn
    P->>U: L375 read_oracle
    P->>U: L376 logger.info
    P->>U: L378 logger.error
    P->>U: L379 log_etl
    P->>U: L380 log_etl
    P->>U: L381 spark.stop
    P->>U: L382 sys.exit
    P->>U: L385 df_valid_currency.join
    P->>U: L385 df_valid_currency.join().withColumn
    P->>U: L385 df_valid_currency.join().withColumn().withColumn
    P->>U: L386 broadcast
    P->>U: L386 col
    P->>U: L386 col().alias
    P->>U: L386 lit
    P->>U: L386 master_cgl_list.select
    P->>U: L386 master_cgl_list.select().withColumn
    P->>U: L391 col
    P->>U: L391 col
    P->>U: L391 col().isNotNull
    P->>U: L391 when
    P->>U: L391 when().when
    P->>U: L391 when().when().otherwise
    P->>U: L392 col
    P->>U: L392 col().startswith
    P->>U: L392 lit
    P->>U: L393 lit
    P->>U: L396 col
    P->>U: L396 col().isNull
    P->>U: L396 when
    P->>U: L396 when().otherwise
    P->>U: L397 col
    P->>U: L397 col
    P->>U: L397 concat
    P->>U: L397 lit
    P->>U: L398 col
    P->>U: L402 logger.error
    P->>U: L403 log_etl
    P->>U: L404 log_etl
    P->>U: L405 spark.stop
    P->>U: L406 sys.exit
    P->>U: L409 df_validated.groupBy
    P->>U: L409 df_validated.groupBy().agg
    P->>U: L409 df_validated.groupBy().agg().select
    P->>U: L410 sum
    P->>U: L410 sum().alias
    P->>U: L411 sum
    P->>U: L411 sum().alias
    P->>U: L412 sum
    P->>U: L412 sum().alias
    P->>U: L413 first
    P->>U: L413 first().alias
    P->>U: L414 first
    P->>U: L414 first().alias
    P->>U: L415 first
    P->>U: L415 first().alias
    P->>U: L416 col
    P->>U: L416 col().alias
    P->>U: L419 logger.error
    P->>U: L420 log_etl
    P->>U: L422 log_etl
    P->>U: L423 spark.stop
    P->>U: L424 sys.exit
    P->>U: L431 result.withColumn
    P->>U: L433 col
    P->>U: L433 lit
    P->>U: L433 substring
    P->>U: L433 when
    P->>U: L433 when().otherwise
    P->>U: L434 lit
    P->>U: L439 col
    P->>U: L439 col().alias
    P->>U: L439 result_net1.groupBy
    P->>U: L439 result_net1.groupBy().agg
    P->>U: L439 result_net1.groupBy().agg().withColumn
    P->>U: L440 sum
    P->>U: L440 sum().alias
    P->>U: L441 sum
    P->>U: L441 sum().alias
    P->>U: L442 first
    P->>U: L442 first().alias
    P->>U: L443 first
    P->>U: L443 first().alias
    P->>U: L444 first
    P->>U: L444 first().alias
    P->>U: L445 sum
    P->>U: L445 sum().alias
    P->>U: L448 col
    P->>U: L448 col
    P->>U: L452 logger.error
    P->>U: L453 log_etl
    P->>U: L455 log_etl
    P->>U: L456 spark.stop
    P->>U: L457 sys.exit
    P->>U: L460 col
    P->>U: L460 new_result.filter
    P->>U: L460 new_result.filter().select
    P->>U: L461 col
    P->>U: L461 col
    P->>U: L461 col
    P->>U: L462 col
    P->>U: L462 col
    P->>U: L462 lit
    P->>U: L462 when
    P->>U: L462 when().otherwise
    P->>U: L462 when().otherwise().alias
    P->>U: L463 col
    P->>U: L463 col
    P->>U: L463 lit
    P->>U: L463 when
    P->>U: L463 when().otherwise
    P->>U: L463 when().otherwise().alias
    P->>U: L464 col
    P->>U: L465 lit
    P->>U: L465 lit().alias
    P->>U: L466 col
    P->>U: L467 col
    P->>U: L468 col
    P->>U: L471 result.unionByName
    P->>U: L473 logger.error
    P->>U: L474 log_etl
    P->>U: L476 log_etl
    P->>U: L477 spark.stop
    P->>U: L478 sys.exit
    P->>U: L481 get_journal_id
    P->>U: L483 print
    P->>U: L484 spark.stop
    P->>U: L485 sys.exit
    P->>U: L487 lit
    P->>U: L487 ppf_postings
    P->>U: L487 ppf_postings().withColumn
    P->>U: L489 final_balanced.unionByName
    P->>U: L491 F.lit
    P->>U: L491 F.to_date
    P->>U: L491 PPF_Posting_df.withColumn
    P->>U: L514 print
    P->>U: L515 read_oracle
    P->>U: L517 print
    P->>U: L518 read_oracle
    P->>U: L520 logger.info
    P->>U: L522 logger.error
    P->>U: L523 log_etl
    P->>U: L524 log_etl
    P->>U: L525 spark.stop
    P->>U: L526 sys.exit
    P->>U: L528 PPF_Posting_df.unionByName
    P->>U: L528 PPF_Posting_df.unionByName().groupBy
    P->>U: L528 PPF_Posting_df.unionByName().groupBy().agg
    P->>U: L528 PPF_Posting_df.unionByName().groupBy().agg().select
    P->>U: L529 col
    P->>U: L529 sum
    P->>U: L529 sum().alias
    P->>U: L530 col
    P->>U: L530 sum
    P->>U: L530 sum().alias
    P->>U: L531 col
    P->>U: L531 sum
    P->>U: L531 sum().alias
    P->>U: L532 first
    P->>U: L532 first().alias
    P->>U: L533 first
    P->>U: L533 first().alias
    P->>U: L534 first
    P->>U: L534 first().alias
    P->>U: L537 PPF_Posting_df.withColumn
    P->>U: L537 PPF_Posting_df.withColumn().select
    P->>U: L539 col
    P->>U: L539 col
    P->>U: L547 concat
    P->>U: L547 concat().alias
    P->>U: L547 processed_df.select
    P->>U: L548 col
    P->>U: L549 col
    P->>U: L550 col
    P->>U: L551 col
    P->>U: L557 print
    P->>U: L558 col
    P->>U: L558 spark.read.format
    P->>U: L558 spark.read.format().load
    P->>U: L558 spark.read.format().load().filter
    P->>U: L559 DecimalType
    P->>U: L559 col
    P->>U: L559 col
    P->>U: L559 col().cast
    P->>U: L559 col().cast().alias
    P->>U: L559 df_gl.select
    P->>U: L560 logger.info
    P->>U: L563 logger.error
    P->>U: L564 log_etl
    P->>U: L567 read_oracle
    P->>U: L569 print
    P->>U: L570 print
    P->>U: L571 col
    P->>U: L571 col
    P->>U: L571 col
    P->>U: L571 col
    P->>U: L571 concat
    P->>U: L571 concat().alias
    P->>U: L571 gl_yesterday.select
    P->>U: L575 spark.createDataFrame
    P->>U: L576 logger.error
    P->>U: L577 log_etl
    P->>U: L579 log_etl
    P->>U: L580 spark.stop
    P->>U: L585 col
    P->>U: L585 spark.read.format
    P->>U: L585 spark.read.format().load
    P->>U: L585 spark.read.format().load().filter
    P->>U: L586 DecimalType
    P->>U: L586 col
    P->>U: L586 col
    P->>U: L586 col().cast
    P->>U: L586 col().cast().alias
    P->>U: L586 df_gl.select
    P->>U: L588 logger.info
    P->>U: L590 logger.error
    P->>U: L591 log_etl
    P->>U: L594 read_oracle
    P->>U: L596 print
    P->>U: L597 col
    P->>U: L597 col
    P->>U: L597 col
    P->>U: L597 col
    P->>U: L597 concat
    P->>U: L597 concat().alias
    P->>U: L597 gl_yesterday.select
    P->>U: L601 spark.createDataFrame
    P->>U: L602 logger.error
    P->>U: L603 log_etl
    P->>U: L604 log_etl
    P->>U: L605 spark.stop
    P->>U: L608 read_oracle
    P->>U: L609 print
    P->>U: L610 print
    P->>U: L611 col
    P->>U: L611 col
    P->>U: L611 col
    P->>U: L611 col
    P->>U: L611 concat
    P->>U: L611 concat().alias
    P->>U: L611 gl_yesterday.select
    P->>U: L616 processed_df.unionByName
    P->>U: L621 logger.error
    P->>U: L622 log_etl
    P->>U: L623 log_etl
    P->>U: L624 spark.stop
    P->>U: L625 sys.exit
    P->>U: L627 combined_df.groupBy
    P->>U: L627 combined_df.groupBy().agg
    P->>U: L627 sum
    P->>U: L627 sum().alias
    P->>U: L629 F.lit
    P->>U: L629 F.to_date
    P->>U: L629 final_aggregated_df.withColumn
    P->>U: L631 DecimalType
    P->>U: L631 col
    P->>U: L631 col().alias
    P->>U: L631 col().alias().cast
    P->>U: L631 final_aggregated_df.select
    P->>U: L639 check_MonthEnd
    P->>U: L642 logger.info
    P->>U: L643 StructType
    P->>U: L643 spark.createDataFrame
    P->>U: L645 logger.info
    P->>U: L647 get_journal_id
    P->>U: L649 print
    P->>U: L650 lit
    P->>U: L650 lit
    P->>U: L650 monthend_posting
    P->>U: L650 monthend_posting().withColumn
    P->>U: L650 monthend_posting().withColumn().withColumn
    P->>U: L651 FCNB_transactions.withColumn
    P->>U: L651 FCNB_transactions.withColumn().select
    P->>U: L651 FCNB_transactions.withColumn().select().withColumn
    P->>U: L653 col
    P->>U: L653 col
    P->>U: L654 F.lit
    P->>U: L654 F.to_date
    P->>U: L654 col
    P->>U: L654 col
    P->>U: L654 col
    P->>U: L654 col
    P->>U: L654 col().alias
    P->>U: L654 concat
    P->>U: L654 concat().alias
    P->>U: L655 dl_df.unionAll
    P->>U: L661 dl_df.groupBy
    P->>U: L661 dl_df.groupBy().agg
    P->>U: L661 dl_df.groupBy().agg().select
    P->>U: L662 sum
    P->>U: L662 sum().alias
    P->>U: L663 first
    P->>U: L663 first().alias
    P->>U: L667 dl_df.withColumns
    P->>U: L667 dl_df.withColumns().select
    P->>U: L668 col
    P->>U: L668 substring
    P->>U: L669 col
    P->>U: L669 substring
    P->>U: L670 col
    P->>U: L670 substring
    P->>U: L673 df_gl_balance_final.cache
    P->>U: L678 df_gl_balance_final.join
    P->>U: L678 df_gl_balance_final.join().select
    P->>U: L678 df_gl_balance_final.join().select().withColumn
    P->>U: L678 df_gl_balance_final.join().select().withColumn().withColumn
    P->>U: L680 broadcast
    P->>U: L685 col
    P->>U: L686 col
    P->>U: L687 col
    P->>U: L688 col
    P->>U: L689 col
    P->>U: L690 col
    P->>U: L694 col
    P->>U: L694 lit
    P->>U: L694 when
    P->>U: L694 when().otherwise
    P->>U: L695 coalesce
    P->>U: L695 col
    P->>U: L695 lit
    P->>U: L699 DecimalType
    P->>U: L699 col
    P->>U: L699 col
    P->>U: L699 round
    P->>U: L699 round().cast
    P->>U: L702 df_converted.select
    P->>U: L715 DecimalType
    P->>U: L715 DecimalType
    P->>U: L715 F.lit
    P->>U: L715 F.to_date
    P->>U: L715 balance_df.select
    P->>U: L715 balance_df.select().withColumn
    P->>U: L715 col
    P->>U: L715 col
    P->>U: L715 col
    P->>U: L715 col
    P->>U: L715 col
    P->>U: L715 col().cast
    P->>U: L715 col().cast
    P->>U: L715 col().cast().alias
    P->>U: L715 concat
    P->>U: L715 concat().alias
    P->>U: L725 date.today
    P->>U: L726 get_etl_date
    P->>U: L726 get_etl_date().strftime
    P->>U: L730 java_import
    P->>U: L731 java_import
    P->>U: L732 spark._jsc.hadoopConfiguration
    P->>U: L732 spark._jvm.FileSystem.get
    P->>U: L736 spark._jvm.Path
    P->>U: L738 log_etl
    P->>U: L741 spark._jvm.Path
    P->>U: L742 fs.exists
    P->>U: L743 fs.mkdirs
    P->>U: L747 fs.create
    P->>U: L748 bytearray
    P->>U: L748 out_stream.write
    P->>U: L749 out_stream.close
    P->>U: L751 logger.info
    P->>U: L752 log_etl
    P->>U: L755 logger.error
    P->>U: L756 log_etl
    P->>U: L769 delete_table_data_by_query
    P->>U: L772 print
    P->>U: L773 spark.stop
    P->>U: L774 sys.exit
    P->>U: L777 write_oracle
    P->>U: L779 logger.info
    P->>U: L780 log_etl
    P->>U: L782 logger.info
    P->>U: L783 log_etl
    P->>U: L784 log_etl
    P->>U: L785 spark.stop
    P->>U: L786 sys.exit
    P->>U: L790 write_oracle
    P->>U: L792 logger.info
    P->>U: L793 log_etl
    P->>U: L795 logger.info
    P->>U: L796 log_etl
    P->>U: L797 log_etl
    P->>U: L799 spark.stop
    P->>U: L800 sys.exit
    P->>U: L803 write_oracle
    P->>U: L805 logger.info
    P->>U: L806 log_etl
    P->>U: L808 logger.error
    P->>U: L809 log_etl
    P->>U: L810 log_etl
    P->>U: L811 spark.stop
    P->>U: L812 sys.exit
    P->>U: L816 write_oracle
    P->>U: L817 logger.info
    P->>U: L819 logger.info
    P->>U: L820 log_etl
    P->>U: L821 log_etl
    P->>U: L822 spark.stop
    P->>U: L823 sys.exit
    P->>U: L828 deltalake_final.write.format
    P->>U: L828 deltalake_final.write.format().mode
    P->>U: L828 deltalake_final.write.format().mode().option
    P->>U: L828 deltalake_final.write.format().mode().option().save
    P->>U: L829 log_etl
    P->>U: L832 deltalake_final.write.format
    P->>U: L832 deltalake_final.write.format().mode
    P->>U: L832 deltalake_final.write.format().mode().save
    P->>U: L833 log_etl
    P->>U: L835 logger.info
    P->>U: L836 log_etl
    P->>U: L837 log_etl
    P->>U: L838 spark.stop
    P->>U: L839 sys.exit
    P->>U: L842 log_etl
    P->>U: L843 log_etl
    P->>U: L848 trickel_feed_func
    P->>U: L850 print
    P->>U: L854 print
    P->>U: L857 spark.stop
    P->>U: L858 exit
    P->>U: L861 main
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
    N0["GLIF_Balance"]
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
    M0[src/Scripts/GLIF_Balance.py]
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
    M13[common/Precheck.py]
    M14[common/processRun.py]
    M15[common/properties.py]
    M16[common/provision.py]
    M17[common/read_write_oracle.py]
    M18[common/sql_deletion.py]
```

## Block Diagram

```mermaid
block-beta
  columns 3
  B0["Read"]
  B1["Transform"]
  B2["Write"]
```
