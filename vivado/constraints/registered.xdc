set gatelock_period_ns 10.0
create_clock -name SYS -period $gatelock_period_ns [get_ports clk]
set launch_ports [get_ports -quiet {data_i* key_i*}]
set_input_delay -clock SYS -max [expr {$gatelock_period_ns * 0.1}] $launch_ports
set_input_delay -clock SYS -min 0.0 $launch_ports
set_output_delay -clock SYS -max [expr {$gatelock_period_ns * 0.1}] [all_outputs]
set_output_delay -clock SYS -min 0.0 [all_outputs]

