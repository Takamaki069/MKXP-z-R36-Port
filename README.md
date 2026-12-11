# MKXP-z R36 Port

A reusable **mkxp-z base package for running RPG Maker XP games on RK3326-based handhelds**.

This project provides a preconfigured mkxp-z runtime, supporting libraries and a customizable EmulationStation launcher. It is designed to make setting up additional RPG Maker XP game ports easier without having to recreate the engine setup and launcher for every project.

The package includes the engine and runtime dependencies, a configurable launcher, and a shortcut for exiting games using the handheld controls.

The engine has been tested on the supported hardware and operating systems and has already been used as the foundation for other projects, including the **Ao Oni R36 Port**.

## Features

- Preconfigured mkxp-z runtime.
- ARM Linux executable for RK3326-based handhelds.
- Bundled runtime libraries.
- Customizable launcher for individual RPG Maker XP games.
- Supports game data provided as `Game.rgssad` or extracted folders.
- Supports RPG Maker XP RTP assets.
- Select + Start exit shortcut.
- Automatic detection of common Ports directory locations.
- Optional SDL debugging.
- Configurable engine settings through `mkxp.json`.

## Compatibility

The following hardware and operating system combinations have been tested and confirmed working:

| Hardware | Operating System | Status |
|---|---|---|
| R36S  | (d)Ark4Clone / dArkOSen | ✅ Tested |
| R36H Pro Max  | (d)Ark4Clone / dArkOSen | ✅ Tested |
| Other RK3326-based handhelds | Compatible ArkOS / dArkOS variants | Untested |

Other RK3326-based handhelds running compatible ArkOS or dArkOS-based operating systems may also work, but have not been tested.

## Examples of Use

This engine has already been used in other R36 handheld porting projects.

- **Ao Oni R36 Port** – A complete RPG Maker XP game port built using this mkxp-z runtime.

The engine is intended to serve as a reusable foundation for future RPG Maker XP game ports.

## Requirements

- **RK3326-based handheld**, or another compatible device running an ArkOS or dArkOS-based operating system.
- Compatible Linux environment with EmulationStation and the required input-device support.
- An RPG Maker XP game.
- RPG Maker XP RTP, if required by the game.
- Python 3 for the Select + Start exit shortcut.

**Important:** This repository provides the runtime package, not the original RPG Maker XP games or their copyrighted assets. You must supply your own game files.

## Installation

### 1. Copy the package

Copy `GamePort.sh` and the `mkxp` folder into your handheld's Ports directory.

The usual locations are:

- `/roms2/ports/`
- `/roms/ports/`

Your directory structure should initially look like this:

```text
ports/
├── GamePort.sh
└── mkxp/
    ├── mkxp-z
    ├── mkxp.json
    ├── exitwatch.py
    ├── libruby.so.3.1
    ├── libstdc++.so.6
    ├── libgcc_s.so.1
    ├── libgomp.so.1
    └── ...
```

### 2. Add your RPG Maker XP game

Place your game files inside the `mkxp` folder.

Your game should provide:

- `Game.ini`
- `Game.rgssad`, or extracted game data.
- `Graphics/`
- `Audio/`

Some games also require the RPG Maker XP Standard RTP.

The expected structure will look similar to:

```text
ports/
├── GamePort.sh
└── mkxp/
    ├── mkxp-z
    ├── mkxp.json
    ├── Game.ini
    ├── Game.rgssad
    ├── Graphics/
    ├── Audio/
    ├── exitwatch.py
    └── ...
```

### 3. Configure the launcher

The launcher is designed to be reused for different games.

Open `GamePort.sh` and locate these two settings near the beginning:

```bash
PORT_NAME="GamePort"
FOLDER="mkxp"
```

Change them to match your game.

For example, if you are creating a port called Ao Oni:

```bash
PORT_NAME="AoOni"
FOLDER="aooni"
```

Rename the launcher:

```text
GamePort.sh → AoOni.sh
```

Rename the `mkxp` folder:

```text
mkxp → aooni
```

Your final directory structure would then look like:

```text
ports/
├── AoOni.sh
└── aooni/
    ├── mkxp-z
    ├── mkxp.json
    ├── Game.ini
    ├── Game.rgssad
    ├── Graphics/
    ├── Audio/
    ├── exitwatch.py
    └── ...
```

**Important:** The `PORT_NAME` and `FOLDER` settings must match the names you use for your launcher and game folder.

### 4. Launch your game

Return to EmulationStation and open the Ports section.

Your renamed launcher should appear as an entry. Select it to start your RPG Maker XP game.

## Controls

### Exit shortcut

Press:

**SELECT + START**

This combination closes the running game and returns you to EmulationStation.

The shortcut is handled by `exitwatch.py`, which monitors the handheld's input devices.

The exit monitor uses the following input codes:

| Button | Input Code |
|---|---:|
| Select | 704 |
| Start | 705 |

The exit monitor requires Python 3 and access to the handheld's `/dev/input/event*` devices.

If Python 3 or the exit-monitor script is unavailable, the game can still launch, but the shortcut will not be available.

## Configuration

### mkxp.json

The included `mkxp.json` provides the default runtime configuration:

```json
{
    "fontHeightReporting": 0,
    "fontOutlineCrop": true,
    "enableBlitting": false,
    "frameSkip": true,
    "printFPS": false,
    "smoothScaling": 0,
    "pathCache": true,
    "allowSymlinks": true,
    "vsync": false,
    "integerScalingActive": false
}
```

These settings are intended as a general starting point for RPG Maker XP games on the handheld.

## Debugging

The launcher automatically creates a log file:

```text
mkxp/mkxp-log.txt
```

This file captures the engine's output and can be useful when investigating startup problems or game compatibility issues.

For additional SDL debugging, create an empty file named:

```text
debug.txt
```

inside the game's folder.

When this file exists, the launcher enables:

```bash
MKXPZ_SDL_DEBUG=1
```

Remove `debug.txt` to disable the additional SDL debugging.

## Technical Information

### Engine

This package uses [mkxp-z](https://github.com/SaraJLeen/mkxp-z), an implementation of the RPG Maker XP runtime.

The included executable is a **32-bit ARM Linux binary (ARM EABI5)**.

Runtime libraries are bundled alongside the executable, with the launcher configuring `LD_LIBRARY_PATH` to use the local libraries.

### Launcher

The launcher handles:

- Detecting the Ports directory.
- Setting the game directory.
- Configuring the runtime library path.
- Selecting the SDL KMS/DRM video driver.
- Creating the engine log.
- Starting the mkxp-z executable.
- Starting the optional Select + Start exit monitor.
- Returning the exit status after the game closes.

### Directory detection

The launcher checks for the following locations:

- `/roms2/ports/`
- `/roms/ports/`

If neither is available, it falls back to the directory containing the launcher.

## Project Status

**Tested – Working**

The engine has been tested on both supported handhelds, running (d)Ark4Clone and dArkOSen.

It has also been used successfully as the runtime foundation for the [Ao Oni R36 Port](https://github.com/Takamaki069/Aooni-R36-Port).

Individual games may require their own configuration changes, RTP files or compatibility adjustments.

## Credits

- **mkxp-z developers** – RPG Maker XP runtime.
  - [mkxp-z GitHub Repository](https://github.com/SaraJLeen/mkxp-z)
  - [SaraJLeen's Games and Projects](https://saralene.tv/games/)

- **AnubisWithCoffee** – R36S package configuration, launcher integration and exit-monitor implementation.

## License

This repository includes a GNU General Public License v2.0 license file.

See [LICENSE](LICENSE) for the full license text.

## Disclaimer

This is an unofficial community project and is not affiliated with or endorsed by the creators of RPG Maker XP or the original mkxp-z developers.

No original RPG Maker XP games or game assets are included. Users must provide their own legally obtained game files and any required RTP resources.
