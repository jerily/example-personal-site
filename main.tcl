#!/usr/bin/env -S ttrek run -- tclsh9.1

set root [file dirname [file normalize [info script]]]
set bootstrap [file join $root site.tcl]
source $bootstrap

set options [::ttrek::web::core::options {--port 8080} {*}$argv]
::ttrek::web::host::serve_app [dict create root $root package example-personal-site \
    title {Alex Rivers} port [dict get $options --port] bootstrap $bootstrap \
    allowed_packages {} prepare_site ::personal::prepare]
