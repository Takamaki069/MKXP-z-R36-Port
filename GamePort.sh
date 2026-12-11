#!/bin/bash
# mkxp-z R36S base launcher (dArkOSen / ArkOS)
# Rename this file and set PORT_NAME + FOLDER below.
# SELECT + START to quit.

PORT_NAME="GamePort"
FOLDER="mkxp"

if [ -d "/roms2/ports" ] && { [ -f "/roms2/ports/${PORT_NAME}.sh" ] || [ -d "/roms2/ports/$FOLDER" ]; }; then
  PORTS_ROOT="/roms2/ports"
elif [ -d "/roms/ports" ]; then
  PORTS_ROOT="/roms/ports"
else
  PORTS_ROOT="$(cd "$(dirname "$0")" && pwd)"
fi

DIR="$PORTS_ROOT/$FOLDER"
LOG="$DIR/mkxp-log.txt"

cd "$DIR" || exit 1

chmod +x ./mkxp-z 2>/dev/null

export LD_LIBRARY_PATH="$DIR:${LD_LIBRARY_PATH:-}"
export SDL_VIDEODRIVER=kmsdrm

[ -f "$DIR/debug.txt" ] && export MKXPZ_SDL_DEBUG=1

: > "$LOG"

./mkxp-z >> "$LOG" 2>&1 &
GAME_PID=$!

if command -v python3 >/dev/null 2>&1 && [ -f "$DIR/exitwatch.py" ]; then
  python3 "$DIR/exitwatch.py" "$GAME_PID" &
fi

wait "$GAME_PID"
RET=$?

printf "\033c"
exit $RET
