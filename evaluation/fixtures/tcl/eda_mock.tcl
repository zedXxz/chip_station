# Mocked EDA Tcl fixture. These procs are local stubs, not Innovus validation.
# The flow exercises braced data, command substitution, continuation, and isolated proc execution.
proc set_db {args} {
    return 1
}
proc get_db {args} {
    return [list block_a block_b]
}
proc place_design {args} {
    return 1
}
proc route_design {args} {
    return 1
}
proc run_flow {} {
    set config [list effort high \
        timing_driven true]
    set objects [get_db designs .]
    set placed [place_design {*}$config]
    set routed [route_design]
    puts "EDA_MOCK_OK objects=[llength $objects] placed=$placed routed=$routed"
}
run_flow
exit 0
