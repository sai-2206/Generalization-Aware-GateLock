# Source in an XSim session with power_tb elaborated and debug enabled.
open_saif activity.saif
log_saif [get_objects -r /power_tb/dut/*]
run all
close_saif
quit

