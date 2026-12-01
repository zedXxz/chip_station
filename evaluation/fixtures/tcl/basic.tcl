# Basic Tcl fixture for portable runtime and dual-copy behavior testing.
# The procedure performs arithmetic and emits a stable machine-checkable result.
proc calculate {items} {
    set total 0
    foreach item $items {
        set total [expr {$total + $item}]
    }
    return $total
}
set result [calculate [list 1 2 3]]
puts "TCL_BASIC_OK value=$result"
exit 0
