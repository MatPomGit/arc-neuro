#!/bin/sh
# Local build of trusted ARC Neuro manuscript sources.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
if [ "${1:-}" != "--terminal" ] && [ ! -t 1 ] &&
   [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] &&
   command -v x-terminal-emulator >/dev/null 2>&1; then
    status=0
    x-terminal-emulator -e "$root/build-pdfs.sh" --terminal || status=$?
    if [ "$status" -ne 0 ]; then
        message="Terminal or PDF build failed (exit $status). Run ./build-pdfs.sh in a terminal to see details."
        printf '%s\n' "$message" >&2
        if command -v notify-send >/dev/null 2>&1; then
            notify-send "ARC Neuro PDF build" "$message" || :
        fi
    fi
    exit "$status"
fi
status=0
if command -v python3 >/dev/null 2>&1; then
    python3 -B "$root/scripts/compile_manuscripts.py" --root "$root" --in-place || status=$?
else
    printf '%s\n' 'ERROR: Python 3 is required.' >&2
    status=1
fi
if [ "$status" -eq 0 ]; then
    printf '%s\n' 'PDF build complete.'
else
    printf '%s\n' 'PDF build failed. Check the errors above.' >&2
fi
if [ ! -t 1 ] && [ "${1:-}" != "--terminal" ] &&
   [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] &&
   command -v notify-send >/dev/null 2>&1; then
    if [ "$status" -eq 0 ]; then
        notify-send "ARC Neuro PDF build" "PDF build complete." || :
    else
        notify-send "ARC Neuro PDF build" "Build failed. Run ./build-pdfs.sh in a terminal for details." || :
    fi
fi
if [ "${1:-}" = "--terminal" ] && [ -t 0 ]; then
    printf '%s' 'Press Enter to close... '
    read -r answer || :
fi
exit "$status"
