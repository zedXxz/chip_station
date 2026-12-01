#!/usr/bin/env bash
# Shell negative fixture. bash -n must reject the incomplete if statement.
if true; then
    printf 'broken\n'
