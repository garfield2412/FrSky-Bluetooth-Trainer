Portable Windows x64 preview v0.1.5.

- Bluetooth status messages identify where a connection attempt is delayed and offer troubleshooting steps.
- Check for updates from the top of the Help window. Enable prereleases to include preview builds. Release notes and downloads open in the browser.
- The shorter Help guide keeps its main actions visible in smaller windows. Help is available in English, German and French.
- Bluetooth diagnostics now show the 95th percentile of trainer frame intervals, internal BLE callback-to-vJoy timing and interruption counters.

Extract the Windows-x64 ZIP and run FrSky Bluetooth Trainer.exe. Python is bundled. Install vJoy separately through the setup dialog or from the [BRUNNER vJoy release](https://github.com/BrunnerInnovation/vJoy/releases/tag/v2.2.2.0). Configure device 1 with the axes and buttons you need.

Settings are stored in %LOCALAPPDATA%/FrSky Bluetooth Trainer/config.xml. On first launch, the app can import an existing config.xml beside the EXE.

This preview is unsigned. Windows SmartScreen may display a prompt.

Verification covers the packaged EXE smoke test and the localized update dialog with simulated responses. Physical radio, vJoy and clean-Windows setup were not verified for this release.
