# MaciPEAK

![MaciPEAK banner with a mountain peak against a purple sky](docs/macipeak-banner.png)

[Инструкция на русском](README.ru.md)

Build a native macOS `PEAK.app` from your own Windows Steam installation of **PEAK 3.2.0, BuildID 27441198**. The builder supports Apple silicon and Intel. This is an unofficial community project.

## Performance

![+25% FPS more](docs/performance-banner.png)

| Mac | CrossOver | MaciPEAK |
| --- | ---: | ---: |
| MacBook Air M1 | ~40 FPS | ~52 FPS |

Approximate frame rates measured in the airport scene in PEAK 3.1.0.

<details>
<summary>Graphics settings used for the comparison</summary>

| Setting | Value |
| --- | --- |
| Window mode | Windowed |
| Resolution | 1440 × 900 |
| Max FPS | 400 |
| VSync | Off |
| Render scale | Medium |
| Shadow distance | Medium |
| Texture quality | Highest |
| World quality | Medium |
| Ambient occlusion | On |

</details>

![Airport scene in MaciPEAK on a MacBook Air M1](docs/macipeak-airport-m1.png)

*MaciPEAK Airport on M1*

## Get the Windows game files on a Mac

If you have PEAK 3.2.0 (BuildID 27441198) installed on Windows, copy the complete `steamapps/common/PEAK` folder to your Mac or an external drive. If `version.txt` still starts with `3.1.0`, verify the game files in Steam and let the update finish before copying. You can also download the same Windows build directly through Steam on macOS.

1. Open Steam on your Mac and sign in to the account that owns PEAK. To open Steam's **Console** tab, run `open 'steam://open/console'` in Terminal.
2. Enter the following command in the **Steam Console**. It selects the Windows depot and pins the manifest for the supported build. Steam needs about 15.4 GiB for the downloaded files.

   ```text
   download_depot 3527290 3527291 3540734210159906971
   ```

3. Wait for `Depot download complete`. Steam prints the full path to `depot_3527291`. Select that folder in MaciPEAK Builder or pass its path to `sh build.sh --game`. It should contain `PEAK.exe`, `version.txt` and `PEAK_Data`.

## Upgrading from PEAK 3.1.0

Updating the builder leaves your installed game unchanged. Quit PEAK and move the old `PEAK.app` out of `steamapps/common/PEAK` to a backup folder on the same volume. Leave the other files in place. Open PEAK's Library page in Steam to refresh its game information, then build from the complete Windows 3.2.0 folder using either method below. MaciPEAK updates its Steam registration after the new app is built.

## With MaciPEAK Builder

1. Open the [MaciPEAK Builder disk image](https://github.com/TsiFroviK/MaciPEAK/releases/latest/download/MaciPEAK-Builder-macOS.dmg), drag **MaciPEAK Builder** to **Applications**, then open it from Applications.
2. Sign in to Steam on the Mac with the account that owns PEAK and open its Library page. Finish any running Steam games. Allow about 30 GB of free space beyond the Windows files on an APFS or Mac OS Extended volume.
3. Choose the Windows folder containing `PEAK.exe`, then click **Build**. Under **Advanced options**, you can select Apple silicon, Intel, or a universal game for both. The default matches the physical Mac running the builder.
4. MaciPEAK registers the build, then opens Steam or restarts it if it was already running. Choose **Library → PEAK → Play**. The app uses the same build script as the Terminal instructions below.

The builder checks GitHub Releases for updates at startup. You can also choose **Check for Updates…** from the **MaciPEAK Builder** menu. Copy the builder to **Applications** before updating. Choose **Update** to install and restart the builder, **Later** to defer, or **Skip This Version** to stop automatic reminders for that release.

The published builder uses a local signature. If macOS asks for approval on first launch, follow [Apple’s guide to opening downloaded apps](https://support.apple.com/en-us/102445).

If a compatible `PEAK.app` is already in the library, **Build** repairs its Steam registration. To rebuild its files, quit PEAK and first move the old `PEAK.app` from `steamapps/common/PEAK` to a backup folder on the same volume. Leave the Windows game folder and Steam files in place.

## Build on a Mac

1. Get the [supported Windows game files](#get-the-windows-game-files-on-a-mac).
2. Download and unzip this repository. In Terminal, open the directory containing `build.sh`. Choose an APFS or Mac OS Extended destination for the app. For a first build, allow around 30 GB of free space **in addition to** the Windows copy. The build uses Apple's Command Line Tools and an internet connection.
3. For a library install, open Steam on your Mac, sign in to the account that owns PEAK and open its Library page so Steam can cache its game information. Finish any running games, then build from your Windows copy.

```sh
sh build.sh --game "/Volumes/Games/PEAK"
```

The script builds a universal game by default. Add `--arch arm64` for Apple silicon or `--arch x86_64` for Intel.

The default destination is `steamapps/common/PEAK/PEAK.app` in your Steam library. To select an external library, add `--steam-library "/Volumes/Games/SteamLibrary"`. An exFAT drive can hold the Windows input. For the library on that drive, use a mounted APFS disk image and mount it before starting Steam. For a standalone Finder build, pass `--output "/path/to/PEAK.app"` with an existing parent directory.

4. The builder opens Steam after registering the game and restarts any running Steam client. Open **Library → PEAK → Play** in the Steam account that owns the game. The game uses its retail AppID `3527290`. [PEAK on Steam](https://store.steampowered.com/app/3527290/PEAK/)

On first launch, PEAK opens in borderless fullscreen. To play in a window, select **Windowed** under **Settings → Graphics → Window Mode**. The game remembers this choice on later launches.

On macOS, the **Medium** render scale draws the scene at 65% of the selected resolution per axis before Unity STP upscaling. This improves distant lettering while increasing GPU work at this preset.

On macOS 14 or later, the builder asks Gatekeeper to scan the finished game in its installation folder. This moves the initial verification wait into the build. macOS can assess the game again if you move or change it.

### Steam registration and overlay

PEAK's publisher supplies Windows launch options. MaciPEAK adds a macOS launch option to the local Steam catalog for this game and records the installation in your library. Steam can refresh that catalog. If the Play button disappears, or if Steam was busy when the build finished, restore the registration without rebuilding the app. Supply the same `--steam-library` if you selected an external library.

```sh
sh build.sh --register-steam
```

If Steam queues a Windows update after testing PEAK with a compatibility tool such as CrossOver NotProton, turn off the forced tool in **PEAK → Properties → Compatibility**. Run the builder again to restore the native install and restart Steam.

To remove the local registration and keep your built app, run `sh build.sh --unregister-steam` with the same library. For the overlay, launch using the Steam **Play** button and press **Shift+Tab** after the title screen appears. The Steam overlay must be enabled in **Steam → Settings → In Game** and **PEAK → Properties → General**. On the M1, Play launched the arm64 app and successive presses opened and closed Steam's overlay. [Valve's overlay guide](https://help.steampowered.com/en/faqs/view/3978-072C-18DF-FBF9)

## What the builder obtains

MaciPEAK looks for Unity **6000.3.15f1**, revision **c1aa84e375f6**, and the matching Mac Mono support module. Unity Hub is optional. On a clean Mac it downloads the universal Mac player package (about 725 MB) and reads the first 1,032 MiB of the official Editor package. It extracts 30 macOS Mono libraries, verifies each checksum and caches about 20 MiB of libraries. [Unity release and installers](https://unity.com/releases/editor/whats-new/6000.3.15f1)

The builder reuses a compatible Python and C# compiler when available. It can fetch these tools, its Python packages, shader converters, Steamworks.NET, the macOS EOS SDK, Mono.Cecil and Xiph Opus. Apple's installer handles Command Line Tools if they are missing. The game assets and platform SDK downloads stay on the machine doing the build. [Dependency sources and attribution](THIRD_PARTY.md)

Reusable downloads and intermediate shaders go to `.macipeak-cache` in the Steam library root or beside a standalone app. Use `--cache DIR` to move that cache, or `--editor PATH` and `--support PATH` for an existing matching Unity installation or downloaded Unity packages. `--deps DIR` accepts local SDK files, including a compatible `PhotonVoice.unitypackage` for optional WebRTC audio processing. The default voice path uses the Unity microphone and Opus. Run `sh build.sh --help` for all options.

## How the port is built and checked

The builder reads the scenes, materials, shader programs, map archives and managed assemblies from the supplied Windows game. It translates the graphics and compute programs to Metal, applies the render and microphone fixes locally, builds the native compatibility libraries and assembles the app using Unity's macOS player. It checks the selected CPU slices and the app's ad-hoc signature before installation.

To package the builder for Releases, run `sh scripts/package-gui.sh MaciPEAK-Builder-macOS.dmg` on a Mac with Apple's Command Line Tools. The disk image contains the universal builder and its build scripts. You can also pass a `.zip` output path. Packaging works without a copy of PEAK and uses a local signature by default. For a notarized disk image, set `MACIPEAK_SIGN_IDENTITY` to your Developer ID Application identity and `MACIPEAK_NOTARY_PROFILE` to your notarytool keychain profile. The script signs the app and disk image, submits the image to Apple and attaches the ticket. [Apple's notarization guide](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)

The Finder and Dock icon is generated at build time from the icon resources in your copy of `PEAK.exe`.

The port has been tested on a MacBook Air M1. Twelve matched views on `Level_0` and `Level_32` were compared with Windows Direct3D 11. The regular airport boarding flow also loaded `Level_111` under both arm64 and x86_64 via Rosetta 2. Physical Intel hardware and multiplayer voice with a second player have not been verified.

The MaciPEAK build scripts and original compatibility code are available under the [MIT License](LICENSE). Use your own licensed copy of PEAK. Keep the resulting app, your Steam installation and the build cache private. [Third-party notices](THIRD_PARTY.md)
