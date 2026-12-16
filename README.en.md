# TwoEditor

[한국어](README.md) · **English**

TwoEditor is a plain text and Markdown editor for Windows 11 x64. Open two documents side by side, change the zoom in each tab, and pick up where you left off.

**[Download TwoEditor 1.1.0 for Windows 11 x64 (ZIP)](https://github.com/at24hz/TwoEditor-Releases/releases/download/v1.1.0/TwoEditor-1.1.0-Setup-x64.zip)** · [Release notes and SHA-256](https://github.com/at24hz/TwoEditor-Releases/releases/tag/v1.1.0) · [All versions](https://github.com/at24hz/TwoEditor-Releases/releases)

## Choose your language

Press **Ctrl+,** and open **General → Language**. Select **English**, **한국어**, **日本語**, **Русский**, **简体中文**, or **繁體中文**. The interface updates immediately and remembers your choice.

**System default** follows the Windows display language and uses English if that language is unsupported. The installer has its own language selector. Windows controls the language of standard file dialog buttons.

## Edit side by side

The itinerary on the left stays at 100% while the packing list on the right is enlarged to 114%. The status bar shows the zoom of the active tab.

![TwoEditor in dark mode with a Markdown itinerary and a packing checklist open side by side](screenshots/split-dark-en.png)

## Install or update

1. Download the installer ZIP above and extract it.
2. Run `TwoEditor-Setup-x64.exe` and choose the installer language.
3. If the Microsoft .NET 10 Desktop Runtime x64 or Microsoft Edge WebView2 Runtime is missing, follow the prompts to download and install it. This step requires an internet connection.
4. Open **TwoEditor** from the Windows Start menu.

The installer is unsigned. You can compare the ZIP's SHA-256 hash with the value in the release notes. Choose the installer ZIP under **Assets**. The automatically generated source archives contain the distribution page materials only.

## Keyboard shortcuts

| Action | Shortcut |
| --- | --- |
| Open settings | `Ctrl+,` |
| New text or Markdown document | `Ctrl+N` or `Ctrl+Shift+N` |
| Open or save a document | `Ctrl+O` or `Ctrl+S` |
| Toggle Markdown source and formatted view | `Ctrl+Shift+M` |
| Toggle split view | `Ctrl+\` |
| Zoom in, zoom out, or reset the active tab | `Ctrl++`, `Ctrl+-`, or `Ctrl+0` |
| Find or replace text | `Ctrl+F` or `Ctrl+H` |
