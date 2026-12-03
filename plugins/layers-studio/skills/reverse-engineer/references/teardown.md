# Tearing down an installed app or platform

Read only. Copy anything you want to inspect into a research folder; back up any setting before changing it; never approve a UAC prompt for the user.

## First: what is it built with?

```powershell
Get-Process <name> | Select Name, Path, Id
Get-CimInstance Win32_Process -Filter "Name='<exe>'" | Select ProcessId, CommandLine
Get-ChildItem (Split-Path (Get-Process <name>).Path) | Select Name, Length
```

| Clue in the folder or process list | Stack | Next |
| --- | --- | --- |
| `msedgewebview2.exe` children with `--webview-exe-name=<exe>` | Tauri or WebView2 | Look for `static\`, bundled html/js; the JS may be inside the exe (Tauri) |
| `resources\app.asar` | Electron | `npx @electron/asar extract app.asar out` |
| `*.dll` with .NET metadata, `*.deps.json` | .NET (WPF, WinUI, MAUI) | ILSpy (`ilspycmd` via `dotnet tool`) to read the code |
| `AppxManifest.xml` under `C:\Program Files\WindowsApps\<Pkg>` | MSIX / Store | Read the manifest: capabilities, startup tasks, protocols, extensions |
| Qt, Flutter, Unity dlls | Native toolkits | Strings and resources only |

Store packages can be read (not changed) in `C:\Program Files\WindowsApps\<Publisher.App>_<ver>_x64__<hash>`. For Seelen, that folder held `static\widgets\*` (every built-in widget's metadata, the best examples there are) and `slu.exe` (its CLI: `restart`, and more under `--help`).

## Source, if it exists

Open-source apps: download the tagged release source (`github.com/<org>/<repo>/archive/refs/tags/<tag>.zip`) into `%USERPROFILE%\dev\_ref\<name>`. Seelen 2.8.12 is there. Search it for the command enum, event names and settings schema; the published npm library (`@seelen-ui/lib`) has the same enums in `node_modules`.

## Settings, data and logs

`%APPDATA%\<app>`, `%LOCALAPPDATA%\<app>` (logs, caches, `EBWebView` storage), `%LOCALAPPDATA%\Packages\<Pkg>\LocalState` for Store apps, `HKCU\Software\<Vendor>`. Diff a settings file before and after flipping one option in the app's UI to learn its schema.

## Windows and messages

- Enumerate top-level windows with their class, title, rect, style and extended style (`EnumWindows` + `GetWindowLongPtr` through `Add-Type` in PowerShell). This is how Seelen's desktop windows were found to have a ~7 px invisible frame and to sit under app windows.
- Spy++ (Visual Studio) or WinSpy++ (portable) to watch window messages.
- UI Automation tree of the live app (names, roles, bounds of every control): `Add-Type -AssemblyName UIAutomationClient` and walk `[Windows.Automation.AutomationElement]::RootElement`, or Accessibility Insights for Windows. Gives exact layout numbers without measuring pixels.

## Files, registry, network

- Process Monitor (Sysinternals, portable): filter by process name; see every file and registry key it reads or writes at startup and when you click.
- Network: Fiddler Classic or mitmproxy for HTTP(S) it calls (weather, lyrics, update checks). Only look at your own traffic.
- Resource Hacker (portable) or 7-Zip to view icons, fonts and dialogs inside an exe. For reference only.

## Live probing of a platform API

When the platform is scriptable (Seelen widgets), write a tiny probe widget or page that calls each command and logs the result, rather than reading docs alone. Record what each one really returns (shapes, units, physical vs logical pixels) in the skill for that platform.
