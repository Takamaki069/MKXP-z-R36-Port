# mkxp-z base package for R36S (dArkOSen / ArkOS)

Reusable template for RPG Maker XP games via mkxp-z.

## Quick start
1. Copy into `/roms2/ports/` (or `/roms/ports/`).
2. Rename `GamePort.sh` → `YourGame.sh` and optionally rename `mkxp/` folder.
3. Edit the top of the script: `PORT_NAME` and `FOLDER`.
4. Put `Game.ini`, `Game.rgssad`, and RTP assets into the game folder.
5. Launch. **SELECT + START** quits.

## Notes
- Default `mkxp.json` uses `enableBlitting: false` and `printFPS: false`.
- Quit uses `exitwatch.py` with dArkOSen key codes Select=704, Start=705.
- Create empty `debug.txt` in the game folder for verbose SDL logging.
