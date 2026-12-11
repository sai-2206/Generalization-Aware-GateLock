open_vcd sample.vcd
log_vcd [get_objects {/tb_c432_g64/x /tb_c432_g64/golden /tb_c432_g64/good /tb_c432_g64/bad}]
run 16 ns
close_vcd
run all
quit
