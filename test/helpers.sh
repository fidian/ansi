#!/usr/bin/env bash
# Shared helpers for the test files. Sourced by them; not a test file.

# Runs a command and checks that its output is exactly the expected bytes,
# trailing newlines included. Prints both on failure.
#
# $1   - Expected output.
# $2-@ - Command to run.
expectOutput() {
    local actual expected

    expected=$1
    shift
    actual=$("$@"; printf x) || return 1
    actual=${actual%x}

    if [[ "$actual" != "$expected" ]]; then
        printf 'expected: %q\nactual:   %q\n' "$expected" "$actual" >&2

        return 1
    fi
}

# Makes a folder with a fake `tput` that prints the given number of colors.
#
# $1 - Folder to make.
# $2 - Number of colors `tput colors` prints.
makeFakeTput() {
    mkdir -p "$1" || return 1
    printf '#!/bin/sh\necho %s\n' "$2" > "$1/tput" || return 1
    chmod 755 "$1/tput"
}
