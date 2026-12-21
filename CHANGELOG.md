Changelog
=========


4.0.0 - 2026-12-21
------------------

* Packaged for bpm 2 (`bpm=>=2.0.0 <3.0.0`). bpm 1.x users keep getting 3.0.1.
* The functions moved to `libansi`, which only defines things. The `ansi` command is built from `src/ansi` with `bpm bundle` and has `sourced` and `libansi` built in, so it still works on its own, run or sourced.
* `bash < ansi` runs the command.
* `ansi::report` takes an optional variable name for the answer (default `ANSI_REPORT`), returns 1 instead of exiting when the answer is cut off, and works on Bash 3.2.
* Fixed `--insert-char=N`, `--rep=N` and `--reset-ideogram`.
* Added `bpkg.json`, tests, CI and Dependabot.


2.0.1 - 2019-02-04
------------------

* Bugfix in documentation.
* Fix undefined variable error when using `set -u`.


2.0.0 - 2018-08-25
------------------

* Released as an `bpm` module, but still can be executed as a simple command.
* Can be sourced and exposes functions.
* Include fixes for color tables.


1.1.0 - 2018-06-22
------------------

* Added `--bell` option.
* Namespaced function names so it would not conflict with other modules.
* ANSI detection in the terminal.
* Switched from `echo` to `printf`.


1.0.0 - 2016-09-21
------------------

* First tagged release.
