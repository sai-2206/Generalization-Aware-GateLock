foreach path $argv {
    set f [open $path]
    if {![info complete [read $f]]} {error "Incomplete Tcl syntax $path"}
    close $f
    puts "Tcl syntax complete: $path"
}
