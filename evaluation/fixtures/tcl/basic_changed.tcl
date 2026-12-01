# Deliberately changed Tcl fixture used to prove that dual comparison rejects code drift.
proc calculate {items} {
    set total 0
    foreach item $items {
        set total [expr {$total + $item}]
    }
    return $total
}
set result [calculate [list 1 2 4]]
puts "TCL_BASIC_OK value=$result"
exit 0
