# FelisMusic Desktop 1.0.5

## Česky

### Novinky a opravy

- **Srdíčko ve Frontě:** oblíbené skladby mají vedle názvu malé fialové ♥. Indikátor reaguje na změnu hodnocení a zůstává viditelný i u dlouhých názvů.
- **Přehlednější instalace:** ZIP instalátor před instalací zkontroluje potřebné součásti a vypíše chybějící závislosti najednou. Pro Debian a openSUSE Tumbleweed nabídne příkazy k jejich doplnění.
- **Bez kompilace dbus-python:** instalace používá systémový D-Bus modul dostupný ve virtuálním prostředí. Není potřeba doinstalovávat kompilátor ani vývojové knihovny kvůli dbus-python.
- Doplněna kontrola knihovny `libgthread-2.0.so.0`, která chyběla na čistém Tumbleweedu. Chybějící Deno se instaluje oficiálním uživatelským instalátorem.
- Instalace, spuštění a lokální přehrávání ověřené na čistých VM **openSUSE Tumbleweed a Debian 13**.

Ostatní distribuce nejsou blokované: instalátor ověří stejné předpoklady a při jejich splnění pokračuje. Jejich funkčnost však není otestovaná.

### Stažení a aktualizace

- **AppImage:** stáhni `FelisMusic-1.0.5-x86_64.AppImage`, povol jeho spuštění a nahraď starý soubor.
- **ZIP:** rozbal `FelisMusic-1.0.5-linux-installer.zip`. Pro první instalaci spusť `bash install.sh`.
- **Aktualizace ze staršího ZIPu:** zavři FelisMusic a v nově rozbalené složce `FelisMusic-Installer` spusť bez `sudo`:

```bash
bash uninstall.sh && bash install.sh
```

Přihlášení a nastavení zůstanou zachované. Instalátor stáhne aktuální dostupné yt-dlp. Systémové závislosti se instalují samostatně podle vypsaných pokynů.

[Český návod](https://github.com/MiPal666/FelisMusic-Desktop/blob/v1.0.5/README.cs.md)

---

## English

### Features and fixes

- **Hearts in the queue:** liked tracks display a small purple ♥ next to their title. The indicator updates when the rating changes and remains visible with long titles.
- **Clearer installation checks:** the ZIP installer checks prerequisites before installation and lists missing dependencies together. It provides package installation commands for Debian and openSUSE Tumbleweed.
- **No dbus-python compilation:** installation uses the system D-Bus module through the virtual environment. No compiler or development libraries are needed for dbus-python.
- Added a check for `libgthread-2.0.so.0`, which was missing on a clean Tumbleweed installation. Missing Deno is installed using its official per-user installer.
- Installation, startup and local playback verified on clean **openSUSE Tumbleweed and Debian 13** VMs.

Other distributions are not blocked: the installer performs the same prerequisite checks and continues when they pass. These distributions have not been tested.

### Download and upgrade

- **AppImage:** download `FelisMusic-1.0.5-x86_64.AppImage`, make it executable, and replace the old file.
- **ZIP:** extract `FelisMusic-1.0.5-linux-installer.zip`. For a first installation, run `bash install.sh`.
- **Upgrading an existing ZIP installation:** close FelisMusic and run the following in the newly extracted `FelisMusic-Installer` directory, without `sudo`:

```bash
bash uninstall.sh && bash install.sh
```

Your sign-in and settings are preserved. The installer downloads the latest available yt-dlp. System prerequisites are installed separately using the displayed instructions.

[English guide](https://github.com/MiPal666/FelisMusic-Desktop/blob/v1.0.5/README.md)
