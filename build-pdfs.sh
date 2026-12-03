#!/bin/sh
# Local build of trusted ARC Neuro manuscript sources.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
if [ "${1:-}" != "--terminal" ] && [ ! -t 1 ] &&
   [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] &&
   command -v x-terminal-emulator >/dev/null 2>&1; then
    exec x-terminal-emulator -e "$root/build-pdfs.sh" --terminal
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
if [ "${1:-}" = "--terminal" ] && [ -t 0 ]; then
    printf '%s' 'Press Enter to close... '
    read -r answer || :
fi
exit "$status"
