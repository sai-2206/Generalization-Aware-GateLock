open_vcd sample.vcd
log_vcd [get_objects {/tb_c1908_g8/x /tb_c1908_g8/golden /tb_c1908_g8/good /tb_c1908_g8/bad}]
run 16 ns
close_vcd
run all
quit
