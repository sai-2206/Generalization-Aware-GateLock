# Virtual-clock budget for the combinational out-of-context cores.
set gatelock_period_ns 10.0
create_clock -name IO_VIRTUAL -period $gatelock_period_ns
set_input_delay -clock IO_VIRTUAL -max [expr {$gatelock_period_ns * 0.1}] [all_inputs]
set_input_delay -clock IO_VIRTUAL -min 0.0 [all_inputs]
set_output_delay -clock IO_VIRTUAL -max [expr {$gatelock_period_ns * 0.1}] [all_outputs]
set_output_delay -clock IO_VIRTUAL -min 0.0 [all_outputs]

