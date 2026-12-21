Changelog
=========


4.1.0 - 2026-12-21
------------------

* Added `--hyperlink=URL` and `ansi::hyperlink` (OSC 8 links), and `--cursor-shape[=N]` and `ansi::cursorShape` (DECSCUSR).
* `ansi --reset TEXT` writes the text and newline when the terminal does not support ANSI; it wrote nothing.
* Words are joined like `"$*"`: with a space when `IFS` is unset (they were joined with nothing).
* `ansi::report` reads the answer with one `read`, so echo stays off for the whole answer, and accepts any variable name except its own `ansiReport_*` locals (the answer was lost when the name matched a local).
* `ansi::isAnsiSupported` asks the terminal (when there is no `tput`) only when stdin is a terminal, so it no longer eats piped input or waits a second; it no longer changes `ANSI_REPORT`, hides `tput` errors, and only compares a numeric `tput colors`.
* `ansi --help` works without `PATH`; the help lists `--cht` and `--cbt` and fixes the `--cup` syntax.
* Smaller and faster to load: the option parser is a table and the color table needs no subshells (bundled file 43160 to 35788 bytes).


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
