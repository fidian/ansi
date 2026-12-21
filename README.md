ANSI Code Generator
===================

Add colors, move the cursor and manipulate the screen with ANSI escape codes, from the command line or as a Bash library.

    ansi --green "Tests pass"
    ansi --bold --bg-red --white "Build failed"
    ansi --report-window-chars | cut -d , -f 1    # How many lines the terminal has

Or load the functions into your script:

    . ansi
    ansi::get red ansi::red                  # Like red=$(ansi::red), without a subshell
    ansi::get reset ansi::resetForeground
    echo "This is ${red}red${reset} text"

![](images/headline.png)

Think of it as a curses / ncurses library for Bash, the tricks from DOS's ANSI.SYS, or the highlighter that has always been missing from Bash. It only uses Bash's built-in features.


Demonstrations
--------------

### Colors

![](images/colors.gif)


### --color-table

![](images/color-table.png)


### --color-codes

![](images/color-codes.png)


Installation
============

`ansi` is a single file that works on its own. Install it any of these ways.

**Download.** Put the file somewhere in your `PATH` and make it executable.

    curl -fsSL -o ansi https://raw.githubusercontent.com/fidian/ansi/master/ansi
    chmod 755 ansi
    sudo mv ansi /usr/local/bin/

The old short link, `curl -OL git.io/ansi`, still points at the same file.

**[bpm].** Install the command for your user with `bpm install ansi` (it goes in `~/.bpm/.bin/`). To use the library in a bpm project, add the dependency to your `bpm.ini` file and run `bpm install`:

    [dependencies]
    ansi=^4.2.0

Then load it in your scripts:

    #!/usr/bin/env bash
    . bpm
    bpm::include ansi

    ansi --green "Loaded"

The project's `bpm-modules/.bin/ansi` is the command.

**[bpkg].** `bpkg install fidian/ansi` puts the command in `deps/bin/ansi` (and the library in `deps/ansi/libansi`). `bpkg install -g fidian/ansi` installs the command in `$PREFIX/bin` (`/usr/local/bin` for root, otherwise `~/.local/bin`).


Requirements
------------

* Bash 3.2 or newer.
* Your terminal decides which codes work. `ansi` checks for support with `tput colors` and falls back to asking the terminal when stdin is a terminal. Set `ANSI_FORCE_SUPPORT` to any non-empty value to always write the codes, for example when another program interprets them later.
* [NO_COLOR]: when `NO_COLOR` is set and not empty, colors (foreground, background, 256 and RGB colors, underline colors) and the codes that only reset them (`--reset-foreground`, `--reset-background`, `--reset-underline-color` and the automatic resets) are not written, by the command or the functions. Everything else, such as bold, underline styles and cursor movement, still is. `--reset-color` (SGR 0) is still written because it also resets attributes. `--color-table` and `--color-codes` say colors are off. `NO_COLOR` wins over `ANSI_FORCE_SUPPORT`.
* bpm 2.x when installed with bpm (`bpm=>=2.0.0 <3.0.0` in `bpm.ini`). bpm 1.x installs ansi 3.0.1. Download and bpkg installs do not need bpm.


Files
-----

* `ansi` - The command. It is built from `src/ansi` with `bpm run build` (`bpm bundle`) and has the [sourced] library and `libansi` built in, so it needs nothing else. Run it to run the command; source it to load the functions without running anything.
* `libansi` - The library: the functions and `ANSI_*` variables only. Loading it runs nothing. `bpm::include ansi` loads this file.
* `src/ansi` - The command's entry file: `sourced::isSourced || ansi "$@" || exit $?`.


Upgrading
=========

From 4.1.0 to 4.2.0 nothing needs to change, except: with `NO_COLOR` set, colors are no longer written; reports talk to `/dev/tty` instead of stdin and stderr. New: `ansi::get`, `ansi::isColorSupported`, underline colors and styles, the alternate screen and tab stops.

From 4.0.0 to 4.1.0 nothing needs to change. New: `--hyperlink=URL`, `--cursor-shape[=N]`, `ansi::hyperlink` and `ansi::cursorShape`. See the [changelog](CHANGELOG.md) for the fixes.

From 3.x to 4.0.0:

* Running `ansi`, sourcing the `ansi` file (`. /path/to/ansi`) and `bpm::include ansi` all work as before.
* bpm users need bpm 2 for ansi 4.x. With bpm 1.x, `bpm install ansi` keeps installing 3.0.1 from the registry.
* The functions moved to `libansi`; the `ansi` file is now built from `src/ansi` and `libansi`. If you copied the file into your project, copy the new `ansi` file, which still works on its own.
* `bash < ansi` now runs the command (3.x did nothing).
* `ansi::report` takes an optional fourth argument: the variable that receives the answer. Without it, the answer goes into `ANSI_REPORT` as before. It now returns 1 instead of exiting your shell when the terminal's answer is cut off, and the report options work on Bash 3.2.
* Fixed options: `--insert-char=N`, `--rep=N` and `--reset-ideogram` did not work.

Earlier, in August 2018, the newline handling was reversed to match `echo`: `ansi test` writes "test" and a newline, and `ansi -n test` writes no newline.


Command-Line Usage
==================

    ansi [OPTIONS] [TEXT TO DISPLAY]

Options come first. Option processing stops at the first unknown option and at `--`. Options are applied in the order given. Unless `--no-restore` is used, colors, attributes, the cursor position (after `--save-cursor`) and the cursor visibility (after `--hide-cursor`) are restored at the end. The text is written with a newline unless `-n` is used. `ansi --help` lists every option.


Examples
--------

    # Write "Tests pass" in green on its own line
    ansi --green "Tests pass"

    # Change the terminal's title to the working directory and
    # do not write anything to the terminal.
    ansi --title="$(pwd)" --no-newline

    # Reset the terminal colors, reset to the default font, move the cursor
    # to row 1 column 1, and show the cursor if it was previously hidden.
    # This long line is the same as the --reset option.
    ansi --erase-display=2 --position=1,1 --show-cursor \
        --reset-font --reset-color

    # Find out how many lines the terminal can display
    ansi --report-window-chars | cut -d , -f 1

Need more? Check out the [examples/](examples/) folder.


### Display Manipulation

The short version of these options comes from the command they are implementing.

* `--insert-chars[=N]`, `--insert-char[=N]`, `--ich[=N]` - Insert blanks at cursor, shifting the line right.
* `--erase-display[=N]`, `--ed[=N]` - Erase in display. 0=below, 1=above, 2=all, 3=saved.
* `--erase-line[=N]`, `--el[=N]` - Erase in line. 0=right, 1=left, 2=all.
* `--insert-lines[=N]`, `--insert-line[=N]`, `--il[=N]`
* `--delete-lines[=N]`, `--delete-line[=N]`, `--dl[=N]`
* `--delete-chars[=N]`, `--delete-char[=N]`, `--dch[=N]`
* `--scroll-up[=N]`, `--su[=N]`
* `--scroll-down[=N]`, `--sd[=N]`
* `--erase-chars[=N]`, `--erase-char[=N]`, `--ech[=N]`
* `--repeat[=N]`, `--rep[=N]` - Repeat preceding character N times.
* `--alternate-screen` - Switch to the alternate screen, which full-screen programs use so the scrollback is left alone. Not undone at the end.
* `--normal-screen` - Switch back to the normal screen and its contents.


### Cursor

The short version of these options comes from the command they are implementing.

* `--up[=N]`, `--cuu[=N]`
* `--down[=N]`, `--cud[=N]`
* `--forward[=N]`, `--cuf[=N]`
* `--backward[=N]`, `--cub[=N]`
* `--next-line[=N]`, `--cnl[=N]`
* `--previous-line[=N]`, `--prev-line[=N]`, `--cpl[=N]`
* `--column[=N]`, `--cha[=N]`
* `--position[=[ROW],[COL]]`, `--cup[=[ROW],[COL]]`
* `--tab-forward[=N]`, `--cht[=N]` - Move forward N tab stops.
* `--tab-backward[=N]`, `--cbt[=N]` - Move backward N tab stops.
* `--tab-set` - Set a tab stop at the cursor's column.
* `--tab-clear` - Clear the tab stop at the cursor's column.
* `--tab-clear-all` - Clear all tab stops.
* `--column-relative[=N]`, `--hpr[=N]`
* `--line[=N]`, `--vpa[=N]`
* `--line-relative[=N]`, `--vpr[=N]`
* `--save-cursor` - Saves the cursor position. The cursor is restored after writing the text unless you use `--no-restore`.
* `--restore-cursor` - Restores the cursor position.
* `--hide-cursor` - The cursor is shown again at the end unless you use `--no-restore`.
* `--show-cursor`
* `--cursor-shape[=N]` - 0 or nothing = the terminal's default, 1 = blinking block, 2 = steady block, 3 = blinking underline, 4 = steady underline, 5 = blinking bar, 6 = steady bar.


### Text (Attributes)

All of these are reset at the end unless `--no-restore` is used. The codes are grouped by what turns them off:

* `--bold` and `--faint` can be reset with `--normal`
* `--italic` and `--fraktur` can be reset with `--plain`
* `--underline`, `--double-underline` and `--underline-style=STYLE` are reset with `--no-underline`. `STYLE` is `none`, `single`, `double`, `curly`, `dotted` or `dashed`.
* `--blink` and `--rapid-blink` are reset with `--no-blink`
* `--inverse` is removed with `--no-inverse`
* `--invisible` is changed back with `--visible`
* `--strike` is reset with `--no-strike`
* `--frame` and `--encircle` are reset with `--no-border`
* `--overline` is removed with `--no-overline`
* `--ideogram-right`, `--ideogram-right-double`, `--ideogram-left`, `--ideogram-left-double`, and `--ideogram-stress` are all removed with `--reset-ideogram`
* `--font=NUM` sets the font. `NUM` must be a single digit from 0 through 9. Font 0 is the default font.
* `--underline-color=CODE` (one of 256 codes) and `--underline-rgb=R,G,B` set the underline's color, reset with `--reset-underline-color`.

Underline styles and colors work in kitty, WezTerm, iTerm2, VTE terminals (GNOME Terminal and others), Konsole, foot, Windows Terminal and mintty. xterm and macOS Terminal ignore them.


### Text (Foreground)

These are reset to the default color at the end unless `--no-restore` is used. To preview the colors, use `--color-table`.

* `--black` and `--black-intense`
* `--red` and `--red-intense`
* `--green` and `--green-intense`
* `--yellow` and `--yellow-intense`
* `--blue` and `--blue-intense`
* `--magenta` and `--magenta-intense`
* `--cyan` and `--cyan-intense`
* `--white` and `--white-intense`
* `--color=CODE` lets you use one of 256 codes - preview the codes using `--color-codes`
* `--rgb=R,G,B` sets a specific color


### Text (Background)

These are reset to the default color at the end unless `--no-restore` is used. To preview the colors, use `--color-table`.

* `--bg-black` and `--bg-black-intense`
* `--bg-red` and `--bg-red-intense`
* `--bg-green` and `--bg-green-intense`
* `--bg-yellow` and `--bg-yellow-intense`
* `--bg-blue` and `--bg-blue-intense`
* `--bg-magenta` and `--bg-magenta-intense`
* `--bg-cyan` and `--bg-cyan-intense`
* `--bg-white` and `--bg-white-intense`
* `--bg-color=CODE` lets you use one of 256 codes - preview the codes using `--color-codes`
* `--bg-rgb=R,G,B` sets a specific color


### Text (Reset)

These options force a reset of colors. This is useful if you used `--no-restore` or are correcting the appearance of a misbehaving terminal.

* `--reset-attrib` - Reset all attributes
* `--reset-foreground` - Reset the foreground to default
* `--reset-background` - Reset the background to default
* `--reset-underline-color` - Reset the underline color to default
* `--reset-color` - Reset all color-related settings
* `--reset-font` - Reset the font to the primary font


### Reporting

These send a query to the terminal, which answers as though someone typed something very fast. The query and the answer go through `/dev/tty`, so they work with stdin, stdout and stderr redirected. The result is written to stdout, so `ansi --report-position | cut -d , -f 1` works. Without a terminal (for example under cron or `setsid`) the command fails at once; if the terminal does not answer within 1 second, it fails too. The title and icon answers may end with ST or BEL.

* `--report-position` - ROW,COL
* `--report-window-state` - "open" or "iconified"
* `--report-window-position` - X,Y
* `--report-window-pixels` - HEIGHT,WIDTH
* `--report-window-chars` - ROWS,COLS
* `--report-screen-chars` - ROWS,COLS (this is for the entire screen)
* `--report-icon`
* `--report-title`


### Miscellaneous

* `--color-table` - Display a color table.
* `--color-codes` - Show all of the 256 color codes.
* `--icon=NAME` - Set the icon.
* `--title=TITLE` - Set the title of the terminal.
* `--hyperlink=URL` - Make the text a link to `URL` ([OSC 8]; terminals without support show the plain text). The link ends after the text unless you use `--no-restore`.
* `--no-restore` - Do not issue reset codes when changing colors and saving the cursor. For example, if you use `--green` then the text will automatically be reset to the default color when the command terminates. With `--no-restore` set, the text will stay green and subsequent commands that output will keep writing in green until something else changes the terminal.
* `-n`, `--no-newline` - Do not add a newline at the end.
* `--bell` - Add the terminal's bell sequence to the output.
* `--reset` - Reset all colors, clear the screen, show the cursor, restore the primary font, and move to 1,1.
* `-h`, `--help` - Show the help.


Library API
===========

Load the functions with any of these. None of them runs the command.

    . bpm                     # In a bpm project
    bpm::include ansi

    . ansi                    # The command, when it is in your PATH
    . path/to/ansi            # The command file, anywhere
    . path/to/libansi         # The library file

The functions mostly mirror the command-line options. They write the escape code to stdout, do only their one task and do not reset anything afterwards, so send the reset codes yourself:

    ansi::green
    echo "This is green text"

    # You must manually reset the colors
    ansi::resetForeground

None of the functions check whether the terminal supports ANSI unless noted. They will happily write out ANSI codes even if the terminal will not recognize them.

The variables `ANSI_ESC`, `ANSI_CSI` (ESC `[`), `ANSI_OSC` (ESC `]`) and `ANSI_ST` (ESC `\`) hold the escape sequences the functions use.


### Display Manipulation

* `ansi::insertChars` - Inserts blanks at the cursor, shifting the line right. Takes an optional argument for the number of characters.
* `ansi::eraseDisplay` - Takes an optional argument where `0` is below, `1` is above, `2` is all, and `3` is saved.
* `ansi::eraseLine` - Erase within a line. Takes an optional argument where `0` is right, `1` is left, and `2` is all.
* `ansi::insertLines` - Inserts lines at the cursor. Takes an optional argument for the number of lines.
* `ansi::deleteLines` - Takes an optional argument for the number of lines.
* `ansi::deleteChars` - Takes an optional argument for the number of characters.
* `ansi::scrollUp` - Takes an optional argument for the number of lines.
* `ansi::scrollDown` - Takes an optional argument for the number of lines.
* `ansi::eraseChars` - Takes an optional argument for the number of characters.
* `ansi::repeat` - Takes an optional argument for the number of times to repeat the preceding character.
* `ansi::alternateScreen`, `ansi::normalScreen` - Switch to the alternate screen and back.


### Cursor

* `ansi::up` - Moves the cursor up. Takes an optional argument for the number of lines.
* `ansi::down` - Moves the cursor down. Takes an optional argument for the number of lines.
* `ansi::forward` - Moves the cursor forwards. Takes an optional argument for the number of characters.
* `ansi::backward` - Moves the cursor backwards. Takes an optional argument for the number of characters.
* `ansi::nextLine` - Takes an optional argument for the number of lines.
* `ansi::previousLine` - Takes an optional argument for the number of lines.
* `ansi::column` - Moves to a column. Takes an optional argument for which column.
* `ansi::position` - Moves to a specific position. Takes an optional argument for the rows and columns in the format `R,C`. Both the row and the column are also optional.
* `ansi::tabForward` - Moves forward a number of tab stops. Takes an optional argument for the number of tab stops.
* `ansi::tabBackward` - Moves backward a number of tab stops. Takes an optional argument for the number of tab stops.
* `ansi::columnRelative` - Moves the cursor left or right a number of columns. Takes an optional argument for the number of columns.
* `ansi::line` - Moves the cursor to a specific line. Takes an optional argument for the line number.
* `ansi::lineRelative` - Moves the cursor up or down a number of lines. Takes an optional argument for the number of lines.
* `ansi::saveCursor` - Saves the cursor position.
* `ansi::restoreCursor` - Restores the cursor position.
* `ansi::hideCursor` - Makes the cursor invisible.
* `ansi::showCursor` - Restores the normal cursor to the screen.
* `ansi::cursorShape` - Sets the cursor shape. Takes an optional argument: the number listed for `--cursor-shape`.
* `ansi::tabSet`, `ansi::tabClear`, `ansi::tabClearAll` - Set the tab stop at the cursor, clear it, or clear all tab stops.


### Text (Attributes)

Grouped by the function that turns them off:

* `ansi::bold` and `ansi::faint` can be reset with `ansi::normal`
* `ansi::italic` and `ansi::fraktur` can be reset with `ansi::plain`
* `ansi::underline`, `ansi::doubleUnderline` and `ansi::underlineStyle STYLE` are reset with `ansi::noUnderline`. `STYLE` is `none`, `single`, `double`, `curly`, `dotted` or `dashed`; anything else returns 1.
* `ansi::blink` and `ansi::rapidBlink` are reset with `ansi::noBlink`
* `ansi::inverse` is removed with `ansi::noInverse`
* `ansi::invisible` is changed back with `ansi::visible`
* `ansi::strike` is reset with `ansi::noStrike`
* `ansi::frame` and `ansi::encircle` are reset with `ansi::noBorder`
* `ansi::overline` is removed with `ansi::noOverline`
* `ansi::ideogramRight`, `ansi::ideogramRightDouble`, `ansi::ideogramLeft`, `ansi::ideogramLeftDouble`, and `ansi::ideogramStress` are all removed with `ansi::resetIdeogram`
* `ansi::font` sets the font. It takes an optional argument that must be a single digit from 0 through 9. Font 0 is the default font.
* `ansi::underlineColor CODE` and `ansi::underlineRgb R G B` set the underline color; `ansi::resetUnderlineColor` resets it. See the terminal support above.


### Text (Foreground)

Reset with `ansi::resetForeground`. To preview the colors, use `ansi::colorTable`.

* `ansi::black` and `ansi::blackIntense`
* `ansi::red` and `ansi::redIntense`
* `ansi::green` and `ansi::greenIntense`
* `ansi::yellow` and `ansi::yellowIntense`
* `ansi::blue` and `ansi::blueIntense`
* `ansi::magenta` and `ansi::magentaIntense`
* `ansi::cyan` and `ansi::cyanIntense`
* `ansi::white` and `ansi::whiteIntense`
* `ansi::color` - Takes a required argument of a color code, which is a number from 0 through 255. Preview the codes using `ansi::colorCodes` or running `ansi --color-codes`.
* `ansi::rgb` - Takes three required arguments of the red, green and blue color values. Each are numbers from 0 through 255.


### Text (Background)

Reset with `ansi::resetBackground`. To preview the colors, use `ansi::colorTable`.

* `ansi::bgBlack` and `ansi::bgBlackIntense`
* `ansi::bgRed` and `ansi::bgRedIntense`
* `ansi::bgGreen` and `ansi::bgGreenIntense`
* `ansi::bgYellow` and `ansi::bgYellowIntense`
* `ansi::bgBlue` and `ansi::bgBlueIntense`
* `ansi::bgMagenta` and `ansi::bgMagentaIntense`
* `ansi::bgCyan` and `ansi::bgCyanIntense`
* `ansi::bgWhite` and `ansi::bgWhiteIntense`
* `ansi::bgColor` - Takes a required argument of a color code, which is a number from 0 through 255. Preview the codes using `ansi::colorCodes` or running `ansi --color-codes`.
* `ansi::bgRgb` - Takes three required arguments of the red, green and blue color values. Each are numbers from 0 through 255.


### Text (Reset)

* `ansi::resetAttributes` - Reset all attributes
* `ansi::resetForeground` - Reset the foreground to default
* `ansi::resetBackground` - Reset the background to default
* `ansi::resetUnderlineColor` - Reset the underline color to default
* `ansi::resetColor` - Reset all color-related settings
* `ansi::resetFont` - Reset the font to the primary font


### Reporting

These write a query to the terminal and read its answer, both through `/dev/tty` (or the file in `ANSI_TTY`), so stdin, stdout and stderr may be redirected. They fail (return 1) at once without a terminal, and when the terminal does not answer within 1 second.

* `ansi::report QUERY PREFIX SUFFIX [VARIABLE]` - Helper to query the terminal. Sends `QUERY` after `ANSI_CSI`, reads an answer that starts with `PREFIX` and ends with `SUFFIX`, and stores what is between them in `VARIABLE`. When `SUFFIX` is `$ANSI_ST`, an answer ending with BEL is accepted too (a status query is sent after `QUERY` to find the end). Without `VARIABLE` the answer goes into `ANSI_REPORT`. `VARIABLE` must be a plain variable name (`[a-zA-Z_][a-zA-Z0-9_]*`) that does not start with `ansiReport_` (the function's own locals); anything else returns 1 without querying the terminal. Returns 1 when the answer does not start with `PREFIX` or does not arrive in time.

        if ansi::report 6n "$ANSI_CSI" R position; then
            echo "Row;column: $position"
        fi

* `ansi::reportPosition` - ROW,COL
* `ansi::reportWindowState` - "open" or "iconified"
* `ansi::reportWindowPosition` - X,Y
* `ansi::reportWindowPixels` - HEIGHT,WIDTH
* `ansi::reportWindowChars` - ROWS,COLS
* `ansi::reportScreenChars` - ROWS,COLS (this is for the entire screen)
* `ansi::reportIcon`
* `ansi::reportTitle`

The `ansi::report*` functions write their result to stdout and also leave the raw answer in `ANSI_REPORT`.


### Miscellaneous

* `ansi` - Acts identically to the `ansi` command, without starting a new process.
* `ansi::isAnsiSupported` - Returns true (0) when ANSI is supported: when `ANSI_FORCE_SUPPORT` is set, when `tput colors` reports 8 or more colors, or, without `tput` and when stdin is a terminal, when the terminal answers a device attributes query.
* `ansi::isColorSupported` - Returns true (0) when `ansi::isAnsiSupported` does and `NO_COLOR` is unset or empty.
* `ansi::get VARIABLE FUNCTION [ARGUMENTS...]` - Runs `FUNCTION`, which must be an `ansi::*` function, and stores what it writes in `VARIABLE` instead of writing it. This is `VARIABLE=$(FUNCTION ARGUMENTS)` without starting a subshell, except that trailing newlines are kept. Calls can be nested. Returns `FUNCTION`'s status, or 1 without running anything when `FUNCTION` is not an `ansi::*` function or `VARIABLE` is not a plain variable name (`[a-zA-Z_][a-zA-Z0-9_]*`) or looks like the functions' own locals (`ansi`, a capital letter, then `_` somewhere, such as `ansiGet_target`).

        ansi::get bold ansi::bold
        ansi::get normal ansi::normal
        echo "Some ${bold}bold${normal} text"
* `ansi::colorTable` - Show a table of the standard colors and text attributes.
* `ansi::colorCodes` - Show all of the 256 color codes.
* `ansi::icon` - Set the icon. Takes an optional argument of the icon to set.
* `ansi::title` - Set the title of the terminal. Takes an optional argument of the title to set.
* `ansi::hyperlink [URL [PARAMETERS]]` - Starts a hyperlink ([OSC 8]); the text written after it links to `URL`. Without a URL it ends the link. `PARAMETERS` is optional, such as `id=menu`.

        ansi::hyperlink "https://github.com/fidian/ansi"
        printf 'ansi on GitHub'
        ansi::hyperlink
* `ansi::bell` - Send the bell character to the terminal. The terminal may beep, ding, or produce no sound.
* `ansi::reset` - Reset all colors, clear the screen, show the cursor, restore the primary font and move to 1,1.
* `ansi::showHelp` - Shows the help for the `ansi` command.
* `ansi::colorCodePatch` and `ansi::colorTableLine` - Helpers for the tables. Internal use only.
* `ansi::output` and `ansi::outputColor` - Write a code (to stdout or, inside `ansi::get`, to its variable). Internal use only.

When setting the icon and the title, make sure to quote the value correctly so spaces are sent within the argument.

    # This will not work and instead just sets the title to "Tests"
    ansi::title Tests are running

    # This will work because everything is sent as a single argument
    ansi::title "Tests are running"


Development
===========

    bpm install       # Installs sourced and unittest
    bpm run test      # Runs the tests in test/
    bpm run build     # Rebuilds ansi from src/ansi and libansi (bpm 2.1.0 or newer)

Change `libansi` or `src/ansi`, never the built `ansi` file, then run `bpm run build` and commit both. CI checks that `ansi` is up to date with `bpm bundle --check`.


License
=======

This project is licensed under the MIT license with two additional clauses: the names of the copyright holders may not be used in advertising or to promote the sale or use of the software without prior written permission, and end-user documentation of a redistribution must include the acknowledgment "This product includes software developed by contributors" (or it may appear in the software itself). See [LICENSE.md](LICENSE.md) for the full text.


[bpkg]: https://github.com/bpkg/bpkg
[bpm]: https://github.com/bpm-rocks/bpm
[sourced]: https://github.com/bpm-rocks/sourced
[NO_COLOR]: https://no-color.org
[OSC 8]: https://gist.github.com/egmontkob/eb114294efbcd5adb1944c9f3cb5feda
