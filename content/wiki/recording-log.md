# A recording log in Tcl

A useful field log fits on one line per stop. Each line in this example is a Tcl list. Braces keep a place name with spaces together.

```tcl
set log {
    {07:15 {Mill Lane}        rain}
    {07:24 {Railway bridge}   train}
    {07:39 {Lock Four}        water}
    {08:04 {Mill Lane}        bicycle}
}

set visits {}
foreach row $log {
    lassign $row time place sound
    dict incr visits $place
}
dict for {place count} $visits {
    if {$count == 1} {puts $place}
}
```

Paste the block into a Tcl shell. It prints **Railway bridge** and **Lock Four**. Mill Lane drops out because I stopped there twice.

Try adding a second visit to Lock Four. The list gets shorter without changing the loop. For a useful variation, count sounds instead of places by changing the key in `dict incr`.

[Why I started counting visits](/blog/2026-11-07-second-visit)
