# One non-project core run, invoked by scripts/vivado_matrix.py.
proc checked_report {file command} {
    if {[catch {uplevel 1 [linsert $command end -file $file]} detail]} {
        error "Report $file failed: $detail"
    }
    if {![file exists $file] || [file size $file] == 0} {error "Empty report $file"}
}

proc stage_reports {dir stage measurement} {
    file mkdir $dir
    checked_report [file join $dir utilization.rpt] {report_utilization}
    checked_report [file join $dir power.rpt] {report_power}
    checked_report [file join $dir timing_summary.rpt] {report_timing_summary -report_unconstrained}
    checked_report [file join $dir check_timing.rpt] {check_timing -verbose}
    checked_report [file join $dir drc.rpt] {report_drc}
    if {$measurement eq "registered"} {
        set outs [get_cells -quiet -hier -filter {IS_SEQUENTIAL && NAME =~ data_o_reg*}]
        set data [get_cells -quiet -hier -filter {IS_SEQUENTIAL && NAME =~ launch_q_reg*}]
        set key [get_cells -quiet -hier -filter {IS_SEQUENTIAL && NAME =~ key_q_reg*}]
    } else {
        set outs [all_outputs]
        set data [get_ports -quiet {data_i*}]
        set key [get_ports -quiet {key_i*}]
    }
    set timing_files [list]
    foreach {category ports} [list data $data key $key] {
        if {[llength $ports] == 0 || [llength $outs] == 0} {continue}
        set paths [get_timing_paths -from $ports -to $outs -delay_type max -max_paths 1]
        if {[llength $paths] == 0} {puts "GATELOCK TIMING MISSING $category"; continue}
        lappend timing_files [list $category [lindex $paths 0]]
        checked_report [file join $dir timing_${category}.rpt] \
            [list report_timing -from $ports -to $outs -delay_type max -max_paths 5]
    }
    set fp [open [file join $dir timing.csv] w]
    puts $fp "path,slack_ns,delay_ns,logic_delay_ns,route_delay_ns,startpoint,endpoint"
    foreach record $timing_files {
        lassign $record category path
        set values [list $category]
        foreach property {SLACK DATAPATH_DELAY LOGIC_DELAY ROUTE_DELAY STARTPOINT_PIN ENDPOINT_PIN} {
            set value N/A
            if {$property in [list_property $path]} {set value [get_property $property $path]}
            if {$value eq ""} {set value N/A}
            lappend values $value
        }
        puts $fp [join $values ,]
    }
    close $fp
    if {[llength [info commands report_methodology]]} {
        checked_report [file join $dir methodology.rpt] {report_methodology}
    }
    if {[llength [info commands report_switching_activity]]} {
        if {[catch {report_switching_activity -file [file join $dir switching_activity.rpt] [get_nets -hier]} msg]} {
            puts "Switching activity diagnostics unavailable: $msg"
        }
    }
    if {$stage eq "route"} {checked_report [file join $dir route_status.rpt] {report_route_status}}
    set f [open [file join $dir primitives.csv] w]
    puts $f "primitive,count"
    set counts [dict create]
    foreach cell [get_cells -hier -filter {IS_PRIMITIVE}] {
        dict incr counts [get_property REF_NAME $cell]
    }
    dict for {kind count} $counts {puts $f "$kind,$count"}
    close $f
}

proc annotate {saif hierarchy stage} {
    if {$saif eq "-"} {return}
    if {[catch {read_saif -strip_path $hierarchy $saif} detail]} {
        puts "GATELOCK SAIF ERROR $stage: $detail"
    } else {
        puts "GATELOCK SAIF READ $stage $hierarchy"
    }
}

proc run_core {manifest out} {
    set out [file normalize $out]
    set f [open $manifest r]
    set fields [split [string trim [read $f]] "\n"]
    close $f
    lassign $fields project top part period xdc saif hierarchy measurement
    set sources [lrange $fields 8 end]
    if {[llength $sources] == 0} {error "Missing synthesis files"}
    set project [file normalize $project]
    set resolved [list]
    foreach src $sources {
        set path [file normalize [file join $project $src]]
        if {![file isfile $path]} {error "Missing HDL: $path"}
        lappend resolved $path
    }
    set xdc [file normalize [file join $project $xdc]]
    if {![file isfile $xdc]} {error "Missing XDC: $xdc"}
    if {[llength [get_parts -quiet $part]] != 1} {error "Part $part is unavailable"}
    puts "Vivado [version -short] | $top | $part | $period ns"
    foreach src $resolved {puts "HDL: $src"; read_verilog -sv $src}
    puts "XDC: $xdc"
    set src_xdc [open $xdc r]
    set constraints [read $src_xdc]
    close $src_xdc
    set resolved [file join $out resolved.xdc]
    set f [open $resolved w]
    puts -nonewline $f [string map [list "set gatelock_period_ns 10.0" "set gatelock_period_ns $period"] $constraints]
    close $f
    read_xdc $resolved
    set_param general.maxThreads 2
    synth_design -mode out_of_context -top $top -part $part
    set metadata [open [file join $out settings.txt] w]
    puts $metadata "version=[version -short]\ntop=$top\npart=$part\nperiod_ns=$period"
    puts $metadata "constraint=$xdc\nmode=out_of_context\nmeasurement=$measurement\nvoltage_temperature=Vivado defaults"
    if {$saif ne "-"} {
        if {![file isfile $saif]} {error "Missing SAIF: $saif"}
        puts $metadata "activity=SAIF ($saif, strip $hierarchy)"
    } else {
        puts $metadata "activity=vectorless; no SAIF was imported"
    }
    close $metadata
    annotate $saif $hierarchy synth
    stage_reports [file join $out synth] synth $measurement
    write_checkpoint -force [file join $out synth.dcp]
    puts "GATELOCK SYNTH PASS $top"
    opt_design
    place_design
    route_design
    annotate $saif $hierarchy route
    stage_reports [file join $out route] route $measurement
    write_checkpoint -force [file join $out route.dcp]
    puts "GATELOCK ROUTE PASS $top"
}

if {[llength $argv] != 2} {
    puts stderr "Usage: vivado -mode batch -source run_core.tcl -tclargs manifest.txt output_dir"
    exit 2
}
if {[catch {run_core {*}$argv} msg opts]} {
    puts stderr [dict get $opts -errorinfo]
    exit 1
}

