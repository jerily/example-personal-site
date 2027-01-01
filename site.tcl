# The host sources this file once per interpreter, including HTTP workers.
package require ttrek-web-host 0.3.14
package require tpersist-sqlite
package require ttrek-web-wiki 5.1.3
package require ttrek-web-blog 4.1.4
namespace eval ::personal {}

# Native read-only mounts need no account service or editor callbacks.
# Declaring them in app.json would also install registration routes.
proc ::personal::prepare {site initialize} {
    set root [dict get $site app root]
    set db [dict get $site db]
    set templates [dict get $site templates]
    set registry [dict get $site widgets]
    set providers {}
    foreach {kind title} {wiki Notebook blog Journal} {
        set package ttrek-web-$kind
        set ns ::ttrek::web::$kind
        if {$initialize} {${ns}::initdb $db}
        set store [${ns}::create -connection $db -domain example-personal-site -title $title]
        if {$initialize} {${ns}::sync $store [file join $root content $kind]}

        set settings [dict create master_template [dict get $templates layout-base.jinja] \
            ${kind}_show_revisions false ${kind}_include_editor false]
        set options [dict create -store $store -config $settings]
        set mount [::ttrek::web::host::mount_package $package [dict get $site router] \
            [dict create provider $package prefix /$kind options $options]]
        dict set site mounts $package $mount
        $registry register $package [dict get $mount service] -connection $db -templates [dict get $mount templates]
        lappend providers $package
    }
    dict set site elements [::ttrek::web::widgets::catalog $providers]
    return $site
}
