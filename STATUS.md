# FelisMusic Desktop – aktuální stav

## Desktop 1.0.5 – uživatelsky přijato, příprava vydání (2026-12-02)

- Převzat desktopový patch felismusic-desktop-srdicko-ve-fronte.patch.
  U názvu skladby ve Frontě se při likeStatus LIKE zobrazí malé fialové ♥.
  Indikátor je pouze informační, ostatní seznamy se nemění. Dlouhý název
  ponechá místo srdíčku; indikátor reaguje na změnu role modelu.
- Ověřeno 9 existujících testů hodnocení. Skutečné QML bez sítě ověřilo
  LIKE/INDIFFERENT/DISLIKE, dlouhý název a živou změnu hodnocení, bez varování.
- Michal potvrdil funkční srdíčko v reálné Frontě. Verze GUI i jádra
  zvýšená na 1.0.5.
- Opraven instalátor po hlášení z Ťapky; SFOS nebyl upraven.
- Výpisy čistých VM: openSUSE Python 3.13.18 má venv/ensurepip/gi/dbus,
  chybí Gst typelib a Deno; Debian 13 Python 3.13.5 má gi/dbus a všech
  pět kontrolovaných Gst elementů, chybí ensurepip a Deno.
- install_check.py agreguje chybějící moduly, Gst typelib/elementy a Deno
  před vytvořením cílového adresáře; nabídne příkazy pro danou distribuci.
  requirements-gui.txt už neinstaluje dbus-python z pip; systémový import
  je povinně ověřený a sdílený přes --system-site-packages.
- Sedm nových testů kontrol prošlo, shell syntaxe a reálná kontrola Kočičky
  také. README CS/EN aktualizované. Připraven testovací ZIP test1 pro čisté VM;
  původní test1 pak prošel kontrolou na obou VM.

- Test1: oba čisté systémy vypsaly očekávané chybějící závislosti.
  Po doplnění na openSUSE selhal závěrečný import Qt na libgthread-2.0.so.0.
  RPM vlastnictví na Kočičce potvrzuje balíček libgthread-2_0-0. Test2
  kontroluje načtení knihovny před instalací; odstraněn neplatný předpoklad
  dostupnosti deno přes zypper, nabízí oficiální uživatelský instalátor.
  Osm testů kontrol prošlo, reálná kontrola Kočičky a shell syntaxe také.

- Michal potvrdil instalaci a spuštění test2 na openSUSE po doplnění
  libgthread-2_0-0 a instalaci na Debianu napoprvé po doplnění předpokladů.
  Na obou VM bez kompilace dbus-python. Michal následně výslovně potvrdil
  přehrávání skladeb na obou VM a schválil přípravu vydání.
- Návody CS/EN popisují i neotestované distribuce: kontrola závislostí platí
  všude, konkrétní balíčkové příkazy jen pro podporované systémy.
- Závěrečná sada: 822 testů OK, 3 D-Bus přeskočené, s ytmusicapi 1.12.3
  načteným pro testy z /tmp; běžné env není změněné. Syntaxe shellu
  a git diff --check OK. Porovnání s test2 potvrdilo nezměněný instalační
  i aplikační kód (35 souborů); finální balík doplňuje dokumentaci.
- Finální ZIP, podklady pro AppImage a dvojjazyčné release notes připravené.
  AppImage 1.0.5 musí Michal sestavit na Debian1. Commit, tag a publikaci
  do GitHub Releases provede Michal.

## Desktop 1.0.4 – uživatelsky přijato, připravené k vydání (2026-11-25)

- Kočička používala yt-dlp 2026.10.26, funkční čerstvá instalace Debianu
  2026.11.23. Starší verze selhávala na JS výzvě přehrávače b485e332
  (`a.addOnDisposeCallback is not a function`). Po aktualizaci Michal potvrdil
  problémový playlist v běžné instalaci i v testovacím AppImage 1.0.3.
- AppImage má připnuté yt-dlp 2026.11.23. GUI a jádro připravené jako 1.0.4.
- O aplikaci ukazuje používanou verzi yt-dlp a u běžné instalace ve venv
  nabízí ruční aktualizaci přes vlastní Python/pip z PyPI. QProcess neblokuje
  GUI, brání dvojímu spuštění, hlásí chyby a po úspěchu vyžaduje restart.
  AppImage ani systémový Python aktualizaci nespustí.
- Doplněné poděkování Kláře (AI), CS/EN překlady a návody.
- Ověření: 814 testů OK, 3 D-Bus přeskočeny při ytmusicapi 1.12.3
  načteném pouze pro testy z /tmp. Hostitelské ytmusicapi 1.12.4 má čtyři
  nekompatibilní starší parserové testy; jejich fixtures zde nejsou měněné.
  Sedm nových testů ověřuje updater bez sítě nebo skutečné instalace balíčků.
  QML CS/EN při 900×600 i 1280×800 bez varování; viditelnost a stavy tlačítka
  ověřené i se simulovaným frozen režimem. Překlady znovu sestavené.
- Michal potvrdil nové O aplikaci i funkční AppImage 1.0.4. V běžné instalaci
  skutečně spustil aktualizaci tlačítkem, viděl výzvu k restartu a po novém
  spuštění se zobrazila nová používaná verze yt-dlp.
- ZIP instalátor navíc výslovně aktualizuje yt-dlp po instalaci požadavků,
  aby starší systémový balíček viditelný přes --system-site-packages nemohl
  pouze uspokojit nepřipnutý požadavek. CS/EN návody uvádějí přesný postup
  aktualizace přes uninstall/install se zachováním konfigurace.
- Commit, tag v1.0.4 a publikaci ZIPu a AppImage provede Michal. SFOS beze změn.

## AppImage 1.0.3 – přijatý pro vydání (2026-11-15)

- Michal potvrdil funkční AppImage 1.0.3 na Debianu a openSUSE, včetně
  zjednodušeného přihlášení a přehrávání. Následně ověřil Cast na Debianu
  a sluchátka s ovládáním přes Bluetooth na openSUSE. MPRIS příkazy byly
  ověřené již dříve. AppImage uživatelsky přijatý jako finální release.
- Builder nyní vytváří FelisMusic-1.0.3-x86_64.AppImage bez experimental;
  aktualizované návody CS/EN. Již otestovaný soubor lze pouze přejmenovat
  a přegenerovat jeho soubor SHA-256, bez změny binárního obsahu.
- Publikaci souboru do GitHub release provede Michal. ZIP zůstává podporovaný.
  Starší zápisy níže zachycují průběh přípravy, nikoli aktuální stav.

## Desktop 1.0.3 – příprava vydání (2026-11-15)

- Michal uložil a odeslal implementaci v commitu 1b97e44 a požádal o release.
  Verze GUI a jádra změněná na 1.0.3, oba návody aktualizované.
- Zjednodušené přihlášení a odstranění hlášky CLI uživatelsky přijato.
  Poslední funkční sada: 807 testů bez selhání, 3 přeskočené; QML CS/EN
  při 1280×800 a 900×600 ověřeno. Samotné verzování ověřeno syntakticky.
- Připraven dist/FelisMusic-1.0.3-linux-installer.zip; obsah a integrita
  ověřeny. Samostatná instalace tohoto ZIPu dosud neotestovaná.
- AppImage zůstává experimentální. Podklady
  dist/FelisMusic-1.0.3-appimage-build-files.tar.gz pro Debian1 zahrnují
  aktuální desktop a packaging, bez env/cache/session. Binární AppImage
  1.0.3 musí být znovu sestaven na Debian1; starý balík 1.0.2 nepřejmenovávat.
  Cast, openSUSE/BT a úplné přenosové/licenční ověření zatím neuzavřené.
- Commit verzování, tag v1.0.3 a publikace čekají na Michala. SFOS beze změn.

## Zjednodušené přihlášení – uživatelsky přijato (2026-11-15)

- Na Michalovu žádost odstraněna zmínka o odhlášení CLI z potvrzovacího
  dialogu (CS/EN). Společné UI platí pro AppImage i příští ZIP; logika
  mazání přihlášení se nemění. Katalogy znovu sestavené.

- Michal schválil variantu se systémovým prohlížečem. Všechny současné
  backendy (Firefox/Chrome/Chromium/Brave/Vivaldi/Edge, native i Flatpak)
  otevírají rovnou Google ServiceLogin s návratem na music.youtube.com.
- Po normálním dokončení procesu se automaticky spustí stávající ověření
  cookies, knihovny a účtu a teprve pak publikace session. Ruční tlačítko
  Převzít přihlášení odstraněno. Zrušení, opožděné signály, dvojí dokončení,
  neúspěšné ověření a nenulový/abnormální exit nesmí přepsat původní účet.
- Texty i sestavené katalogy CS/EN a návody aktualizované. Verze zatím 1.0.2,
  nový stabilní ZIP nevydáván. SFOS nebyl upraven.
- 807 testů bez selhání, 3 D-Bus přeskočeny. Nové regrese: příkazy všech
  12 browser/launcher kombinací, abnormální exit a duplicitní signál; původní
  testy loginu nyní ověřují automatický postup po skutečném ukončení procesu.
  QML při 1280×800 a 900×600 v CS/EN ověřilo stav přihlašování, chybějící
  ruční tlačítko a automatické zavření dialogu po ověřeném úspěchu.
- Michal potvrdil zjednodušený postup přihlášení i odstranění hlášky o CLI
  a schválil commit a push. Samostatné reálné ověření všech ostatních
  prohlížečů/Flatpak variant není doloženo; jejich příkazy pokrývají testy.


## Experimentální AppImage – příprava sestavení (2026-11-15)

- Michal potvrdil na čistém Debian2 spuštění, přihlášení přes Firefox a
  přehrávání. Přímé MPRIS příkazy PlaybackStatus/PlayPause/Next provedly
  očekávané akce. Cast (plánovaný bridge) a openSUSE/BT čekají na test.
  Toto ověření se týká sestavení před zjednodušením přihlášení.

- Michalův další build s fix2 úspěšně prošel offline self-testem i vytvořením
  AppImage. Vznikl dist/FelisMusic-1.0.2-experimental-x86_64.AppImage,
  SquashFS přibližně 199,1 MiB. Původní SIGSEGV se při této sestavovací
  kontrole již neprojevil. appimagetool stáhl continuous type2 runtime.
  Následný test čistého Debian2 je zapsán výše; Cast, openSUSE, BT, seek
  a yt-dlp fallback zůstávají bez úplného uživatelského ověření. Balík
  zatím není připravený k veřejnému vydání.
- Druhý pokus zastavil příliš široký zákaz Qt6Quick3D*: analýza ponechala
  pouze pomocnou libQt6Quick3DUtils.so.6. Kontrola nyní dovoluje přesně tuto
  knihovnu jako binární závislost, ale stále zakazuje renderer/XR i celé
  Quick3D QML moduly a TextToSpeech. Pět testů filtru/politiky prošlo.
  Následující sestavení prošlo, původní SIGSEGV se už neprojevil.
- První Debian1 build se sestavil, ale offline start spadl na SIGSEGV.
  GDB ukázal QtTextToSpeech při vytváření QGuiApplication. Analysis-00.toc
  potvrdil Core/DBus/TextToSpeech ze stejného PySide6; hypotéza směsi
  systémového a wheel Qt se tedy nepotvrdila. Upstream QtQml hook sbírá
  veškeré QML v instalaci, včetně nepotřebného TextToSpeech a Quick3D XR.
  Nový vlastní hook omezuje QML na používané rodiny QtQml/QtQuick, spec
  odmítne návrat speech/Quick3D knihoven. Self-test má flushované fáze a
  faulthandler. Tři počáteční testy filtru prošly; po zpřesnění kontroly
  na fix2 prošlo sestavení i offline start na Debian1.
- ZIP zůstává udržovanou distribucí. Michal připravil dvě čisté Debian 13.7
  GNOME x86_64 VM. Debian1 je sestavovací (Python 3.13.5, glibc 2.41,
  GStreamer 1.26.2), druhá VM zůstává čistá pro test přenositelnosti.
- Na Debian1 ověřeny systémové gi/dbus, playbin/pulsesink/qtdemux/avdec_aac/
  opusdec a importy v .appimage-env: PySide6 6.12.0, PyInstaller 6.22.3,
  ytmusicapi 1.12.3, yt-dlp 2026.10.26 s EJS a PyChromecast 14.0.10.
- packaging/appimage obsahuje onedir spec, runtime hook, AppRun, desktop
  soubor, build.py a offline self-test. Deno 2.9.0 a appimagetool stahuje
  builder z oficiálních vydání a ověří připnuté SHA-256. Mutable URL pro
  appimagetool při změně obsahu bezpečně selže, checksum se nesmí obcházet.
- Pluginy GStreameru se sbírají výběrově; offline self-test kontroluje jejich
  skutečnou cestu uvnitř balíku. Registry je v uživatelské cache, ne v read-only
  AppImage. Qt/QML, překlady, Python metadata a Deno se ověří před zabalením.
- host_process zachytí prostředí před runtime hooky Qt/GI a pro systémový
  prohlížeč/nástroje obnoví původní PATH a LD_LIBRARY_PATH. Aplikace ani její
  Deno o přibalené knihovny nepřijdou. Běžný ZIP používá současné prostředí.
- 799 testů bez selhání, 3 D-Bus přeskočené; nové 3 testy ověřují prostředí
  externích procesů. Syntaxe Python/spec/AppRun a git diff --check prošly.
- Přenosový archiv dist/FelisMusic-1.0.2-appimage-build-files.tar.gz obsahuje
  pouze nové balicí podklady a potřebné desktopové změny pro checkout v1.0.2.
  Sestavení na Debian1 i následné částečné ověření čistého Debian2 jsou
  uvedeny výše. Nejde o veřejně vydaný AppImage.
  Před publikací dokončit kontrolu licencí/zdrojů přibalených závislostí.
  SFOS zůstává beze změn, verze aplikace zůstává 1.0.2.

## Desktop 1.0.2 – oprava detailů interpretů (2026-11-14)

- Po hlášení Bruna Marse porovnána desktopová cesta s ověřenou SFOS opravou
  sestavení 100. Desktopový ytmusicapi 1.12.3 vyvolá KeyError při čtení header
  bezejmenného musicCarouselShelfRenderer; samotná absence skladeb chybou není.
- Nový desktopový artist_compat.get_artist kopíruje klienta i parser a pouze
  při rozpoznávání kategorií vynechá karusely bez klíče header. Původní odpověď,
  sdílený parser a pojmenované sekce/skladby/odběry/radio metadata zachovává.
  Neopakuje síťový požadavek; jiné vady parseru nadále propadají jako chyba.
- Adaptér používá detail interpreta i oba ověřovací kroky změny odběru.
  Debug vypíše jen počet přeskočených karuselů. Prázdné skladby zůstávají
  prázdnou sekcí s možností přepnout na dostupná alba a singly.
- Šest nových regresí používá skutečný instalovaný parser a zahrnuje běžnou
  stránku, chybějící skladby, zachování původního klienta/odpovědi, jiné vady,
  omezený debug i desktopový detail s alby a ověřenou změnou odběru.
  Cílená sada 52 testů prošla. Celá sada: 796 testů bez selhání, 3 D-Bus
  testy přeskočeny. Michal potvrdil funkčnost opravy v desktopové aplikaci.
- SFOS projekt nebyl upraven. QML ani překlady se nemění.
- Verze GUI i jádra 1.0.2, oba návody aktualizované. Připravený instalační
  ZIP 1.0.2 se shoduje se zdroji; samostatný instalační test této verze
  zatím neproběhl. Commit, tag a publikace čekají na Michala.

## Desktop 1.0.1 – připraveno k vydání (2026-11-04)

- Přímá příprava lokálního audia i Cast URL se zachovaným yt-dlp fallbackem,
  dialog O aplikaci a původní výchozí pořadí detailů interpretů.
- Michal ověřil lokální přehrávání, samostatný Cast i skupinu a instalační
  ZIP na openSUSE Tumbleweed i Debianu. Celá sada: 790 testů bez selhání,
  3 D-Bus testy přeskočeny; QML ověřeno.
- Verze GUI a jádra sjednocené na 1.0.1, oba návody aktualizované. Finální
  `dist/FelisMusic-1.0.1-linux-installer.zip` sestaven a obsah ověřen.
  Commit, tag a publikace na GitHubu zatím čekají na Michala.
- Minimalizace do tray zůstává v TODO pro další verzi.

## Příprava instalačního testu 1.0.1-dev

- Michal přijal řazení i Cast na skupině. Minimalizace do tray přidaná do PLAN.md.
- Nový `dist/FelisMusic-1.0.1-dev-linux-installer.zip` obsahuje aktuální
  desktop včetně přímého resolveru, oba návody, licenci a install/uninstall.
  Zachovaná složka FelisMusic-Installer a spustitelnost skriptů.
  Ověřená integrita archivu a shoda všech souborů se zdroji; bez env,
  přihlašovacích údajů, cache či generovaných obrázků. Michal potvrdil
  úspěšný instalační test na openSUSE i Debianu.

## 1.0.1-dev – výchozí původní pořadí

- Detail interpreta nyní ve skladbách, albech a singlech začíná v pořadí
  vráceném YTM (Původní pořadí YTM). Nahraný interpret používá Původní
  pořadí. Tyto volby jsou první v nabídce; výslovně zvolené A–Z, Z–A
  či řazení podle roku se nadále zachovává pro danou sekci.
- Ostatní seznamy již mají jako výchozí Výchozí YTM nebo Nedávno přidané,
  žádné další výchozí A–Z v desktopovém kódu nenalezeno.
- Regresní testy ověřují původní pořadí, výslovné abecední řazení,
  duplicity a přehrávání/frontu. QML ověřeno se skutečným modelem nabídky
  pro skladby/alba/singly i nahraného interpreta: výchozí původní pořadí
  a přepnutí na explicitní A–Z. Celá sada: 790 testů bez selhání,
  3 D-Bus testy přeskočeny. Michal potvrdil funkčnost řazení.

## 1.0.1-dev – samostatný test přímé URL na Castu

- `DirectResolver.resolve()` vrací kandidáty audia odděleně od stahování.
  Lokální cesta používá stejné rozlišení i dosavadní ověřený přenos.
- `tools/probe_direct_cast.py --device "Audio Pracovna"` hledá přesný název
  audio zařízení nebo skupiny. Výchozí dva videoId odpovídají lokálnímu
  testu. Na zvoleném Castu přehraje pět sekund, provede seek na 30 s a
  přehraje dalších pět sekund. Potvrzení sleduje PLAYING a postupující
  pozici; slyšitelný zvuk musí potvrdit Michal.
- Cast sám stahuje přímou URL, bez stažení audia do počítače. Při chybě
  přímého resolveru, LOAD, přehrávání či seeku zkusí původní Cast resolver
  přes yt-dlp. Na konci zastaví obsah patřící testu a odpojí spojení.
  `--yt-dlp-only` umožní srovnání. Log neobsahuje podepsané URL.
- Prošlo 15 testů lokální přímé cesty a 4 nové testy Cast diagnostiky,
  včetně odmítnutí URL a přerušení. Skutečný test na zařízení čeká na Michala.
  Michal následně ověřil dva videoId na Audio Obývák i skupině Music
  se slyšitelným zvukem před i po seeku. Audio Obývák získal URL
  za 0,26 / 0,08 s a rozběhl přehrávání za 3,17 / 1,29 s.
  Music získal URL za 0,19 / 0,09 s a rozběhl přehrávání za 2,79 / 0,89 s.
  Všechny čtyři vzorky prošly přímo, bez fallbacku.

## 1.0.1-dev – integrace přímého resolveru pro Cast

- `get_audio_stream` nejprve získá přímou AAC URL přes InnerTube a při
  chybě se vrací na původní `get_yt_dlp_audio_stream`. Přímá URL nese
  videoId pro případné opakování LOAD a metadata zachovává i cache URL.
- CastController při odmítnutí nebo timeoutu přímého LOAD vyzkouší jednou
  yt-dlp URL se stejnou pozicí, pauzou a metadaty. Odpojení či zrušení
  operace zastaví opakování. Při normálním přehrávání se opakovaný LOAD
  chrání stejným transportním zámkem a kontrolou generace jako první LOAD.
  Příprava URL probíhá mimo tento zámek, aby Stop zůstal dostupný.
- Stejný postup obslouží běžné přehrávání, přednačtené URL a přepojování
  mezi lokálním výstupem, samostatným Castem a skupinou. Audio stahuje Cast.
- Diagnostika přidává `cast.direct_ready`, `cast.direct_fallback` a
  `cast.direct_load_fallback`. Obsah omezený přihlášením používá yt-dlp.
- Prošlo 95 dosavadních Cast testů a 12 nových regresí. Nové testy
  pokrývají cache, fallback, pauzu/pozici při přepnutí a Stop během
  přípravy náhradní URL. Neúspěšný fallback přednačtené přímé URL již
  znovu neopakuje celý přímý pokus. Michal ověřil integraci v GUI na
  samostatném zařízení i skupině Music, včetně slyšitelného přehrávání.
  Skupinový log `/tmp/felismusic-direct-cast-gui.log` obsahuje devět
  přímých URL za 0,151–0,261 s, čtyři přechody na yt-dlp a žádné
  `audio.failed`, tracebacky ani fallbacky po odmítnutí přímého LOAD.
- Závěrečná celá sada proběhla bez selhání, 790 testů, 3 testy vyžadující
  izolovaný D-Bus byly přeskočeny.

## 1.0.1-dev – O aplikaci

- Horní Info otevírá nabídku Informace o skladbě / O aplikaci.
  O aplikaci je dostupné i před zahájením poslechu. Dialog obsahuje
  ikonu, název, skutečnou běžící verzi, popis podpory Cast, licenci
  GPL-3.0-or-later a odkazy na projekt a Issues na GitHubu.
- České a anglické texty doplněny do katalogů včetně sestavených QM.
  Sedm testů překladů prošlo. Skutečné QML otevření přes akci nabídky
  ověřeno v obou jazycích při 1280 × 800 a 900 × 600.
  Michal potvrdil QML i překlady; uloženo v commitu `8a17638`.

## 1.0.1-dev – přímá příprava lokálního audia

- Lokální přehrávání a přednačítání nejdřív zkouší anonymní InnerTube PLAYER
  přes nový modul `direct_audio.py`. Diagnostický skript používá tentýž modul.
  Celá skladba se stále připravuje do souboru pro GStreamer a seek.
- Při selhání přímé cesty se volá původní yt-dlp se stávajícími cookies,
  hlavičkami a preferencí formátů. Přímý transport podporuje HTTPS/IPv4;
  prostředí s nastavenou HTTP proxy přejde rovnou na transport yt-dlp.
  Anonymně nedostupné nahrávky a omezený obsah řeší také fallback.
- Každé stahování má vlastní dočasný soubor. Do cache se předává až po
  kontrole velikosti a případného HTTP rozsahu a atomickém přejmenování.
  Přerušení po Stop, nové skladbě nebo ukončení aplikace odstraňuje částečný
  soubor a nespouští fallback. Kontroly jsou mezi síťovými kroky a bloky dat;
  probíhající blokující síťové volání má timeout 5 s, příprava má limit 30 s
  kontrolovaný mezi těmito kroky. Soubory nad 256 MiB řeší yt-dlp.
- Cast používá původní resolver. Přímý PLAYER byl ověřen pro stažení na
  počítači; přehrání této URL samotným Cast zařízením zatím ověřené není.
- Diagnostika `--debug` přidává `audio.direct_begin`,
  `audio.direct_ready` a `audio.direct_fallback`, bez URL a přihlašovacích údajů.
- Celá sada proběhla bez selhání, 772 testů, 2 D-Bus přeskočeny.
  Devět nových testů ověřilo přímý přenos, úklid po chybě a zrušení,
  omezený obsah, proxy, lokální přehrávání, přednačítání a přechod na fallback.
  Michal následně potvrdil přehrávání v GUI včetně Castu, subjektivně rychlejší
  start skladeb. Log `/tmp/felismusic-direct-gui.log` obsahuje šest úspěšných
  přímých příprav za 0,353–1,074 s a sedm použití lokální cache.
  Tři požadavky přešly na yt-dlp; jeden byl zrušen
  (`AudioPreparationCancelled`), dva dokončily přípravu za 4,428 / 5,494 s.
  Cast měl sedm zásahů do cache URL; při chybějící připravené URL trvala
  příprava a přijetí výstupem přibližně 3,93–5,32 s.
  Na konci logu byla výjimka destruktoru dbus-python BusName po zavření
  D-Bus spojení. Úklid MPRIS nyní uvolňuje BusName před zavřením spojení
  a opakované close je bezpečné. Cílený offline test ověřil pořadí
  destruktoru a zavření. Následný log
  `/tmp/felismusic-direct-gui-final.log` po ukončení GUI již neobsahuje
  traceback ani D-Bus výjimku, proces GUI neběží. Příprava první skladby
  přes fallback trvala 5,403 s, následující přímé přednačtení 0,511 s.
  Izolovaný D-Bus nelze ve Work spustit kvůli zákazu vytvoření socketu.

## 2026-11-04 – ověření přímého InnerTube resolveru

- Referencí je `/home/michal/src/FelisMusic-SFOS/MIGRATION.md` a
  `tools/probe_direct.py` ze Sailfish projektu. Přímý PLAYER s klientem
  visionOS má na Jolle ověřený přenos jedné skladby. Michal v navazujícím
  předání potvrdil i slyšitelný zvuk při obou pokusech.
- Desktopový `tools/probe_direct_audio.py` měří anonymní přímý PLAYER,
  úplné stažení a volitelně pět sekund přehrávání. Při chybě resolveru nebo
  přenosu se vrací na yt-dlp se stejnou preferencí audio formátů jako desktop.
  Přepínač `--yt-dlp-only` umožní porovnání; opakované `--video-id` zkouší
  různé skladby. Soubory jsou dočasné, log neobsahuje podepsané URL ani cookies.
- Šest offline testů pokrývá výběr formátů, úspěch přímé cesty, návrat na
  yt-dlp, přenos neúplného audia, selhání fallbacku a přerušení uživatelem.
  Přímá větev ve Work selhala při DNS; yt-dlp fallback skutečně připravil
  soubor za 23,92 s od požadavku. Work používá HTTP proxy, kterou přímý
  diagnostický transport nepřebírá. Toto měření proto neporovnává rychlost
  obou cest. GUI zatím používá vydanou cestu přes yt-dlp.
- Michalův desktopový test dvou skladeb, každá dvakrát, získal pro
  `ojvldIzbaMo` přímý soubor za 0,57 / 0,33 s a kladnou pozici přehrávače
  za 0,97 / 0,44 s. Samostatné yt-dlp mělo 8,52 / 8,93 s do kladné pozice.
  U `b-OLFNSSYco` přímá cesta odmítla oba kodeky a fallback dokončil
  přípravu i rozběh přehrávače, 8,48 / 6,92 s. Samostatné yt-dlp mělo
  7,87 / 8,04 s. Diagnostika doplněna o HTTP stav a číselný Content-Range,
  aby rozlišila odmítnutí serverem a vlastní kontrolu rozsahu souboru.
- Opakovaný test `b-OLFNSSYco` prošel přímo. HTTP 206, rozsah
  0–4664685 / 4664686 a délka celého souboru odpovídaly metadatům.
  Soubor byl připraven za 1,57 s, přehrávač postoupil za 1,82 s.
  Michal potvrdil slyšitelný zvuk u obou skladeb v předchozích testech
  i u tohoto opakování. Příčinu předchozího odmítnutí nemáme zachycenou;
  pozdější úspěch ji neurčuje. Ověřená přímá cesta i funkční fallback
  umožňují navázat integrací pro lokální přehrávání a přednačítání.
  Anonymní test nepotvrzuje přístup k nahranému nebo omezenému obsahu
  ani přehrání URL na Cast zařízení.

Spuštění s krátkým poslechem dvou různých skladeb

```bash
cd /home/michal/src/FelisMusic && env/bin/python tools/probe_direct_audio.py --video-id ojvldIzbaMo --video-id b-OLFNSSYco --play
```

Porovnání stejného obsahu přes yt-dlp

```bash
cd /home/michal/src/FelisMusic && env/bin/python tools/probe_direct_audio.py --video-id ojvldIzbaMo --video-id b-OLFNSSYco --play --yt-dlp-only
```

## Doladění GUI – ikona FelisMusic

- Schválený motiv převedený do SVG. Stejná ikona se načítá jako ikona aplikace a zobrazuje se pod Frontou v postranním panelu. Panel zmenšuje obrázek podle volné výšky.
- Ověřeno vykreslení ikony v Qt při 16, 32 a 64 px a v QML při velikostech okna 1280 × 800 a 900 × 600. Identifikátor aplikace pro budoucí spouštěč je felismusic. Michal ověřil motiv pod Frontou, v titulku okna i v panelu KDE. Ikona v nabídce aplikací se ověří se spouštěčem.

## Doladění GUI – název přehrávané skladby a informace

- Název ve spodní liště dostává více místa v širším okně a při zkrácení se zobrazí celý po najetí myší. V testu při šířce okna 1280 px vzrostla šířka názvu ze 159 na 185 px, při 1600 px z 246 na 327 px.
- Dialog má název, interpreta a album vedle obalu. Pod nimi jsou délka, hodnocení a údaje o frontě. Posouvání zůstává dostupné pro delší obsah.
- Ověřeno v QML v češtině i angličtině při šířkách 900, 1280 a 1600 px. Běžný dialog včetně názvu fronty se vešel při výšce okna 600 px. Sedm testů překladů prošlo. Michal ručně ověřil a schválil.

- Michal ověřil v KDE společnou bublinu „Skladba — Interpret · Album“ při zkrácení některého z řádků spodní lišty.

## Doladění GUI – hlavička detailů

- Horní řazení Knihovny se v detailu skryje a po návratu se zobrazí s původní volbou. Ověřeno v QML v češtině i angličtině a ručně Michalem.

- Společná hlavička s menším tlačítkem Zpět, obalem podle dostupnosti a nabídkou Akce u názvu. Když se název s nabídkou nevejdou vedle sebe, nabídka přejde na další řádek. Řazení interpreta má popisek Řadit podle.
- Ověřeny QML detaily alba, interpreta, playlistu, nahraného alba a nahraného interpreta v češtině i angličtině, včetně dlouhého názvu, otevření nabídky a tlačítka Zpět. Prošlo sedm testů hlaviček a sedm testů překladů.
- Po ručním testu opraveno předčasné zkracování názvů podle měřené šířky textu. Skladby, Nahrané skladby i přehled playlistů používají nad seznamem stejnou pojmenovanou nabídku Akce. Třítečkové nabídky jednotlivých řádků jsou oddělené.
- QML převádí seznam interpretů na pole před filtrováním. Podcastové seznamy SE a RDPN mají vlastní API volání, běžné podcasty používají původní volání. Regresní test pokrývá i prázdný seznam SE. Michal potvrdil funkčnost po opravách.

- Podle následné vizuální připomínky má společné tlačítko Akce výšku 28 px, písmo 11 px a větší odstup od názvu. QML ověřeno v češtině i angličtině včetně otevření nabídek. Michal vzhled ručně ověřil a schválil.

## Doladění GUI – akce Oblíbené hudby

- Přímá tlačítka Přehrát náhodně a Spustit mix, doplněný popisek Řadit podle. Původní podmínky dostupnosti akcí zachovány.
- QML ověřeno v češtině i angličtině při šířkách 900, 1280 a 1600 px. Tlačítka jsou při načítání viditelná a neaktivní, po načtení předávají správné režimy simulovanému backendu. Michal ručně ověřil.

## Doladění GUI – řazení Knihovny

- Společný přepínač všech sekcí má popisek „Řadit podle“ / „Sort by“. Vpravo vedle záložek, pokud se vejde, jinak vpravo pod nimi. Volby a obsluha řazení zachovány.
- Ověřeno v QML v obou jazycích při šířkách 900, 1280 a 1600 px, včetně přechodu zpět na 900 px a zobrazení volby A–Z ve všech sekcích. Sedm testů překladů prošlo. Michal ručně ověřil.

## 0.3.100-dev – anglický katalog a výchozí jazyk

- Anglický katalog obsahuje všech 490 aktivních položek. Oba sestavené katalogy jsou součástí aplikace a při spuštění nepotřebují Qt Linguist.
- Ověřen skutečný start QML bez přihlášení k YouTube Music v rozměrech 900×600 a 1280×800. Čeština s preferencí `cs:en`, britská angličtina, angličtina s českým číselným locale a anglický výchozí text pro nepodporované francouzské prostředí. Kontrolovány počty 0, 1, 2, 4, 5 a 21.
- Regresní test porovnává sestavený anglický katalog se zdrojovým inventářem včetně množného čísla. Celá sada: 753 prošlo, 2 testy D-Bus přeskočené. Po doplnění názvu rádia interpreta znovu prošly cílené testy překladů a přehrávání interpreta.
- Michal potvrdil ruční ověření angličtiny a návratu do češtiny. Na jeho podnět je angličtina výchozí, pokud žádný preferovaný jazyk nemá použitelný katalog. Michal ověřil francouzské nastavení i návrat do češtiny. Uloženo v b939c79.

## 0.3.99-dev – překlady, krok L4, ručně ověřeno

- Překladové šablony pro hlášky přihlášení a Castu, playlistových operací, chyb vyhledávání a dalšího načítání. Část technických detailů z knihoven a standardní texty Qt mají vlastní zdroje.
- Qt numerus pro české tvary počtů skladeb a položek. Stejné české tvary bez katalogu. Úpravy informačních pruhů v Knihovně, Oblíbené hudbě, detailech a Frontě.
- Katalog 476 aktivních textů. V načteném QML ověřeny počty 0, 1, 2, 4, 5 a 21 v rozměrech 900×600 a 1280×800 bez katalogu, s českým katalogem a se zkušební angličtinou. Anglický katalog se zatím nedodává.
- Automatická sada: 754 testů, 752 prošlo a 2 D-Bus byly přeskočené. Po doplnění podpory počtů z API předaných jako řetězec ověřeny karty playlistů pro číselné i textové vstupy.
- Michal potvrdil, že ruční ověření L4 proběhlo v pořádku. Uloženo v 0b37a75.

## 0.3.98-dev – překlady, krok L3: nabídky a přímé stavové hlášky, ručně ověřeno

- L2 uložené v 52cc8d6. Michal potvrdil zavřenou aplikaci a povolil pokračování. Bez skutečného EN katalogu; české výchozí texty zachované.
- Označené zbývající pevné položky nabídek skladeb/kolekcí a hromadných akcí, hodnocení, popisky typů a ovládání, tooltipy a statické nápovědy/bannerové věty. Doplněné i dříve neoznačené ASCII popisky některých dialogů. Interní názvy rolí, akce, IDs, LIKE/DISLIKE a ostatní stavy se nemění. QML šablony pro Připojeno, Vybráno a Výstup vloží hodnoty přes .arg().
- Přímé _set_status hlášky používají QCoreApplication.translate se stabilním kontextem BackendBridge. F-stringové stavy převedené na celé věty s pojmenovanými parametry (skladba/účet/výstup, počty hledání/kolekcí/fronty, doplnění Mixu a enqueue). Překládané jsou také odvozené zobrazované labely, nikoli jejich strojové klíče. Hlásky dodané jako message z API úloh a ostatní chyby/přihlašovací texty jsou další krok.
- Katalog 287 textů (182 nových oproti L2). Zachováno dnešní české znění včetně dosavadních počtových tvarů; úplné numerus řešení a zbývající skládané bannery následují samostatně.
- Čtyři nové testy s reálně sestaveným zkušebním EN katalogem: příprava/přehrávání/Stop a nepřekládaný název s {count}/%1/Chyba; počty 0/1 v hledání všech tří rozsahů a neměnné query/scope; enqueue next/append s přesnými výskyty a zachovaným audiem/pozicí; přeložený popisek knihovny a nedotčený název skladby. Prošly samostatně i v celé sadě: 752 testů, 750 prošlo, 2 D-Bus přeskočené.
- Main.qml offscreen 900×600/1280×800 bez překladu i s dočasným zkušebním katalogem: menu skladeb/hodnocení/fronty, hromadný výběr, celé šablony s uživatelským %1/{name}, zachování audia. Navíc nabídky editace/smazání kolekce bez zápisu, skutečný callback přesunu výskytu při zachování aktuální skladby, explicitní hodnocení se správným API klíčem, handoff na simulovaný Cast a Stop. Metadata a ID zachované; malá česká nabídka vizuálně zkontrolovaná.
- Strojová revize: po odebrání překladových obalů a normalizaci tří QML šablon je QML shodné s předchozí verzí; AST backendu po normalizaci argumentů _set_status a hodnot display-labelů shodné s předchozí verzí. Žádný zásah do ostatní řídicí logiky. Extrakce katalogu a git diff --check bez chyb; po posledních 12 čistě statických QML obalech znovu prošla celá QML kontrola.
- Michal potvrdil, že ruční ověření L3 v aplikaci proběhlo v pořádku. Uloženo v 8ccc852.

## 0.3.97-dev – překlady, krok L2: dialogy a nezávislá barva chyby, Michalem přijato

- L1 a oprava hledání uložené v 3d171a4. Michal potvrdil zavřenou aplikaci a povolil další krok. Čeština i automatický výběr prostředí zůstávají výchozím chováním; skutečná angličtina se stále nedodává.
- Označené pevné texty dialogů Castu, přihlášení/odhlášení, nového/editace/smazání/uložení playlistu, hromadného odebrání a informací o skladbě. TextRole/valueRole, IDs, privacy stavy, playlistová data ani akce tlačítek se nemění. Katalog nyní 105 různých textů (59 nových).
- Počet vybraných skladeb a potvrzení hromadného odebrání používají celé qsTr šablony s %1/%2 místo skládání částí věty. České výsledné znění zachované, včetně dosavadního množného čísla; pokrytí všech numerus pravidel je pozdější samostatný krok. Uživatelský název se vloží až jako poslední parametr a jeho obsah se nepřekládá.
- Backend má statusIsError (notify statusChanged), _set_status ukládá explicitní příznak i při stejném textu a nový normální status jej resetuje. Obecná chyba načítání příznak nastaví a samotný text je označený k překladu. QML používá příznak pro barvu místo status.indexOf("Chyba"). Například jméno skladby obsahující Chyba už nesignalizuje chybu.
- Čtyři nové regrese: přeložená chyba bez českého klíčového slova, normální skladba se slovem Chyba, reset chybového příznaku již během nového hledání, notify při změně závažnosti stejného textu. Prošly samostatně i v celé sadě 748 testů: 746 prošlo, 2 D-Bus přeskočené.
- Skutečný Main.qml offscreen v 900×600/1280×800 bez katalogu i s dočasným zkušebním katalogem: otevírání/zavírání dialogů výstupů, účtu a playlistů, metadata skladby, zrušení smazání bez zápisu, výběry soukromí s neměnnými PRIVATE/UNLISTED/PUBLIC, počet více vybraných a potvrzovací šablona s názvem obsahujícím %1. Zachované uživatelské názvy/popisy, audio/fronta/pozice; žádná simulovaná zapisovací API akce při rušení. V QML potvrzená červená chyba i při anglickém textu a šedý běžný stav se slovem Chyba. Malý český dialog vizuálně zkontrolovaný, QML bez chyb.
- Revize změn Main.qml potvrdila pouze překladové obaly, dvě šablony, testovací objectName statusu a novou vazbu barvy, bez změn akcí. Extrakce katalogu a git diff --check prošly. Dokumentace překladů aktualizovaná.
- Michal 2026-11-03 potvrdil skutečný test L2: vše česky a srozumitelné. L2 a 0.3.97 přijaty a připravené ke commitu. Potom pokračovat další sadou textů backendu a zbylých nabídek, teprve pak kompletní angličtina.

## 0.3.96-dev – prázdné hledání v Knihovně, Michalem přijato

- Michal dodal bezpečný výpis skutečné odpovědi pro Skladby/Alba/Interprety: tři tabs, selected=true na druhé, ta obsahuje itemSectionRenderer/messageRenderer; první a třetí jsou pouze reload placeholders s continuations a bez contents. Upstream filtr nutí parser číst první tab, takže vzniká KeyError v navigation.py. Nejde o síťové selhání ani o pouhé přejmenování hlášky.
- Nový search.py na mělké kopii API klienta upraví pouze pořadí tabs v odpovědi filtrovaného hledání Knihovny (songs/albums/artists), aby původní parser četl serverem označený selected tab. Nemění sdílenou metodu klienta, vstupní response ani instalovaný ytmusicapi. Zbytek parsování/stránkování provádí původní API, další požadavky nepřidává. Backend používá tento adaptér při hledání; katalog/Nahrané/nefiltrují se stávající přímou cestou.
- Žádné chytání KeyError jako prázdného úspěchu. Poškozená odpověď, nejednoznačná volba či síťová chyba zůstávají chybou. Úspěšný prázdný výsledek běžně nastaví nulový model; žádný nový prázdný banner ani dialog. Předchozí výsledky zmizí, audio/fronta/pozice se nemění.
- Sedm nových regresí s reálným instalovaným SearchMixin parserem: skutečná prázdná struktura pro všechny tři filtry (přímý upstream prokazatelně selže, adaptér vrátí []); vybraný tab s výsledky místo katalogových řádků; continuation přes původní parser; selected tab již první/legacy single tab; katalog/Nahrané/nefiltrující hledání beze změny; poškozené/nejednoznačné/síťové chyby se nepotlačí; backend vyčistí staré výsledky bez errorOccurred při zachovaném audiu. Prošlo samostatně i v celé sadě: 744 testů, 742 prošlo, 2 D-Bus přeskočené.
- Main.qml offscreen 900×600/1280×800 s toutéž strukturou: prázdné Skladby/Alba/Interpreti bez dialogu a bez změny audia; nové neprázdné hledání po prázdném funguje. Malé prázdné zobrazení vizuálně zkontrolované, QML/diff bez chyb. Katalog L1 aktualizovaný kvůli posunu zdrojových řádků, stále 46 textů.
- tools/diagnose_library_search.py zachovává čtecí diagnostiku upstreamu; --adapted umožňuje ověřit nový adaptér na stejném dotazu. Ověřené --help a sanitizace výpisu, žádné response texty/tokeny. První přímý serverový pokus asistenta skončil timeoutem; Michal následně potvrdil skutečný test opravy proti YTM jako funkční.
- Michal 2026-11-03 potvrdil opravu hledání v Knihovně jako funkční. Překladový základ L1 i oprava 0.3.96 přijaty a připravené ke společnému commitu; dosud necommitované. Následuje další malý krok přípravy překladů při zachované češtině.

## Hledání bez výsledků v Knihovně – diagnostika 2026-11-03

- Michal při testu L1 hlásí chybový dialog při prázdném hledání Knihovna → Skladby/Alba/Interpreti. Požadovaný výsledek: pouze prázdný seznam, bez nové hlášky či dialogu. Skutečné síťové/serverové chyby musí zůstat odlišené.
- Překladový pilot byl podle uživatele v pořádku; přijetí L1 není založené na odstranění této dosud neprokázané parserové chyby. Nové úpravy hledání zatím nebyly provedené.
- Michal potvrdil zavřenou aplikaci a povolil opravu. Instalovaný ytmusicapi parser má několik míst předpokládajících neprázdné shelves/konkrétní strukturu, ale konkrétní tvar jeho prázdné odpovědi zatím není potvrzený.
- Čtecí pokus vůči skutečnému YTM z prostředí asistenta skončil ReadTimeout už při inicializaci, bez získané odpovědi. Nevydávat podezřelé místo za potvrzenou příčinu a nepřevádět libovolné výjimky na prázdný výsledek.
- Připraven tools/diagnose_library_search.py: čtecí dotaz pro tři knihovní filtry, omezené timeouty, pouze struktura/počty a typ/místo chyby. Nevypisuje hlavičky, tokeny, text odpovědi ani názvy skladeb. Nápověda a odstranění citlivých údajů z výpisu ověřené. Michal následně dodal výpis, podle kterého je příčina potvrzená a opravená v 0.3.96 výše. Žádný automatický zásah do instalovaného ytmusicapi.

## 0.3.95-dev – překlady, krok L1: základ při zachované češtině, Michalem ověřeno

- Výchozí čistý stav fbafe42 (6–3 přijaté a uložené). Michal odsouhlasil přípravu vícejazyčnosti při vypnuté aplikaci a automatickou volbu podle prostředí Linuxu. Postup po malých přijatých krocích; tento krok ještě nedodává angličtinu.
- Nový i18n.py načítá QTranslator podle QLocale.system() před vznikem backendu a QML. Respektuje systémové pořadí jazyků/regionální fallback Qt, drží se lokálních .qm a při chybějícím/neplatném katalogu ponechá české zdrojové texty. Nemění formátovací locale, jazyk API/účtu ani audio; volba jazyka při startu.
- První sada 46 různých textů je označená: hlavní navigace, vybrané akce skladeb/kolekcí, základní přehrávací ovladače, počáteční stav backendu a název místního výstupu. QML qsTr, Python QCoreApplication.translate. Interní klíče/stavy a podmínky beze změny. Po odstranění překladových obalů je Main.qml shodný s výchozím souborem a AST backendu se shoduje s výchozím AST (bez nového importu).
- desktop/translations/felismusic_cs.ts obsahuje zdrojový inventář, zatím bez dokončených překladů. Nástroj tools/update_translations.py aktualizuje katalogy a volitelně sestaví .qm přes dostupný Qt Linguist; runtime jej nepotřebuje. Postup a omezení v desktop/translations/README.md. Žádný anglický katalog se zatím nedistribuuje; další texty, šablony, počty a skutečná angličtina jsou další samostatné kroky.
- Audit zachytil vazbu barvy stavu na české slovo Chyba; toto místo není v pilotu překládáno a musí se vyřešit při převodu stavových hlášek. Změna textové vrstvy nebyla spojena s refaktorem přehrávání/Castu/fronty.
- Pět nových testů používá skutečný sestavený zkušební katalog: regionální en_GB→en, QML/Python kontexty a nepřeložené texty; cs/fr/C a chybějící/poškozený katalog; neměnné formátovací locale; izolované linuxové LANG/LANGUAGE včetně en:cs preference. Prošlo samostatně i v celé sadě 737 testů: 735 prošlo, 2 D-Bus přeskočené.
- Main.qml offscreen ověřený při 900×600/1280×800 bez překladu i s dočasným zkušebním EN katalogem: navigace a hledání přes skutečné klíče API, Fronta, Play/Pause, Repeat, odznačování, Next/Previous/Stop. Fronta zachovaná, bez síťového/API účtu či skutečného audio zařízení. České i zkušební zobrazení vizuálně zkontrolované, QML bez chyb. Extrakce a kompilace katalogu ověřené; sestavený prázdný CS katalog pouze v /tmp. git diff --check bez chyb.
- Michal 2026-11-03 po skutečném testu uvedl, že vše vypadá OK. Překladový základ L1 ověřený; samostatně nahlášené hledání Knihovny bez výsledků je v diagnostice výše. Necommitováno. Po uložení pokračovat v označování zbývajících textů před dodáním kompletní angličtiny.

## 0.3.94-dev – checklist 6–3, srozumitelné chyby hledání a spojení, Michalem přijato

- Navigace 0.3.93 a 6–2 uložené v c3c689e. Michal potvrdil zavřenou aplikaci a povolil další krok.
- _submit používá existující typované is_network_failure také pro chyby API. DNS, ConnectionError a Timeout dostanou stručnou českou zprávu o spojení s YTM. U hledání navíc výslovný pokyn zkontrolovat připojení a zopakovat hledání. Neodhadujeme nedostupný internet z textu výjimky.
- Ostatní chyby hledání (např. HTTP chyba či chyba parseru) mají obecnou českou hlášku bez typu výjimky, URL nebo obsahu odpovědi. Stávající specializované hlášky detailů/Profilů a ochrany zápisů v _apply_error zachované; obecná zpráva o spojení nevyzývá k opakování zápisu. Timeouty, retry, přihlašování a běh požadavků se nemění.
- Vizuální kontrola odhalila pevný světlý text v systémovém světlém chybovém dialogu. Main.qml nyní bere barvu textu z errorDialog.palette.windowText, takže odpovídá paletě dialogu.
- Pět nových regresí: DNS/spojení/timeout v katalogu, knihovně a Nahraných; zachování předchozích výsledků a audia/fronty/pozice při chybě a úspěšné nové hledání ve stejné session; HTTP/parser/textové offline chyby bez chybné klasifikace sítě; čekající hledání neblokuje Qt a Stop; síťová chyba detailu a následný úspěšný retry. Před opravou 8 kontrol ve 4 nových testech selhalo. Po opravě všech 10 testů hledání prošlo; celá sada 732 testů: 730 prošlo, 2 D-Bus přeskočené.
- Skutečný Main.qml s mockovaným účtem/sítí/audio ověřený v 900×600 a 1280×800: hledání přes Enter, text chyby, zalomení bez ořezu, zavření dialogu a další úspěšné hledání bez restartu/session změny a bez změny audia/fronty. Po úpravě barvy opakováno, malý dialog vizuálně zkontrolovaný. git diff --check bez chyb.
- Michal 2026-11-03 potvrdil skutečný test 6–3: krásná česká netechnická hláška, menu stále reaguje a po obnovení sítě lze vyhledat stejný výraz. Bod 6–3 a úprava 0.3.94 přijaty, připravené ke commitu. První pokus může nadále čekat na dosavadní timeout. Domluvené úpravy 6–1 až 6–3 jsou uživatelsky přijaté.

## 0.3.93-dev – checklist 6–2, cíle v menu skladeb napříč detaily, Michalem přijato

- Odznačování 0.3.92 a bod 6–1 uložené v 58dd587. Michal potvrdil zavřenou aplikaci a povolil další úpravu.
- Audit zjistil, že společné menu již nabízí Otevřít album/interpreta podle skutečných ID ve všech seznamech, včetně výběru více interpretů. Chybně se ale skrýval a backendem odmítal celý typ cíle v detailu stejného typu: z detailu interpreta nebyl dostupný ani jiný/hostující interpret skladby. Úprava zachovává existující navigační cestu, neprovádí dodatečné hledání či odhad chybějících ID.
- Main.qml odfiltruje pouze právě otevřeného interpreta (včetně aliasu MPLAUC/UC); při jednom zbývajícím cíli přejde přímo, při více otevře nabídku. Album skrývá jen při shodě konkrétního browseId s otevřeným albem. Stejná logika platí pro Nahrané a jejich soukromá ID. Hromadný výběr nadále nenabízí individuální navigaci.
- Backend _open_track_target nadále validuje typ skladby, cílové ID a příslušnost vybraného interpreta ke skladbě; blokuje pouze totožný otevřený detail místo celého typu. Historie návratu, navigační kontext, fronta a přehrávání zůstávají stávající cestou.
- Pět nových backend regresí: hostující interpret z detailu interpreta a návrat při běžícím audiu; rozpoznání aktuálního interpreta přes MPLA alias; jiné album z detailu alba; hostující Nahraný interpret a zachování audia/návratu; jiné Nahrané album. Prošlo 30 navigačních testů a celá sada: 727 testů, 725 prošlo, 2 D-Bus přeskočené.
- Skutečný Main.qml s mockovaným účtem/audio ověřený v 900×600 a 1280×800: menu hledání, knihovny, Oblíbených, Historie, Fronty a detailu; otevření alba i výběr interpreta, návrat a zachování audia/fronty/pozice. Navíc hostující interpret z aktuálního interpreta včetně aliasu, výběr ze dvou hostujících bez aktuálního interpreta, chybějící metadata a hromadný výběr, Nahraní hostující interpreti i Nahrané album. Nabídka hostů vizuálně zkontrolovaná, QML bez chyb, git diff --check bez chyb.
- Michal 2026-11-01 potvrdil skutečný test 6–2 jako funkční, výslovně i hostujícího interpreta. Bod 6–2 a úprava 0.3.93 přijaty, připravené ke commitu. Nabídka cíle závisí na dodaných ID, právě otevřený cílový detail se znovu nenabízí. Srozumitelné síťové chyby zůstávají dalším bodem 6–3.

## 0.3.92-dev – checklist 6–1, odznačování výběru, Michalem přijato

- Výsledky bloku 5 uložené v 0573ae4; Michal potvrdil zavřenou aplikaci a povolil první úpravu bloku 6.
- Při jedné vybrané skladbě je nad přehrávačem malé Zrušit výběr ×, bez počtu/hromadných akcí. Dosavadní plná lišta zůstává od dvou vybraných skladeb. Tlačítko pro zrušení více vybraných má stejný text s ×.
- Společný TrackListView přidává klik do prázdného místa seznamu pro hledání, knihovnu a její skladby/Nahrané, Oblíbené, Historii, detaily hledání/knihovny/Mixů i Frontu. Pasivní TapHandler používá obsahové souřadnice indexAt včetně posunu; řádky, dvojklik, tah a klik na svislý scrollbar nevyhodnocuje jako prázdné místo.
- Escape nadále ruší výběr v seznamu; navíc nezpracovaný Escape probublá z ostatních ovladačů hlavního rozložení. Otevřené menu spotřebuje první Escape pro vlastní zavření, další Escape může zrušit výběr. Obyčejný opakovaný klik na skladbu ji neodznačí; Ctrl+klik zůstává přepínačem. Backend výběru, přehrávání/fronta a barevné odlišení Hraje beze změny.
- Ověření: 14 testů multivýběru a 11 testů hromadného odebrání z playlistu prošlo. Skutečný Main.qml v offscreen Qt s mockovaným účtem/audio: velikosti 900×600 a 1280×800; výběr jedné/více, viditelnost tlačítka/lišt, opakovaný klik, Ctrl+klik, odznačení tlačítkem/Escape/prázdným místem napříč zdroji, oba další detailové seznamy, Ctrl+A, Enter a dvojklik pro přehrání, Escape po přesunu fokusu do hledání a dvoustupňové Escape menu→výběr. Ověřený klik na řádek po odrolování i zachování výběru při tahu. Odznačování zachovalo audio/frontu/pozici; snímek malé volby vizuálně zkontrolovaný. QML bez chyb, git diff --check bez chyb. Celá sada znovu nespouštěná, Python backend se nemění.
- Michal 2026-11-01 potvrdil skutečný test 6–1 jako funkční. Odznačování 0.3.92 a bod 6–1 přijaty, připravené ke commitu. Další bod 6–2: navigace na interpreta/album z menu skladeb podle dostupných metadat, u více interpretů s výběrem. Srozumitelné síťové chyby zůstávají další samostatnou úpravou bloku 6.

**Checklist, blok 5 – dokončeno 2026-10-31:** Michal samostatně potvrdil 5–6 (ukončení během načítání a nový start) jako funkční. Bod 5–6 přijatý; všech šest scénářů 5–1 až 5–6 funkčně přijato, blok 5 uzavřený v provedeném rozsahu. Dřívější doplněk o dlouhém načítání interpretů patřil podle Michalova upřesnění k 5–5 a nebyl podkladem přijetí 5–6. Oprava 0.3.91 uložená v c9be5b7. Úplný výpadek internetu Castu zůstává neověřený; technická hláška hledání z 5–3 je úkol pro blok 6. Dále blok 6: odznačování výběru, navigace na interpreta/album z menu skladeb a srozumitelné síťové chyby. Tyto úpravy zatím nejsou implementované.

## 0.3.91-dev – Cast ovládání neblokuje GUI, Michalem přijato

- Michal upřesnil 5–5: při obou pokusech byl slyšet pouze Cast, notebook byl tichý; synchronizace znamenala zobrazení skladby v aplikaci. Následně potvrdil zavřenou aplikaci a povolil opravu.
- Play/Pause, Stop, seek, volume a mute předávají Cast SDK volání sériovému playback executorovi. Next/Previous a ruční volba skladby zastavují původní Cast až v playback workeru. Stejná cesta platí při odchodu z výskytu označeného k odebrání. Místní ovládání zůstává dosavadní synchronní cestou.
- Příkazy sdílejí pořadí s LOAD a přepínáním výstupů; jejich skutečné provedení může čekat na již běžící přípravu audia/URL. GUI na SDK nečeká. Stop/nová volba/výpadek ruší čekající staré příkazy generační kontrolou. Rozpracované SDK volání nelze tímto obalem okamžitě přerušit, jeho opožděný výsledek ale nesmí změnit jinou generaci nebo výstup.
- Výsledek se vrací queued Qt signálem. Poll nejprve kontroluje spojení i během čekání a nepřebírá starý stav SDK přes rozpracovaný příkaz. Rychlé Play/Pause, změny hlasitosti a mute mají okamžitou místní odezvu; chyba se zobrazí stručně bez interního obsahu výjimky, stav dále ověří poll.
- Sedm nových regresí: všech osm ovládacích akcí s čekajícím SDK a živým Qt event loop; detekce ztráty během čekání a ignorování pozdní chyby; Stop zruší staré čekající ovladače; pozdní seek nezmění novou generaci; stručná chyba bez posunu fronty; pořadí rychlého Play/volume/mute; přepnutí výstupu při čekajícím příkazu bez blokace GUI a staré chyby. Původní Cast testy upravené na čekání na asynchronní dokončení.
- Ověření finální sady: 722 testů, 720 prošlo a 2 D-Bus testy přeskočené. Sedm nových regresí také prošlo samostatně; git diff --check bez chyb. Skutečné Cast/síť/audio v testech simulované.
- Michal 2026-10-31 potvrdil opakovaný test 5–5: funguje, GUI vždy reaguje. Oprava 0.3.91 a bod 5–5 přijaty. Úplný výpadek internetu Castu netestován. Dále 5–6: ukončení během načítání a nový start aplikace.

**Checklist 5–5 – původní nález před opravou 0.3.91 (následně opraveno a přijato).** Dva pokusy odpojení pouze notebooku: před detekcí ztráty Castu kliknutí na ovladače jednou dočasně zablokovalo GUI, podruhé zobrazilo chybu ovládání. Poté GUI opět reagovalo. Cast dál hrál / skladbu dohrál. Po obnovení sítě a ručním připojení první pokus pokračoval se synchronizovaným stavem, druhý spustil skladbu od začátku. Michal následně upřesnil, že notebook byl při obou pokusech tichý. Kontrola kódu potvrzuje synchronní Cast SDK volání z GUI slotů Play/Pause, Stop, seek a volume/mute; před nastavením příznaku výpadku mohou čekat na SDK. Přesný blokující příkaz a délka čekání nezměřeny. Další oprava: síťové ovládání mimo GUI vlákno, pořadí příkazů a ochrany proti opožděným výsledkům po změně výstupu/výpadku, regrese čekajícího příkazu před detekcí. Následná oprava a její přijetí jsou popsané výše. Úplný výpadek internetu Castu netestován.

## 0.3.90-dev – síťová chyba zachová výskyt ve frontě, Michalem přijato

- Oprava nad 4ffebe6, průběžné poznámky bloku 5 zachované. network_errors.py rozpoznává typované síťové příčiny včetně DNS, timeoutu, přerušení spojení a obalů yt-dlp DownloadError/ExtractorError (cause, exc_info, Python exception chain). Bez odhadování podle textu a bez klasifikace každého DownloadError jako sítě. Nejde o detekci dostupnosti internetu před každou skladbou.
- _start_current_async při síťové chybě ukončí přípravu bez dalšího posunu kurzoru. Zobrazí stručnou českou hlášku s pokynem zkontrolovat spojení a stisknout Play. Žádný automatický restart po připojení. Stejná cesta platí pro místní audio i přípravu Cast streamu. Dosavadní přeskočení jednotlivé nedostupné skladby zůstává zachované.
- Při selhání se metadata přehrávače obnoví podle skutečného kurzoru: i když před síťovou chybou byla přeskočena jiná nedostupná skladba, zobrazí se správný výskyt pro opakování. Generační ochrana Stop/ruční volby/shutdown zachovaná.
- Šest nových regresí: aktuální a přednačtená skladba dohraje, další síťová chyba nepostoupí na následující a Play opakuje stejnou; nedostupná skladba následovaná síťovou chybou; Previous s duplicitními ID zachová konkrétní výskyt; typované a nesíťové výjimky; cyklus příčin; příprava Cast streamu a ruční retry. První dvě regrese před opravou selhaly. Celá sada před přidáním poslední Cast regrese: 714 testů, 712 prošlo, 2 D-Bus přeskočené. Poté cíleně všech šest nových regresí prošlo. git diff --check bez chyb. Skutečné síťové/audio výstupy v regresích simulované.
- Michal potvrdil opakovaný test 5–4 jako funkční: po dohrání cache zůstane první nenačtený výskyt, po obnovení sítě jej ruční Play přehraje. Oprava 0.3.90 a 5–4 přijaty. Technická chyba hledání z 5–3 zůstává plánem pro blok 6.
- Dále 5–5: ztráta ovládacího spojení notebook → Cast odpojením pouze notebooku. Cast zůstává online a může dál přehrávat. Ověřit odezvu GUI, označení ztráty spojení, žádné samovolné místní přehrávání a obnovení přes Výstupy po připojení. Úplný výpadek internetu Castu není tímto testem pokrytý; zásah do OPNsense není požadován.

## Checklist – blok 5 Chybové a hraniční situace, průběžné ověření

- Michal potvrdil 5–1: velká kolekce, dočtení seznamu, zachování poslechu při procházení, přehrání skladby poblíž konce a správné Další/Předchozí. Prošlo.
- Michal potvrdil 5–2: rychlá změna vybrané skladby a Stop během přípravy; platí poslední volba, po Stop se nic samovolně nespustí ani neposune frontu. Prošlo.
- Michal potvrdil 5–3: hledání bez sítě skončí chybou, první pokus dlouho čeká (ReadTimeout, read timeout=30), druhý chybuje hned; po obnovení sítě hledání funguje. Funkčně prošlo. Pro blok 6: nahradit technickou síťovou výjimku srozumitelnou českou hláškou.
- 5–4 NEPROŠLO: místní přehrávání bez sítě nechá dohrát aktuální a přednačtenou skladbu, potom po každé chybě přípravy posouvá kurzor na další skladbu. Log opakovaně potvrzuje DNS/TransportError. GUI reaguje a Stop funguje; po obnovení sítě lze pokračovat, ale až na výskytu, kam mezitím došel kurzor.
- Kontrola _start_current_async potvrzuje obecné except → queue.next/previous bez rozlišení síťové chyby a nedostupnosti konkrétní skladby. Oprava má při síťové chybě ponechat neúspěšný výskyt, ukončit přípravu a umožnit ruční Play po obnovení spojení; skutečně nedostupné skladby řešit samostatně. Michal následně potvrdil zavřenou aplikaci a povolil opravu 0.3.90.
- Výsledky bloku 4 uložené v 4ffebe6.

## Checklist – blok 4 Výstupy a systémové ovládání, dokončeno 2026-10-31

- 2026-10-31: Michal potvrdil 4–1, notebook → Cast při hraní: stejná skladba, navazující pozice a zachovaná fronta; Pauza/Play, seek, Další/Předchozí a hlasitost z aplikace fungují. Po přepnutí hraje pouze Cast. Prošlo.
- Michal potvrdil 4–2: Cast → notebook při hraní, zachování skladby/pozice/fronty, ztichnutí Castu a místní ovládání. Prošlo.
- Michal potvrdil 4–3: notebook → Cast → notebook během pauzy; zachování skladby, pozice, fronty a pauzy bez samovolného přehrávání. Po Play hraje pouze zvolený výstup. Prošlo.
- Michal potvrdil 4–4: Cast → jiný Cast/skupina při hraní i pauze; zachování skladby/pozice/fronty a správně zvolený aktivní výstup, bez samovolného spuštění během pauzy. Prošlo.
- Michal potvrdil 4–5: panel přehrávače KDE s místním výstupem funguje; metadata, obal, pozice a všechny ovládací prvky v panelu korespondují s FelisMusic. Prošlo.
- Michal potvrdil 4–6: panel přehrávače KDE při přehrávání na Castu funguje a odpovídá FelisMusic. Navíc otestoval ovládání ze zamčené obrazovky KDE. Prošlo.
- Všech šest scénářů 4–1 až 4–6 přijato. Blok 4 dokončen. Dále blok 5 Chybové a hraniční situace; 5–1 velká kolekce, dočtení seznamu a přehrání skladby z jeho konce následně přijato.
- Výsledky bloku 3 uložené v b144957.

## Checklist – blok 3 Knihovna a playlisty, dokončeno 2026-10-30

- Oprava prázdného detailu a bod 3–1 uloženy v ddc342d.
- Michal potvrdil bod 3–2: přidání tří různých skladeb hromadným výběrem do existujícího playlistu, správný obsah po obnovení a zachování běžícího poslechu/fronty. Prošlo.
- Michal potvrdil bod 3–3: opětovné přidání stejné skladby a zachování obou výskytů po znovuotevření. Prošlo.
- Michal potvrdil bod 3–4: přesun konkrétního duplicitního výskytu v uloženém playlistu a zachování nového pořadí po znovuotevření, bez změny běžícího poslechu/fronty. Prošlo.
- Michal potvrdil bod 3–5: odebrání pouze jednoho duplicitního výskytu, zachování ostatních tří položek po znovuotevření a nezměněný běžící poslech/fronta. Prošlo.
- Michal potvrdil bod 3–6: přejmenování pomocného playlistu, nový název po obnovení, zachování tří skladeb bez duplicity playlistu a nezměněný běžící poslech/fronta. Prošlo.
- Michal potvrdil bod 3–7: smazání pomocného playlistu a jeho nepřítomnost po obnovení knihovny, zachování ostatních playlistů i běžícího poslechu/fronty. Prošlo.
- Všech sedm scénářů 3–1 až 3–7 přijato. Dále blok 4 Výstupy a systémové ovládání; první scénář 4–1: místní přehrávání → Cast při hraní.

## 0.3.89-dev – otevření prázdného playlistu, Michalem přijato

- Ve scénáři 3–1 vytvoření playlistu a obnovení přehledu funguje, ale otevření prázdného detailu skončilo chybou. Michal zavřel aplikaci a povolil opravu nad 276f282; bod 3–1 tehdy zůstal otevřený.
- Skutečné čtecí ověření playlistu FelisMusic test potvrdilo musicPlaylistShelfRenderer bez pole contents. Instalovaný get_playlist vrací správně prázdné tracks a metadata, naše stránkování následně vyžadovalo neexistující contents. Nyní vyžaduje platný shelf a jeho chybějící contents přijímá jako prázdný seznam. Chybějící shelf zůstává chybou.
- Nové regrese používají skutečný instalovaný parser, syntetickou odpověď ve zjištěném tvaru a skutečný PlaylistPages také přes backend: prázdný vlastní soukromý detail, dokončené načítání, jediný požadavek a zachování přehrávání/fronty. Backendová regrese před opravou selhala, po opravě prochází. Opravený adaptér ověřen i skutečným čtením: 0 skladeb, žádné pokračování, owned=True; účet ani playlist se neměnily.
- Celá sada: 709 testů, 707 prošlo, 2 D-Bus testy přeskočené jako dříve. git diff --check bez chyb. QML se neměnilo.
- Michal potvrdil opakovaný skutečný test: otevření prázdného playlistu funguje. Oprava 0.3.89 a bod 3–1 přijaty; připraveno k commitu nad 276f282.

## 0.3.88-dev – skutečné YTM Profily, Michalem přijato

- Michal v průběhu scénáře 2–2 potvrdil správné přehrávání/frontu při procházení všech kolekcí a nahlásil neodpovídající Profily. Potvrdil zavření aplikace a povolil samostatnou opravu. Základ 93dd3a7, dosavadní necommitované poznámky pro blok 6 zachované.
- Příčina seznamu: get_library_channels používá FEmusic_library_non_music_audio_channels_list, tedy podcastové kanály, nikoli Profiles. Nový profiles.py načte FEmusic_library_landing a z konkrétního filtračního čipu převezme přesný browseId FEmusic_library_user_profile_channels_list i serverem vydané params. Z obalu commandExecutorCommand se použije pouze browse čtení, žádné persistentní ani zapisující příkazy. Výběr podle ID, nezávislý na textu/jazyce čipu. Pokračování se čtou do konce, opakovaný token je chyba; chybějící/nejednoznačný renderer či jiný typ položky se nesmí vydávat za prázdný seznam. Z–A/A–Z řadí celý načtený seznam místně, Nedávno přidané zachová výchozí serverové pořadí.
- Skutečné čtecí ověření účtu během práce vrátilo přesně Napalm Records a Rock & Roar, shodně se screenshotem webového YTM. Oba mají hlavičku musicVisualHeaderRenderer. Napalm: videa 180 a playlisty 76 v načtených sekcích; Rock & Roar: videa 90 a jeden playlist. Tyto počty jsou aktuální odpověď YTM, nikoli trvalá konstanta ani tvrzení o všech videích veřejného YouTube kanálu. Žádné změny účtu ani spuštění skutečného audia.
- Detail profilu nyní čte uživatelský profil a obsah Videa / Playlisty, nikoli get_channel určené pro podcasty. Záložky jsou v detailu z knihovny i hledání. Serverem vydaný ukazatel sekce se použije pro první stránku; případná pokračování přes Načíst další bez stahování celé historie předem. Popisek výslovně říká, že přehrávání používá načtená videa. Načtení další stránky ani procházení profilu nemění již běžící frontu. Otevření playlistu jedním klikem a Zpět obnoví profil, záložku a kontext hledání/knihovny. Prázdná sekce má vysvětlení.
- Čtecí chyby seznamu Profilů a detailů mají stručný text bez těla odpovědi; debug ponechá jen třídu výjimky. Generace profilu vyřazuje opožděné výsledky po opuštění detailu, při zavírání nebo po jiné navigaci. Žádná záměna interpreta za profil ani odhad podle jména nebo seznamu konkrétních kapel.
- 13 nových offline testů v tests/test_profiles.py: přesný vydaný filtr/params, pokračování a deduplikace, chybějící filtr/renderer, explicitně prázdný seznam, nepovolený artist typ, opakovaný token, uživatelská hlavička, stránkování sekcí, neznámé renderery, řazení, videa/playlist/Zpět a zachování poslechu, chyba/retry další stránky, stručné chyby a hledání, odchod během čtení. Celá sada: 706 testů, 704 prošlo, 2 D-Bus testy přeskočené jako dříve. QML 900×600 a 1280×800 prošlo skutečnými simulovanými kliky na záložky, playlist a Zpět, dále Načíst další a prázdná sekce; bez QML varování. Nová navigace vizuálně zkontrolovaná, git diff --check a Python kompilace bez chyb.
- Michal potvrdil skutečný test 0.3.88 bez problémů a opravu Profilů přijal. Následně potvrdil scénář 2–3: návrat přes cover funguje. Scénáře 2–1, 2–2 a 2–3 prošly; dále 2–4 (přidání jako další a na konec fronty). Připraveno k commitu nad 93dd3a7. Blok 2 byl následně celý přijat; připomínka navigačních akcí z menu skladeb nadále patří do bloku 6.
- Podklad pro rozlišení endpointů: instalovaný ytmusicapi a jeho upstream LibraryMixin; serverem vydaná čtení ověřená na účtu. Doplňková implementační dokumentace klienta Kaset: https://github.com/sozercan/kaset/blob/4c59ff259d853f1cc328597f5adccf2a291c2fa7/docs/api-discovery.md .


## Checklist – blok 2 Běžný poslech, dokončeno 2026-10-30

- Michal potvrdil všech šest scénářů: 2–1 hledání a otevření/přehrávání výsledku; 2–2 procházení jiných kolekcí bez změny audia/fronty; 2–3 návrat přes cover; 2–4 přidání jako další a na konec fronty; 2–5 přesun/odebrání čekající skladby bez přerušení audia a správný nástupce; 2–6 zamíchání fronty a Repeat one/all/off. Poslední potvrzení nejprve označil jako 2–5 a následně výslovně opravil na 2–6.
- Blok 2 přijatý jako Prošlo. Při testování nalezená chyba Profilů opravená, uživatelsky přijatá a uložená v e6d169e; bod 1 checklistu v 93dd3a7. Dále blok 3 Knihovna a playlisty na pomocném playlistu.
- Připomínka pro blok 6: doplnit Otevřít interpreta / Otevřít album do menu jednotlivých skladeb napříč seznamy podle dostupných metadat; u více interpretů nabídnout výběr. Zachovat jednoklik výběr / dvojklik přehrání skladby a jednoklik otevření alba/interpreta/playlistu.
- Připomínka pro blok 6: malé Zrušit výběr × už při jedné vybrané skladbě, plná hromadná lišta od dvou; Escape zruší celý výběr, Ctrl+klik přepíná jednotlivou položku, klik do prázdné části seznamu zruší výběr. Obyčejný opakovaný klik na řádek nebude přepínačem výběru. Fialové Hraje nezávislé na modrém výběru. Zatím pouze plán bez změny aplikace.

## 0.3.87-dev – kontrola před 1.0, bod 1; Michalem přijato

- Michal povolil bod 1 checklistu a potvrdil zavřenou aplikaci. Výchozí commit c4977e3 byl čistý a obsahuje přijaté přednačítání Castu a MPRIS.
- Prošlé návaznosti: příprava a ruční změna skladby, generační rušení, Stop/shutdown, úpravy a streaming fronty, prefetch lokálního audia a Cast URL, přepínání Local/Cast/skupina, ztráta spojení a odmítnutí pozdního výsledku, MPRIS transport/metadata/seek/volume a ukončení služby. Jde o kontrolu kódu a offline scénářů, nikoli potvrzení všech skutečných zařízení a panelu KDE.
- Nalezena a reprodukována závodní podmínka: po chybě přípravy starý worker ověřil generaci před získáním transportního zámku. Pokud GUI mezitím zvolilo jinou skladbu, stisklo Stop nebo ukončilo aplikaci, worker po získání zámku ještě posunul sdílený kurzor fronty. Ruční výběr B tak mohl skončit přehráním C; po Stop/shutdown se změnil výskyt ve frontě.
- Oprava kontroluje cancelled() pod transportním zámkem před čtením aktuální položky i před posunem při chybě. Opožděná úloha nesmí měnit aktuální kurzor. Žádná změna ovládání ani nové funkce.
- Nový tests/test_transport_review.py řídí souběh přes Events a pozorovaný RLock bez závislosti na náhodném časování. Všechny tři testy před opravou selhaly kvůli chybnému indexu; po opravě prošly: ruční výběr, Stop, shutdown.
- Výchozí sada: 690 testů / 688 prošlo / 2 přeskočené D-Bus testy. Finální sada: 693 testů / 691 prošlo / stejné 2 přeskočené testy skutečného přenosu D-Bus. QML načtení v offscreen režimu při 900×600 a 1280×800 a zavření prošlo bez QML varování; initialize, skutečný účet, síť ani audio se nepoužily. Vizuální kontrola vzhledu patří do bodu 6. git diff --check bez chyb.
- Michal 2026-10-30 potvrdil všechny tři skutečné scénáře: poslední ruční výběr se přehraje správně (příprava chvíli trvá), Stop během přípravy zobrazí Zastaveno a audio se ani později samo nerozběhne, Play/Pause a Next/Previous bez problémů. Výslovně přijal, že Next/Previous z pauzy novou skladbu spustí; zachování pauzy se nezavádí. Bod 1 checklistu i oprava 0.3.87 jsou přijaté. Přesný chybový souběh ověřují řízené regrese. Připraveno k commitu nad c4977e3; commit provede Michal dodaným příkazem (.git zde pouze pro čtení). Bod 2 dosud nezahájen.


**Přijato Michalem 2026-10-30:** Přednačítání Castu 0.3.85 uzavřeno jako funkční, při používání nenarazil na problém. MPRIS 0.3.86 přijatý po skutečném testu sluchátek: vpřed/vzad, Play/Stop a místní hlasitost fungují. Hlasitost Castu funguje z aplikace; tlačítka hlasitosti sluchátek ovládají systémovou hlasitost notebooku a nejsou automaticky směrována na MPRIS Volume. Michal výslovně přijal toto chování bez zvláštního mapování tlačítek. Není otevřená oprava hlasitosti Castu. Jednotlivé funkce panelu KDE (metadata/cover/seek/repeat) nebyly samostatně uživatelem popsány jako otestované. Další krok: závěrečná kontrola desktopové 1.0 podle bodu 11 plánu.

## 0.3.86-dev – MPRIS, Michalem přijato

- Michal potvrdil zavřenou aplikaci a povolil MPRIS po ověření VLC v openSUSE. Zachované rozpracované změny 0.3.85/Cast.
- Nový mpris.py exportuje org.mpris.MediaPlayer2.felismusic: Play/Pause/PlayPause/Stop/Next/Previous, metadata, cover, délka/pozice v mikrosekundách, Seek/SetPosition, hlasitost a Repeat. Používá dosavadní backend a právě vybraný lokální/Cast výstup. Play/Pause jsou idempotentní; SetPosition odmítá starou identitu skladby a neplatné meze. Duplicitní výskyty mají odlišná track ID. Shuffle se nezveřejňuje: současná akce jednorázově mění pořadí, neposkytuje vratný přepínač.
- dbus-python + stávající PyGObject; GLib callbacks obsluhuje omezené čerpání na Qt vlákně přes QTimer, bez dalšího transportního vlákna. Nedostupná sběrnice nebo obsazené jméno nezablokují aplikaci; ukončení odregistruje službu. Žádný automatický Play ani přepnutí výstupu.
- Šest offline regresí ověřuje skutečný backend (transport D-Bus nahrazený): idempotence/Stop, duplicity/stale seek, jednotky/meze/Seeked, volume/mute/repeat, změnové signály bez Position a ovládání vybraného Castu. Dva další testy skutečného přenosu a lifecycle jsou připravené pro `FELISMUSIC_TEST_DBUS=1 dbus-run-session -- env/bin/python -m unittest discover -s tests -p test_mpris.py -v`. Zde sandbox blokuje vytvoření socketu i přístup k /run/user/1000/bus; automatizovaný přenos přes skutečný D-Bus zde proto nebyl ověřen; následný skutečný uživatelský test viz přijetí výše.
- Celá sada: 690 testů, 688 prošlo a 2 testy skutečného D-Bus přeskočeny kvůli sandboxu. Python kompilace a git diff --check bez chyb.
- Michal funkci přijal 2026-10-30 s výše uvedeným rozsahem skutečného testu a chováním hlasitosti sluchátek. Uloženo v commitu c4977e3 společně s přednačítáním Castu.

## 0.3.85-dev – příprava následujícího Cast odkazu, Michalem přijato

**0.3.85-dev – experiment: předem připravený odkaz další skladby pro Cast:** Michal přijal běžné používání dosavadní verze bez nalezené chyby a výslovně povolil experiment nad čistým 1c1700e s možností návratu. Při aktivním Castu připravujeme pouze URL a MIME bezprostředního automatického následníka, nikoli audio ani frontu v přijímači. Jeden záznam jen v RAM je svázaný s objektem fronty, konkrétním spojením a videoId; TTL nejvýše 10 minut, případné expire z URL má 30s rezervu. GStreamer/prefetch souborů se nemění. Práce sdílí sériový playback executor, žádné souběžné yt-dlp/cookie operace; běžící získávání odkazu může dokončení předat přehrávání stejné skladby při EOS. Opuštěný výsledek se zahodí, síťové získávání již běžícího odkazu nelze tímto obalem okamžitě přerušit a ruční změna může na jeho dokončení čekat. Změny fronty připraví nový následník, Repeat one připraví stejnou skladbu a Repeat all první výskyt při návratu. Stop, změna výstupu/účtu, výpadek a shutdown záznam vyčistí. Při chybě spekulace žádná hláška ani přeskočení; normální získání odkazu při Play. Pokud připravený LOAD selže, jednou se získá čerstvá URL téže skladby, až potom platí dosavadní obsluha nepřehratelné skladby. Diagnostika cast.url.prefetch_*, hit/miss/retry a audio.output_* s prepared booleanem neobsahuje URL. Nejde o gapless přehrávání: stále zůstává LOAD a buffering Castu. Prošlo 682 offline testů včetně 20 nových regresí cache/URL přípravy a čtyři QML kontroly: souvislé EOS s připraveným odkazem, odebrání následující skladby, notebook ↔ Cast ↔ skupina při hraní i pauze. Ověřeny připravená i rozpracovaná URL, tiché selhání přípravy, retry stejné skladby po odmítnutém LOAD, TTL/expire, přesuny/odebrání/přidání/nová fronta, Repeat one/all a duplicity, Stop, výpadek, návrat na Local a shutdown. Dosavadní lokální přehrávání a Cast regrese prošly; skutečné účty/síť/výstupy jsou mockované. Malé okno po automatickém přechodu vizuálně zkontrolováno. Michal 2026-10-30 přednačítání přijal jako funkční bez nalezeného problému při běžném poslechu; přesné měření prodlevy neposkytl. Uloženo v commitu c4977e3 společně s MPRIS.

**2026-10-29 – test výpadku člena skupiny Music přijatý s výhradami:** Michal vypnul jeden Cast během přehrávání skupiny. FelisMusic oznámil odpojený výstup a zůstal ovladatelný. Ruční přepnutí na notebook a zpět na Music umožnilo přehrávání se zbývajícím funkčním členem. Známá omezení přijatá pro desktopovou 1.0: (1) výpadek jednoho člena může být vyhodnocen jako ztráta spojení s celou skupinou; nepřerušené pokračování a ovládání zbývajících členů negarantujeme, přesná příčina/role koordinátora nebyla určena; (2) vypnutý Cast může dočasně zůstat v přehledu discovery, pokus o připojení skončí chybovou hláškou, po restartu aplikace se již nezobrazil. Nezaměňovat záznam v přehledu se skutečně ověřeným spojením. Uživatel výslovně přijímá test jako pozitivní s těmito výhradami. Implementace 0.3.84 je uložená v fae94b7; další krok je společná kontrola přehrávacího provozu.

## 0.3.84-dev – odpojený Cast bez automatického pokračování, Michalem přijato

**0.3.84-dev / Plán 8e.1 – ztráta spojení vybraného Castu:** CastOutput registruje connection listener před připojením. SDK LOST (nebo DISCONNECTED/FAILED po navázání) nastaví trvalý příznak; socket vlákno nemění Qt. GUI poll jej zachytí i při pauze/prázdné frontě/přípravě, zruší starou generaci přehrávání/přepnutí a čekající radio refill, ponechá frontu/výskyt/Repeat/poslední pozici a nastaví idle. Výstup zůstane zřetelně odpojený, transport/seek/volume se zablokují; cached FINISHED nesmí posunout frontu. Spojení se odpojí na pozadí, bez Stop nedostupného přijímače. Pouhé zmizení z discovery není důkazem výpadku; aktuální řádek zůstává v dialogu. Ruční výběr notebooku či jiného Castu po výpadku neobnoví audio, teprve Play začne nový poslech. U odpojeného UUID nalezeného v discovery lze Znovu připojit novým objektem, také bez automatického LOAD. Pozdější CONNECTED/rediscovery neodstraní ztrátu a nepřevezme poslech. Opožděné callbacky starého výstupu se ignorují. SDK heartbeat je 10 + 10 s, rozpoznání fyzického výpadku tedy nemusí být okamžité. Michal má nyní k dispozici jeden Cast: skutečný test odpojením napájení, ruční návrat na notebook a opětovný výběr zapnutého zařízení; test výpadku člena skupiny následně přijatý s výhradami viz výše. Prošlo 662 offline testů včetně 14 nových regresí výpadku a čtyři QML kontroly 900×600/1280×800, hraní/pauza a ruční notebook/reconnect. Ověřeno zachování přesného výskytu a pozice, blokace starého EOS a ovládání, ztráta při přípravě/přepnutí, prázdná fronta, ignorování opožděných callbacků, threadové předání, radio refill, idempotentní odpojení a žádný automatický LOAD po rediscovery/reconnect. Malý dialog s odpojeným výstupem vizuálně zkontrolován; skutečná zařízení/síť jsou mockované. Michal 2026-10-29 přijal skutečný test výpadku jednoho Castu: fronta zůstala zachovaná, aplikace zůstala ovladatelná a po ručním návratu na notebook bylo možné spustit stejnou skladbu. Výslovně potvrdil, že začátek skladby po Play od nuly je v pořádku; poslední známá pozice se po výpadku automaticky neobnovuje. Test výpadku člena skupiny byl následně přijatý s výhradami viz výše. Plán 8e.1 přijatý; dále společná kontrola přehrávacího provozu. Implementace uložena v fae94b7.

## 0.3.83-dev – samostatný přijímač po opuštění skupiny, Michalem přijato

**0.3.83-dev – cílená úprava Music → samostatný Audio Cast:** dodaný diagnostický log (8) potvrzuje spojení i stream, Stop Music v čase 70,848 s, timeout potvrzení cíle po 15 s a úspěšný rollback Music. Log nerozlišoval odpověď LOAD od stavu přijímače, přesná příčina tedy dosud není potvrzena. Instalovaný MediaController používá app_must_match=False a může převzít běžící aplikaci člena skupiny. Nově pouze pro group → audio po Stop skupiny a před LOAD výslovně spouštíme samostatný přijímač přes launch(force_launch=True), čekáme na jeho callback s timeoutem/zrušením a zachováváme pozici i pauzu. Totéž platí při idle výběru bez automatického audia. Selhání projde dosavadním bezpečným Stop/rollback postupem. cast.load.state zaznamená jen stav, booleany potvrzení/shody obsahu/session a omezený typ odpovědi; žádné URL, přihlašovací údaje ani obsah odpovědí. LOAD_FAILED/LOAD_CANCELLED/INVALID_REQUEST ukončí čekání jako odmítnutí. Prošlo 648 offline testů a čtyři QML kontroly obou velikostí okna, včetně skupina → samostatný Cast v hraní i pauze. Sedm nových regresí pokrývá spuštění samostatného přijímače až po Stop skupiny, chybu spuštění a rollback, timeout, zrušení s pozdním callbackem bez LOAD, idle přechod, odmítnutý LOAD a soukromí diagnostiky. Testy používají mockované přijímače/síť. Michal 2026-10-29 potvrdil bezproblémový skutečný test po úpravě, včetně přechodů Music → jednotlivé Audio Casty a různých scénářů mezi notebookem, oběma Audio Casty a skupinou. Oprava i plán 8d přijaty; následuje 8e – výpadky, odpojení a společná kontrola přehrávacího provozu. Necommitováno nad 2041d72.

## 0.3.82-dev – jednotlivé výstupy přijaty, chyba Music → Audio Cast

**0.3.82-dev / Plán 8d – Cast → jiný Cast/skupina:** tlačítka Přepnout jsou dostupná u ostatních nalezených audio/group výstupů i při aktivním Castu. Výběr stejného UUID se odmítá; shodné názvy nevadí. Dosavadní handoff nyní přijímá skutečný zdroj, připraví spojení a čerstvý stream cíle, znovu načte pozici/pauzu zdroje a až po jeho potvrzeném Stop odešle LOAD cíli. Žádné místní přehrání, stahování ani prefetch mezi Casty. Fronta, konkrétní výskyt a Repeat zůstávají stejné, hlasitost/mute se převezmou z cíle. Staré spojení se odpojí až po úspěšném převzetí výsledku, bez dalšího Stop po spuštění skupiny. Při chybě před zastavením zdroje jeho poslech pokračuje; po neúspěšném LOAD nejdřív Stop cíle a teprve pak obnova původního Castu na stejné pozici/s pauzou. Neověřený Stop nedovolí souběžný restart. Zrušený pozdní cíl se uklidí před povolením dalšího přepnutí. Funguje i výběr bez přehrávání. Startup nadále vždy Toto zařízení bez automatického hledání/připojení. Prošlo 641 offline testů včetně 14 nových regresí Cast → Cast a čtyři QML kontroly (900×600 / 1280×800, přehrávání/pauza, audio/skupina) přes skutečná tlačítka notebook → Cast → druhý Cast/skupina → notebook. Ověřeny pozdní pozice, shodné názvy, ovládání/EOS/Repeat na cíli, chybějící zařízení, chyby spojení/streamu/Stop/LOAD, rollback, Stop během přípravy, pozdní úklid a shutdown. Skutečná síť a Cast zařízení zůstala v testech mockovaná; malý dialog se skupinou v pauze byl vizuálně zkontrolován. Michal 2026-10-29 potvrdil opakované přepínání streamu různými směry mezi notebookem a dvěma Audio Casty: vše se chová správně. Přepínání jednotlivých výstupů přijato. Následný skutečný test skupiny odhalil chybu: Music → jednotlivý Audio Cast selže a poslech se obnoví na Music; Music → notebook funguje. Plán 8d zůstává rozpracovaný a necommitovaný, čeká na diagnostiku selhání skupina → člen. Necommitováno nad 2041d72.

## 0.3.81-dev – návrat z Castu na notebook, Michalem přijato

**0.3.81-dev / Plán 8c – Cast → notebook:** ve Výstupech je u Toto zařízení dostupné Přepnout, když je aktivní Cast a místní přehrávač je dostupný. Audio se připraví přes místní cache ještě během poslechu na Castu, pozice a pauza se načtou až po přípravě. Po potvrzeném Stop Castu začne místní play_media_at na stejné pozici, včetně pauzy bez úvodního přehrání. Fronta, konkrétní výskyt, Repeat a kontext se nemění; vrací se místní hlasitost/mute a prefetch. Vybrané spojení Cast se odpojí až po úspěšném převzetí výsledku. Neověřený Stop blokuje spuštění notebooku; po místní chybě se nejdřív zastaví místní výstup a teprve potom se zkusí obnovit Cast. Stop/shutdown ruší rozpracovaný návrat a uklidí pozdní místní výsledek. Přepnutí je možné i s prázdnou/zastavenou frontou. Cast → jiný Cast nadále nenabízíme. Prošlo 627 offline testů včetně 12 nových regresí návratu a čtyři QML kontroly (900×600 / 1280×800, přehrávání / pauza) přes skutečná tlačítka obou směrů; bez ovládání skutečných Castů. Ověřena i blokace dalšího přepnutí do uklizení zrušeného výsledku a vizuálně zkontrolován malý dialog. Michal 2026-10-29 potvrdil všechny navržené skutečné scénáře: návrat během přehrávání se stejnou skladbou/pozicí a umlčeným Castem, místní ovládání, návrat v pauze bez spuštění audia a opětovné přepnutí notebook → Cast. Plán 8c přijatý; po commitu následuje Cast → jiný Cast/skupina. Necommitováno nad 57f5b4c.

## 0.3.80-dev – oprava prvního Play po přímém výběru Castu, Michalem přijato

**0.3.80-dev – první Play na Castu bez mediální relace:** Michal potvrdil funkční přenos notebook → Cast v 0.3.79, ale po restartu a výběru Castu před spuštěním skladby nastala chyba. Log obsahuje STOP bez aktivní session; instalovaný PyChromecast vrací RequestFailed ještě před přípravou nového audia. CastController.stop nyní bez media_session_id nic neposílá; při existující relaci dál vyžaduje potvrzený Stop a nezakrývá chyby spojení. Regresní test pokrývá přímý výběr → Play i Stop → nové Play, další testy skutečný SDK bez relace a zachování chyby s relací. Návrat na notebook a Cast → jiný Cast zůstávají následující kroky. Prošlo 615 offline testů a dvě QML kontroly (900×600 při přehrávání, 1280×800 v pauze), bez skutečného ovládání Cast zařízení. Michal 2026-10-29 potvrdil opravu opakovaným skutečným testem: zavření FelisMusic během přehrávání na Castu bez ručního Stop → nový start → přímý výběr stejného Castu → spuštění skladby bez chyby. Přenos notebook → Cast i oprava 0.3.80 přijaty; po commitu následuje Cast → notebook. Necommitováno nad 2b8de63.

## 0.3.79-dev – notebook → Cast, přijato spolu s opravou 0.3.80

- Michal potvrdil commit 2b8de63 a povolil první přenos Local → Cast při zavřené aplikaci. GUI Výstupy má Přepnout u nalezeného audio/group zařízení, přesné UUID a opětovné ověření dostupnosti v živých discovery metadatech. Teprve explicitní výběr vytváří Chromecast objekt; samotné discovery zůstává bez ovládacího spojení.
- CastDiscovery.resolve chrání browser/Zeroconf při vytvoření konkrétního cíle. cast_output.py adaptuje CLI postup a prepare_output/get_playback_source/get_media_position; původní interaktivní switch_playback_output se nevolá ani nemění. Spojení a čerstvá Cast URL se připraví za běhu notebooku. Pozice/stav zdroje se znovu načtou těsně před Stop, poté LOAD s current_time a autoplay=False pro pauzu. Nedochází k přehrání začátku před dodatečným seek/pause.
- CastController vyžaduje potvrzení konkrétního LOAD callbacku a odpovídající obsah/media session/stav. Starší aktivní session nestačí; nepoužívá se pouhé block_until_active PyChromecast, které samo timeout nehlásí. Žádný místní file URI pro Cast. Ověření na playback workeru, bezpečné cast.switch.* debug fáze bez URL a credentials.
- Při chybě před zastavením notebooku se místní přehrávání nemění a na Cast se neposílá Stop. Pokud už byl odeslán LOAD, nejdřív Stop cíle; až při potvrzeném zastavení pokus o lokální play_media_at na stejné pozici/s pauzou. Při neověřeném zastavení cíle se notebook znovu nespustí, aby nevznikly dva souběžné výstupy. Generace, Stop a shutdown ruší staré požadavky; případný pozdní úspěšný výsledek se uklidí Stop/disconnect místo výběru Castu.
- Aktivní výstup je oddělen od persistentního Local objektu. Next/Previous, EOS/Repeat, nové fronty, radio/refill a editace fronty, Pause/Play, Stop, seek, volume/mute a polling používají aktivní transport. Na Castu se používá get_playback_source/get_audio_stream z CLI, místní cache/prefetch se nepřenáší. Hlasitost/mute se převezmou ze zvoleného zařízení, nevnucuje se hlasitost notebooku. Nový start vždy místní; žádné uložení cíle/autodiscovery/autoconnect.
- Stav přepínání blokuje souběžné spuštění jiného obsahu a účtové změny. Úspěch zachová tutéž queue/current occurrence/Repeat a původní kontext, zavře dialog a ukazuje aktuální Cast. Lze vybrat Cast i při zastavené/prázdné frontě bez automatického spuštění; následující Play použije Cast. Návrat na Local a Cast → Cast zatím cíleně nenabízíme, budou testované samostatně. Shutdown zastaví vybraný Cast, odpojí jen jeho spojení a uklidí také místní GStreamer/discovery.
- Deset nových transportních testů: přesný duplicitní výskyt/fronta/Repeat a pozdní pozice; paused LOAD a ovládání/volume/mute; Next/EOS/Repeat bez lokální cache; idle výběr/nová fronta; chyba streamu bez zastavení starého Cast obsahu; rejected LOAD a pořadí rollbacku/pauza; neověřený Stop cíle bez souběžného restartu; Stop při přípravě a blokování nového zdroje; nutný LOAD ack i při shodné staré URL; shutdown. Navíc resolve ověřuje živé UUID a nespojuje chybějící cíl. Všech 612 offline testů prošlo. Čtyři QML kontroly 900×600/1280×800 × playing/paused bez varování: skutečné tlačítko Přepnout, zachování queue/pozice/pauzy, zavření dialogu, označení aktivního Castu a nový název výstupu. Screenshot 900×600 s pauzou vizuálně zkontrolován; git diff --check bez chyb. Skutečné Casty/síť jsou mockované.
- Skutečný test čeká: notebook přehrává skladbu → Výstupy → vyhledat → u konkrétního Audio Castu Přepnout. Ověřit stejnou skladbu/pozici, umlčený notebook, Play/Pause, seek, Next a hlasitost. Potom samostatný běh s pozastavenou skladbou a ověřením, že po přepnutí zůstane pauza. Po přijetí commit a navazující Cast → Local. Aplikace při úpravách neběžela; necommitováno nad 2b8de63.

## 0.3.78-dev – ruční přehled Cast zařízení a skupin, Michalem přijato

- Michal potvrdil commit 75e99a8 a povolil první Cast podkrok: ruční discovery a zobrazení, zatím bez výběru/přepnutí. Horní Výstupy otevře dialog s lokálním aktuálním výstupem; teprve Vyhledat zařízení zahájí síťové hledání. Bez hledání při konstrukci backendu, initialize nebo pouhém otevření dialogu.
- cast_discovery.py používá instalované PyChromecast CastBrowser + Zeroconf a dosavadní bezpečný _browser_devices_snapshot z CLI. Stejné filtrování audio/group a řazení podle názvu, přesná UUID pro odlišení shodných názvů; žádné natvrdo zadané názvy/IP. Nevolá find_casts/get_chromecasts/get_chromecast_from_cast_info, protože tyto cesty vytvářejí i objekty pro ovládání. Žádný Chromecast/media controller, wait/connect/play/stop na síťovém zařízení.
- Vlastní discovery thread, místní přerušitelný settle podle CLI (3 s první / 1 s refresh), metadata aktualizována do ukončení aplikace; později nalezené skupiny se doplní i po úvodním okně. Opakované hledání použije stejný browser. _castDevicesReady/Qt queued connection přenáší jen řádky, stav hledání a bezpečnou chybu, generační ochrana odmítá staré výsledky. Chyba dovolí znovu vytvořit scanner; shutdown signalizuje stop a worker uzavře discovery/Zeroconf mimo GUI thread.
- castState vždy začíná Toto zařízení. Vyhledávání je nezávislé na účtu a busy API workeru; nemění queue, aktuální objekt, pozici, přehrávání, prefetch, hlasitost ani stav přehrávací úlohy. Žádné přepínání ani zapamatování Cast cíle. Dialog má scrollovaný seznam, odlišení Skupina/Cast audio, prázdný stav, retry a Zavřít. Zavření dialogu již spuštěné discovery neukončuje, stejně jako živý CLI browser.
- Sedm nových offline testů: skutečný worker s mockovaným browserem/Zeroconf (filtr, UUID/shodné názvy, přejmenování a zmizení, refresh a cleanup), start error bez citlivých detailů, shutdown při inicializaci, žádný startup scan, explicitní scan/refresh, zachované audio/fronta/pozice při hraní i offline, retry/stale výsledky/thread start failure. Všech 601 offline testů a git diff --check prošlo.
- Dvě QML kontroly 900×600/1280×800 bez varování: horní tlačítko je v okně dostupné, otevření dialogu nic nehledá, explicitní hledání a guard opakování, deset dlouhých názvů/skupin se scrollováním, nezměněné audio/pozice, zavření/znovuotevření a refresh stejného scanneru, prázdný výsledek. Dialog 900×600 vizuálně zkontrolován. Síť/Cast pouze mockované, žádná skutečná zařízení se během kontrol nehledala ani neovládala.
- Michal skutečným testem 2026-10-29 potvrdil nalezení dvou zapnutých Audio Castů a skupiny Music. Třetí vypnutý Audio Cast se nezobrazil. Plán 8a přijatý; přepnutí audia dosud není implementované. Po commitu následuje samostatný Local → Cast krok. Aplikace při úpravách kódu neběžela, celek uložený v 2b8de63.

## 0.3.77-dev – odhlášení a první start bez účtu, Michalem přijato

- Michal potvrdil funkční přihlášení/obnovu 0.3.76. Výslovně schválil odhlášení GUI i sdíleného CLI účtu včetně samostatných login profilů, aby otestoval skutečné první přihlášení. Celek 0.3.76–0.3.77 společně přijatý a uložený v 75e99a8.
- Účet → Odhlásit… zobrazí potvrzení rozsahu (zastavení poslechu, prázdná fronta, přihlášení/profily a CLI). Zrušit neprovede změnu. logout odmítá souběžné zápisy/načítání/probe nebo stále běžící vlastní login proces. Stop audio a zneplatnění generací před vymazáním účtu; při chybě zastavení se odhlášení neprovede. stopPlayback nově vrací interně bool pro tuto kontrolu, dosavadní QML kontrakt se nemění.
- Po potvrzení klient/headers/účet odstraněny z paměti, fronta a přehledy vyprázdněny, staré výsledky zneplatněny. remove_login na workeru odstraňuje pouze cookie_file, state_file, LEGACY_AUTH_FILE a profiles_dir AuthManageru. Profilový symlink pouze odpojí, nesleduje jej do běžných browser dat. Pokusí se o všechny položky; neúspěch oznámí jako nedokončené odhlášení s možností opakování, nikoli plný úspěch.
- initialize bez AuthManager.session_exists nevolá API, neotevírá chybové okno ani neodkazuje na CLI; nabídne volbu přihlášení. Samotný browser jen po explicitním kliknutí. Zrušit nechá GUI odpojené a ovládání Účet dostupné. Po odhlášení lze aplikaci zavřít; nový start nabídne stejný první login. Automatické přehrávání/Cast se nezavádí.
- Čtyři nové offline testy: logout při poslechu a vyčištění credentials/profilů/GUI se zachováním běžného browser profilu, první start a cancel i následný nový login; částečné selhání a opakování; profilový symlink; guardy a selhání Stop zachovávající credentials. Celkem 14 testů přihlášení/odhlášení i všech 594 offline testů prošlo. Dvě QML kontroly 900×600/1280×800 bez varování: skutečná nabídka Odhlásit, zrušení potvrzení, odhlášení, první initialize bez souborů, cancel a nové přihlášení včetně obnovení knihovny. Dialog odhlášení 900×600 vizuálně zkontrolován, git diff --check bez chyb. Skutečné přihlášení ani osobní soubory se při kontrolách nemažou, všechny cesty a účet jsou mockované v dočasném adresáři.
- Michal skutečným testem 2026-10-29 potvrdil celý cyklus odhlášení, nový start bez účtu a nové přihlášení, včetně knihovny/přehrávání. Přihlášení a obnova 0.3.76 již potvrzené dříve. Celek 0.3.76–0.3.77 a plán 7 hotový a přijatý; po commitu pokračovat Castem. Aplikace při úpravách kódu neběžela.

## 0.3.76-dev – přihlášení a obnova účtu z GUI, Michalem potvrzeno

- Michal potvrdil plánovací commit 670b35b a povolil další krok přihlášení. Převzat existující mechanismus AuthManager: detect_browsers, _ensure_profile_permissions, _launch_command, _extract_cookies a formát auth-state.json. Bez input/CLI menu; původní login CLI a legacy_core.py se nemění.
- Účet → Přihlásit / obnovit přihlášení otevře modální dialog. Detekce podporovaných native/Flatpak browserů na workeru; volba konkrétního browseru, QProcess otevře dosavadní izolovaný profil. Standardní browser profil se neimportuje. Po ukončení procesu a výslovném potvrzení Převzít přihlášení se na workeru převezmou cookies a ověří get_library_playlists + neprázdný get_account_info/accountName. Žádné automatické potvrzení z pouhého zavření okna.
- login.py / LoginCandidate používá dočasný soukromý adresář vedle aktivních credentials, kopii manageru se stejným profiles_dir a vlastními cookie/state cestami. Ověření nemění živé cookies/state. Publish až na GUI threadu pro aktuální generaci, soubory 0600 přes os.replace, zálohy obou připravené před prvním přepisem a rollback při částečném selhání. Sdílený formát i místo původního přihlášení zachované; nic do Gitu.
- Zrušení v detekci, při prohlížeči i během ověřování: generační ochrana, cancel Event, terminate pouze vlastního procesu a žádný pozdější publish. Kandidát po zrušení/chybě uklidí staging, starý klient a přihlášení se při chybě ověření nemění. Shutdown navíc ukončí vlastní běžící browser proces. Dialog dovoluje retry při chybě browseru nebo ověření. Texty výjimek, cookies a odpovědi se nedostávají do hlášení; loguje se jen druh výjimky.
- Přihlášení vyžaduje Stop, bez právě probíhajícího audia, načítání nebo změn účtu/probes; běžná pauza nestačí. Po úspěchu generačně zneplatní staré rating/probe/paging odpovědi, vyčistí přehledy, frontu a účetní cache a připojí ověřeného klienta. initialized se dál vysílá až po busy=False a znovu načte příslušný přehled. Žádné automatické přehrání ani Cast. Chyba úvodního initialize už neodkazuje na terminál/CLI, ale na tlačítko Účet a kontrolu sítě.
- Deset nových offline testů: ověřené publish a vyčištění starých modelů, zrušení vlastního procesu, cancel během blokovaného ověření bez pozdního publish, chyba ověření bez citlivého textu, chybějící browser/launch failure/retry, rollback druhého souboru, stale výsledek, guardy audia/loading/busy/shutdown, první login bez souborů a odmítnutí anonymního account response. Skutečné credentials/síť/browser nepoužity; řízený proces Pythonu a dočasné mockované soubory. Všech 590 offline testů prošlo. Dvě QML kontroly 900×600/1280×800 bez varování: skutečné menu Účet, volba browseru, cancel, start, explicitní převzetí, ověřené dokončení a obnovení knihovny. Dialog 900×600 vizuálně zkontrolován; tmavé pozadí/hlavička zaručují čitelnost i s výchozím světlým stylem Controls. git diff --check bez chyb.
- Skutečný test čeká: nejprve Účet → Přihlásit / obnovit přihlášení → Zrušit. Potom otevřít vybraný browser, ověřit vlastní YTM knihovnu, celé přihlašovací okno zavřít a Převzít přihlášení; ověřit název účtu, knihovnu a běžné přehrávání. Neodstraňovat dosavadní credentials kvůli testu prvního přihlášení. Aplikace při úpravách neběžela, zatím necommitováno nad 670b35b. Po přijetí pokračovat Castem.

## Rozhodnutí 2026-10-29 – obnova přehrávání odložena po 1.0

- Michal obvykle začíná poslech znovu a výslovně odložil celý bod 6: ukládání/obnovení fronty, skladby/pozice, Shuffle, Repeat, Mixu a zdrojového kontextu. Nejde o podmínku desktopové 1.0.
- Odstraněny pouze vlastní rozpracované necommitované změny obnovy: dialog a backend vráceny přesně na HEAD 384c9fc, nové resume.py a test_resume.py odstraněny. Rozpracovaná funkce nebyla přijata ani commitována. Verze aplikace zůstává 0.3.75-dev; mění se jen dokumentace.
- Odkazy 0.3.75-dev jsou přijaté a uložené v 384c9fc. Dále přihlášení z GUI → Cast → MPRIS → kontrola, vzhled, instalace/spouštěč a příprava vydání. Přihlášení účtu se neodkládá.
- Michal upřesnil seznam odložených funkcí: (1) stahování a správa stažené hudby, (2) uložení fronty při vypnutí a její obnovení po zapnutí aplikace.
- Port pro Sailfish OS / Silica je první navazující projekt hned po desktopové 1.0, před odloženými rozšířeními. Přetahování myší zůstává námětem; další cache seznamů se podle rozhodnutí 2026-10-28 nyní neřeší.

## 0.3.75-dev – kopírování a otevírání odkazů, Michalem přijato

- Michal potvrdil commit 3e299c8 a povolil plán 5d. public_links.py sestavuje pouze https://music.youtube.com: song/video → watch?v=videoId, album/single/EP → browse/MPRE…, artist → channel/UC… (normalizace knihovního MPLA aliasu), konečný PL/OLAK5uy playlist → playlist?list=… (normalizace VL aliasu). Bez API dotazu a bez odvození kolekce z první skladby nebo jejího playlistu.
- Backend publicLinkFrom kontroluje konkrétní řádek i upload metadata; detailPublicLink používá pouze vlastní metadata kolekce. Typy upload_*, entityId, privátní ID, profily/podcasty/dynamické Mixy a LM/SE nemají akci. Validace dovoluje jen přesné kanonické YTM URL s ASCII ID, nikoli cizí domény, parametry navíc či fragmenty. ID ani URL se při akcích nelogují.
- copyPublicLink zapisuje do systémové QGuiApplication.clipboard; openPublicLink předává QUrl přes QDesktopServices.openUrl do výchozího prohlížeče. Při chybě otevření či chybějící schránce nezobrazuje úspěch. Akce nezávisí na connected, při shutdown jsou blokovány. Neprovádějí zápis do účtu ani nemění soukromí playlistu.
- QML: ⋮ jednotlivé skladby/videa a horní ⋮ kolekce má dvě nové položky. Cílová URL zachycena při otevření menu, takže pozdější změna modelu nebo navigace nezamění cíl; multivýběr odkazy nenabízí. Kolekční menu dostupné pro známý odkaz i offline/busy, síťové akce zůstávají guardované; collectionPlaylistSave má nyní explicitně connected i při offline otevření menu. Žádné nové akce u Nahraných.
- Pět nových offline testů: druhy/aliasy/přesná ID, nepodporované/privátní/malformed položky a URL, všechny zdroje/výskyty a zachycený cíl offline při hraní se zachováním fronty/času/výběru/účtu, návrat metadat historie i prázdná kolekce, chyby prohlížeče/schránky a shutdown. Prošlo všech 580 offline testů a git diff --check. Dvě QML kontroly 900×600/1280×800 bez varování: skutečná schránka, mockovaný prohlížeč, offline nabídky skladby/alba/interpreta/playlistu, zachycený cíl po navigaci a skrytí u upload_song. Bez síťových dotazů a skutečného otevírání prohlížeče.
- Michal skutečným testem 2026-10-29 potvrdil kopírování i otevření odkazů pro album, interpreta, playlist a následně také jednotlivou skladbu. Plán 5d i celý bod 5 přijatý a hotový. Nabídku skladby nejprve přehlédl kvůli jiné pozici; po nalezení potvrdil funkčnost, změnu umístění nepožadoval. Aplikace při úpravách kódu neběžela. Uloženo v commitu 384c9fc.

## 0.3.74-dev – delší ověřování odběrů, Michalem přijato

- Načten celý felismusic-diagnostic(7).log. Všechny čtyři akce mají platné ovládání a shodný kanál; odpověď zápisu nemá status a kontroly po ní skutečně běží, bez parserové chyby. Zrušení job 5 a 9 vracelo subscribed=True ve všech třech čteních, přidání job 12 vracelo False. Přidání job 8 vrátilo False, False, True; potvrzení až 3,548 s po dokončení zápisu. Pozdější preflight po neověřeném zrušení už ukazuje False. Log tedy prokazuje opožděný stav YTM, nikoli chybu channelId nebo odmítnutí response status. Žádné zápisy při analýze.
- _artist_subscription_verify_delays rozšířeno z (0, 0.5, 1.5) na (0, 0.5, 1.5, 3, 5, 5): nejvýše šest kontrol, součet prodlev 15 s plus délky požadavků. Vše přes _closing.wait, ukončení aplikace přerušitelné. První potvrzené čtení okamžitě skončí bez zbývajícího čekání. Chybné channelId se stále odmítá ihned. Při trvale neověřeném výsledku stav zůstává neznámý a původní hlášení/zneplatnění se zachová; úspěch se neodhaduje z HTTP 200.
- Subscribe/unsubscribe se stále odešle právě jednou, při externě již požadovaném stavu ani jednou. Audio a fronta se nemění. Zachována diagnostika 0.3.73 pro případ skutečně delší prodlevy; obnova přehledu až po potvrzení.
- Dva nové testy: původní stav i po třetím čtení a potvrzení až šestým pro oba směry, s reálným produkčním plánem a mockovanými hodinami; třetí úspěšné čtení vynechá zbývající delší prodlevy. Kontrola jediného zápisu, správné propagace stavu a zachování guardů. Všech 15 testů odběrů i celkem 575 offline testů prošlo; git diff --check bez chyb.
- Michal skutečným testem 2026-10-29 potvrdil funkční přidání i zrušení odběru včetně ověření. Plán 5c a celek 0.3.71–0.3.74 přijatý; po commitu následuje plán 5d – kopírování a otevírání veřejných odkazů. Celek uložen v commitu 3e299c8; aplikace při úpravách kódu neběžela.

## 0.3.73-dev – diagnostika přetrvávající chyby ověření odběrů

- Michal skutečným testem potvrdil: subscribe i unsubscribe funguje, ověření obou stále selže i po 0.3.72. Opožděný readback tedy nebyl prokázán jako příčina a samotné opakování čtení problém nevyřešilo. 0.3.71–0.3.72 nejsou přijaty.
- Read-only aktuální účet: get_artist přes katalogové browseId Machine Head i přes skutečný odběrový channelId vrací shodné explicitní subscribed=True a stejný channelId; Machine Head je také v get_library_subscriptions (25 položek). Tato čtení po akci nerozlišují chybu během akce. Žádné nové zápisy do účtu.
- Volitelný --debug nyní vypíše subscription.preflight (wanted, controls_valid, channel_matches, subscribed), write_begin/write_end (pouze normalizovaná kategorie status), readback (pokus + stejné booleany), read_error/failed (jen druh výjimky) a cancelled. Bez jmen, ID kanálů, odpovědí, cookies či textu výjimek. Rozliší se odmítnutý status návratu, starý stav, jiný kanál a chyba parseru/čtení. Úspěch, účtové operace i počet zápisů se nemění.
- Nový regresní test kontroluje skutečné strukturované debug řádky při odmítnutém response status a trvale starém readbacku, počet kontrol a nepřítomnost soukromého obsahu/ID. Všech 13 testů odběrů i celkem 573 offline testů prošlo; git diff --check bez chyb.
- Další krok: spustit ./run-gui.sh --debug s tee /tmp/felismusic-diagnostic.log, zkusit jednu změnu Machine Head a dodat nový log. Teprve konkrétní větev umožní cílenou opravu. Aplikace při úpravách neběžela, necommitováno nad 992ec71.

## 0.3.72-dev – opakované čtení při ověřování odběru, čeká na skutečný test

- Michal nahlásil chybu ověření přidání i odebrání odběru a potvrdil, že odběr Machine Head se ve skutečnosti zapnul. Log felismusic-diagnostic(6).log: preflight, subscribe i readback HTTP 200, celé 1,178 s; nejde o timeout. Read-only ověření po opětovném otevření potvrdilo subscribed=True, browseId UCtfwRuF3Jq39iqF1H7TYzHw a odlišný skutečný odběrový channelId UC5mX9jQdmMRzCLfOJmeyhsg. Žádné skutečné zápisy do účtu při diagnostice.
- Původní jediné okamžité kontrolní čtení je citlivé na opožděný stav. _verify_artist_subscription nyní nejvýše třikrát čte get_artist stejného browseId s odstupy 0 / 0,5 / 1,5 s. Úspěch pouze při explicitním požadovaném subscribed a stejném channelId; odlišný kanál okamžitě odmítne. Dočasná výjimka parseru/čtení či chybějící stav mohou při dalším čtení uspět. Uzavření aplikace čekání přeruší. Žádné opakování subscribe/unsubscribe a žádné optimistické potvrzení z pouhého HTTP 200.
- Trvale nepotvrzený stav zachová dosavadní chybu a zneplatnění ovládání ve snapshotech. Obnova přehledu a potvrzených metadat zůstává až po ověření. Přehrávání, fronta a knihovní scope se nemění.
- Čtyři nové regresní testy: opožděný subscribe i unsubscribe, obnova po chybě čtení a missing state, odmítnutí cizího kanálu, přerušení při ukončení. Stávající test nadále kontroluje trvale starý stav bez opakování zápisu. Celkem 12 testů odběrů a všech 572 offline testů prošlo; git diff --check bez chyb.
- Skutečný test 0.3.72 čeká: Machine Head → ⋮ → Zrušit odběr / Odebírat; ověřit přepnutí menu bez chyby a stav po znovuotevření. Aplikace při úpravách neběžela. Necommitováno nad 992ec71.

## 0.3.71-dev – odběry online interpretů, čeká na skutečný test

- Michal potvrdil commit 992ec71 a povolil plán 5c. Menu ⋮ katalogového i knihovního interpreta: Odebírat / Zrušit odběr podle explicitního boolean subscribed. Nahrané interprety, profily ani jiné druhy detailů nepřepisujeme.
- _artist_subscription_controls přijímá pouze skutečné subscribed a channelId UC z get_artist, nikoli odhad z browseId či přítomnosti v knihovně. Vrácené odběrové channelId se může lišit od katalogového browseId. MPLA se odstraňuje jen z knihovního browse aliasu při kontrolním get_artist, nikdy ze skutečného cíle odběru.
- changeArtistSubscription znovu ověří stav a shodu vráceného channelId, odešle jediný subscribe_artist(channelId) nebo unsubscribe_artists([channelId]) a ověří readback. Pokud externí změna již přinesla požadovaný stav, nic nepřepne zpět. Chyba nebo nepotvrzený výsledek zneplatní ovládání v příslušném detailu a snapshotech; žádné automatické opakování zápisu. Offline/busy/closing a neplatný stav blokovány.
- Existující přehled Knihovna → Interpreti se po potvrzení obnoví přes dosavadní get_library_artists, neodvozuje se, které karty mají kvůli odběru zmizet. Nezaměňuje se za nový seznam get_library_subscriptions ani se nemění dosavadní knihovní počet skladeb. Samostatné selhání obnovy přehledu zachová potvrzený odběr a zobrazí zprávu pro opětovné otevření sekce.
- Sdílená _update_collection_library_views rozšířená o artist/artistSubscription a kanálovou identitu; zachová řazení, správnou sekci a snapshoty pro cover/Zpět, včetně druhé browse varianty stejného kanálu. Audio, čas, fronta/výskyty, Like skladeb, knihovní songScope, alba/singly a jejich navigace se nemění. Nepoužívá se rate_song ani edit_song_library_status.
- **568 offline testů prošlo**, osm nových: subscribe/unsubscribe na jiný skutečný kanál než browse při hraní/coveru, knihovní alias a scope, missing/changed target/upload/profile, externí idempotence, write/readback chyby bez opakování, blokovaný zápis/navigace, chyba obnovy přehledu/offline/closing a aktualizace jiné browse varianty téhož kanálu. API/audio mockované, všechny album/playlist regrese také prošly.
- **Čtyři QML kontroly 900×600/1280×800 × běžný/knihovní interpret** bez varování: skutečné nabídky a text Odebírat/Zrušit odběr, aktivace obou akcí, busy guard, nepřerušené audio/čas, skrytí u Nahraných a chybějícího stavu. Omezené read-only ověření skutečného knihovního interpreta potvrdilo explicitní boolean a platné UC channelId, které se skutečně liší od normalizovaného browseId. Žádné zápisy do účtu ani přehrávání. git diff --check prošel.
- Skutečný test: otevřít online interpreta → ⋮ → Odebírat, ověřit změnu textu na Zrušit odběr a zkusit i zrušení. Zkontrolovat návrat coverem a u knihovního interpreta zachované Skladby/Všechny skladby. Po přijetí commit, potom plán 5d – kopírování/otevírání veřejných odkazů. Zatím necommitováno nad 992ec71.


## 0.3.70-dev – oprava filtrů knihovního hledání, Michalem přijato

- Michal skutečně potvrdil přidání i odebrání cizího playlistu 0.3.69, současně nahlásil KeyError v Hledat → Knihovna pro Videa/Playlisty/Profily/Podcasty/Epizody. Screenshot image(20261029-120500).png načten; odpověď obsahuje pouze reloadContinuationData, bez contents požadovaného parserem.
- Ověřeno read-only na skutečném API se stejným dotazem metal: knihovna bez filtru vrátila 9 výsledků typů album/artist/song; filtr songs vrátil 6 skladeb; videos vyvolalo KeyError. Žádné zápisy do účtu ani přehrávání.
- Rozsah library má v QML pouze Vše, Skladby, Alba, Interpreti. Katalog nadále všech devět voleb, uploads stále pouze Vše. Stávající selectSearchScope resetuje nepodporovanou předchozí volbu na all; podporovanou zachová. Backend stejným whitelistem chrání přímé volání či starý kontext: neplatný knihovní filtr odstraní, scope=library zůstane. Nepřepíná se tiše do katalogu a nezakrývají se skutečné chyby sítě/API.
- **560 offline testů prošlo**, git diff --check bez chyb. Pět nových offline kontrol: všechny nepodporované kombinace bez neplatného filter, podporované library filtry, nezměněné katalogové filtry, uploads bez filtru, prázdné výsledky a hlášení skutečné chyby. Dvě QML kontroly 900×600/1280×800: klikání scope tlačítek ze všech pěti problémových kategorií, reset na Vše, počet voleb, zachované Alba, uploads a návrat; odpovídající skutečné volání backendu. Bez QML varování, API mockované.
- Aplikace při opravě neběžela. Playlistové knihovní akce 0.3.69 i hledání 0.3.70 Michalem přijaté 2026-10-29. Michal porovnal webové YTM a potvrdil stejný rozsah knihovního hledání bez Playlistů; výslovně nepřidávat vlastní hledání nad uloženými playlisty. Oba kroky uložené ve společném commitu 992ec71, potom odběry interpretů.
- Skutečný test: Hledat → Knihovna nabízí jen podporované čtyři volby; pro playlisty, videa, profily, podcasty a epizody použít YT Music. Zkusit přechod z katalogových Videí/Playlistů do Knihovny a zpět, knihovní Skladby/Alba/Interpreti a Nahrané; žádná původní chyba KeyError.


## 0.3.69-dev – cizí playlist přidat/odebrat z knihovny, Michalem přijato

- Michal potvrdil commit 27e194b a povolil další podkrok plánu 5: playlisty v knihovně. Pouze konečné cizí playlisty, bez změny jejich obsahu; vlastní playlisty mají nadále samostatnou editaci/smazání, bez nabídky bookmark remove. Mixy/systémové seznamy a albumové audio playlisty vyloučeny.
- Nový playlist_library.py sdílí přesný parser isToggled a dvojice LIKE/INDIFFERENT z album_library.py. Vyžaduje owned=False, shodné playlist ID v hlavičce/cíli a normalizuje VL prefix. Žádné odvozování stavu z pouhé přítomnosti v knihovním seznamu nebo z jednotlivých skladeb.
- PlaylistPages zachytí ovládání ze stejné první odpovědi, bez dalšího požadavku a bez spotřebování pokračování. Kontrolní čtení load_library_playlist používá kopii klienta a get_playlist(limit=0), nikoli celý playlist. Akce může být dostupná už při načítání prefixu, protože členství nezávisí na úplnosti seznamu skladeb.
- changePlaylistLibrary znovu načte stav/ownership přesného cíle, při nutnosti odešle jediný rate_playlist LIKE/INDIFFERENT a ověří readback. Externí změna do požadovaného stavu je idempotentní a neobrací se zpět. Chyba zneplatní uložené ovládání i v load/snapshotech; znovuotevření nutné před dalším pokusem, žádná automatická repetice.
- Po ověření se obnoví přehled přes get_library_playlists ve stávajícím rozsahu 500; zachovají se pending nově vytvořené vlastní playlisty a filtrování skutečně smazaných. Samostatné selhání obnovy nepřepisuje potvrzenou změnu členství a nevede k opakování zápisu.
- _update_collection_library_views nyní sdílí albumovou a playlistovou synchronizaci; aktualizuje jen správnou sekci/kind/ID, uchová řazení a prázdné přehledy. U playlistu také živé load.meta a stream.load, aby pokračování/cover neobnovilo starý stav. Audio, aktuální objekt/čas, přesné setVideoId, pořadí, duplicity i vlastní playlisty beze změny.
- **555 offline testů prošlo**, jedenáct nových kontrol: add/remove a autoritativní přehled/own karty/cover během hraní, blokace vlastních a speciálních cílů, změna ownership/ID při preflightu, VL alias a idempotence, blokovaný požadavek/navigace/opakování, chyby zápisu/readback bez smazání, pending own karty a chyba obnovy přehledu, offline/closing/missing controls, load metadata a cover po přidání; parser jednoho požadavku; skutečný instalovaný PlaylistPages parser se stavem z první hlavičky a nezměněným pokračováním.
- Dvě QML kontroly 900×600/1280×800 bez varování: skutečné menu, text add/remove, aktivace obou akcí, busy/opakování, nepřerušené audio/čas, skrytí u uploadu/missing controls i vlastního playlistu a zachování vlastní akce smazání. Účet/audio mockované.
- Omezená read-only kontrola skutečného účtu: knihovní přehled a dva konečné PL playlisty. Vlastní vrací owned=True bez ovládání, cizí owned=False s explicitním ovládáním. Žádný zápis do skutečného účtu, smazání, úprava obsahu nebo přehrávání.
- Skutečný test: otevřít cizí online playlist → ⋮ → Přidat/Odebrat playlist z knihovny, ověřit přepnutí menu, přehled Playlistů, cover a pokračující audio. U vlastního playlistu má být pouze dosavadní editace/smazání. Po přijetí commit, potom odběry interpretů jako samostatný podkrok. Zatím necommitováno nad 27e194b.


## 0.3.68-dev – album v knihovně včetně opravy stavu, Michalem přijato

- Michal oznámil chybu ověření po přidání alba, které se ve skutečnosti uložilo. Přílohy se neobjevily přímo v tahu, ale podařilo se přečíst felismusic-diagnostic(5).log a screenshot image(20261029-114158).png. Screenshot hlásí, že YTM zatím nevrátilo požadovaný stav; nejde o timeout.
- V logu api.album_library_action: předběžný browse 0,825 s / HTTP 200, write endpoint 0,695 s / HTTP 200, následný browse 0,413 s / HTTP 200; RuntimeError po celkových 1,972 s. Obnova celého přehledu Alb se ještě nespustila.
- Read-only kontrola přes přesné album ID z aktuální skladby ukázala isToggled=True, defaultServiceEndpoint.likeEndpoint.status=LIKE a toggledServiceEndpoint.likeEndpoint.status=INDIFFERENT. Oba endpointy míří na shodné audioPlaylistId. Instalovaný parser zároveň vrací likeStatus=INDIFFERENT: proto nelze jeho výchozí údaj ani samotnou default akci použít jako aktuální členství.
- Chyba byla v našem adaptéru album_library.py. Endpointy zůstávají pevné; isToggled vybírá, která akce je nyní nabízena. Aktivní INDIFFERENT znamená možnost odebrat, tedy uložené album. Nově se vyžaduje skutečný boolean isToggled, oba opačné LIKE/INDIFFERENT endpointy a shodný přesný cíl. Nejednoznačný či chybějící stav se stále odmítne.
- Testovací odpovědi nyní odpovídají skutečnému YTM: default LIKE zůstává stejné před i po změně, mění se isToggled. Doplněná přímá regrese uloženého alba a test chybějícího příznaku. Add/remove, idempotence, guardy, neověřené zápisy a UI znovu ověřeny s těmito odpověďmi.
- **544 offline testů a dvě QML kontroly (900×600/1280×800) prošly**, git diff --check bez chyb. Aplikace před opravou neběžela (ověřeno procesy). Skutečný účet použit jen pro čtení, žádný opravný/repetiční zápis neproveden. Michal potvrdil přidání i odebrání jako funkční 2026-10-29; celek 0.3.67–0.3.68 přijatý. Implementace alba i oprava uložené v 27e194b.
- Nový skutečný test: znovu otevřít již uložené album a ověřit Odebrat album z knihovny. Pak odebrat a případně znovu přidat; text se má přepnout bez chybného hlášení. Přehrávání/Fronta/cover zůstávají součástí kontrolního rozsahu.


## 0.3.67-dev – celé online album přidat/odebrat z knihovny, čeká na skutečný test

- Michal potvrdil commit 4485cba a povolil první podkrok plánu 5: online alba. Playlisty, odběry a odkazy zvlášť. Menu ⋮ otevřeného alba má Přidat album do knihovny / Odebrat album z knihovny jen při skutečně dostupném ovládání.
- Nový album_library.py: load_catalog_album na mělké kopii klienta zachytí odpověď téhož get_album, bez dalšího počátečního požadavku a bez změny sdíleného klienta. Pouze tlačítka přesné albumové musicResponsiveHeaderRenderer, skutečný defaultServiceEndpoint.likeEndpoint s LIKE/INDIFFERENT a target.playlistId shodný s audioPlaylistId. Nejednoznačné/chybějící/jiné cíle se odmítnou, parserův výchozí likeStatus není důkaz stavu. Nahraná alba toto ovládání nemají.
- changeAlbumLibrary validuje kind/ID/connected/busy/closing, načte čerstvé ovládání stejného browseId, odešle jednou rate_playlist na přesné albumové ID s LIKE/INDIFFERENT a ověří další odpovědí. Pokud externí změna už přinesla požadovaný stav, nic nepřepíná zpět a nezapisuje. Chyba či nepotvrzený výsledek zneplatní uložené ovládání v detailu a jeho snapshotech; další pokus vyžaduje znovuotevření alba. Žádné automatické opakování, rate_song ani edit_song_library_status.
- Po ověření se přehled Alb obnoví z get_library_albums ve stávajícím rozsahu core.LIBRARY_LIMIT, s lokálním zachováním A–Z/Z–A a původním pořadím nedávno přidaných. Stav bookmarku alba není totéž jako přítomnost v přehledu Alb (může souviset s jednotlivými uloženými skladbami), proto se karta nemaže podle domněnky. Při selhání obnovy přehledu zůstává ověřený stav alba a zpráva vyzve k znovuotevření sekce Alba; zápis se neopakuje.
- Aktualizují se pouze metadata a přehledové/navigační snapshoty, včetně prázdného albumového přehledu a návratu coverem. Nový library_snapshot_section u playback origins bezpečně rozlišuje prázdné seznamy alb od jiných sekcí. Fronta, její výskyty, audio/čas/Repeat a hodnocení jednotlivých skladeb se nemění.
- **543 offline testů prošlo**, deset nových kontrol: parser přesné hlavičky/cíle/stavu a nedotčený klient, missing/ambiguous/mismatched ovládání, add/remove a knihovní karty/cover při hraní alba, idempotentní externí změna, chyby zápisu a readback bez dalšího pokusu, pending/opakované akce/offline/upload/změna detailu, prázdný snapshot, autoritativní přehled při zachování alba kvůli skladbám a samostatné selhání obnovy přehledu. API/audio mockované.
- Dvě QML kontroly 900×600/1280×800 bez varování: skutečná nabídka, add/remove text, aktivace obou akcí, busy guard a blokování opakování, nerušené audio/čas, skrytí u uploadu a chybějícího ovládání. Omezená read-only kontrola skutečného účtu: první knihovní album z dotazu limit=1 vrátilo jednoznačný ovládací prvek se stavem inLibrary=False; žádné zápisy ani audio a žádné výpisy auth či odpovědí. To potvrdilo potřebu neodvozovat členství z pouhé přítomnosti karty v přehledu.
- Skutečný test: otevřít online album → ⋮ → Přidat/Odebrat album z knihovny, ověřit změněný text menu, přehled Alb, pokračující přehrávání a cover. Zkusit přidání i odebrání. Po přijetí commit, potom samostatně playlisty v knihovně. Zatím necommitováno.


## 0.3.66-dev – metadata hlaviček alb a playlistů, Michalem přijato

- Michal potvrdil commit 06577cf a povolil plán 4. Rozsah: katalogová alba, online playlisty a dostupná metadata nahraných alb; jiné typy detailů zachovávají původní hlavičku. Žádné nové API požadavky ani zásahy do přehrávání/účtu.
- _collection_header uchová z již načtené odpovědi skutečného interpreta alba / autora playlistu, čtyřmístný rok, celkový počet, textovou délku a obal bez video fallbacku. Chybějící údaje se neodvozují z první skladby ani z jiného objektu. detailHeaderSummary rozlišuje plný seznam, načtený prefix a dostupné výskyty oproti celkovému počtu (včetně duplicit).
- Délka se přesně sečte jen u úplného seznamu se známými kladnými délkami všech přehratelných řádků. Chybějící délka není nula. Jinak se použije pouze původní textová délka od YTM, pokud je dostupná; parserem spočítané duration_seconds se ignoruje, protože u prvního bloku je jen součtem prefixu. Při odfiltrovaných nepřehratelných řádcích je lokální součet označen jako délka dostupných skladeb.
- Kompaktní CollectionHeader doplněn o dostupný obal 44×44 a jednu metadatovou řádku pod názvem. Obě textové řádky elidují dlouhý obsah, metadata lze přečíst tooltipem. Nezvětšuje se hlavička do velkého banneru, nabídka ⋮ zůstává dostupná.
- Hlavičková data jsou v detailMeta/header a tím i v navigačních/přehrávacích snapshotech. Doplněné také při obnově přes pending playlist moves, úspěšném přesunu nebo odebrání; odebrání aktualizuje celkový počet a zahodí starou serverovou textovou délku.
- **533 offline testů prošlo**, osm nových kontrol: alba/metadata/obal/přesný součet/duplicity, autor playlistu a cover návrat, neúplné délky vs serverový text, nedostupné skladby/počty a označení délky, upload album s chybějícím rokem/umělcem, neplatné údaje/prázdný detail/oddělení interpreta a dynamického Mixu, přesun+odebrání a přepočet metadat; navíc dvoublokový playlist s průběžným počtem a délka až po dokončení. Existující artist navigační test rozšířen tak, aby nové header pole neporušovalo jeho kontrolu identity alba.
- **Čtyři QML kontroly 900×600/1280×800:** album/playlist s obalem a metadaty, dlouhý název bez překrytí ⋮, nerušené audio, cover z duplicitního playlistového výskytu, načtený prefix a doplnění správného celku/délky. Bez QML varování, screenshot 900×600 vizuálně zkontrolován. API/audio/thumbnail mockované, obal testován lokálním SVG. git diff --check prošel.
- Skutečný test: otevřít album, playlist i nahrané album, porovnat dostupného autora/rok/počet/délku a obal. U dlouhého playlistu sledovat načteno/celkem a délku po dokončení. Ověřit cover a případně odebrání z vlastního playlistu. Michal potvrdil funkčnost 2026-10-29; plán 4 přijatý a hotový. Uloženo v 4485cba, potom plán 5 – knihovna a odběry po samostatných funkcích.


## 0.3.65-dev – hodnocení vybrané skladby přes menu, Michalem přijato

- Michal potvrdil commit f169537 a povolil navazující hodnocení jiné než aktuální skladby. Nový rateTrackFrom(source,index,wanted) zachytí přesné videoId před asynchronním zápisem; explicitní LIKE/DISLIKE/INDIFFERENT bez toggle a bez spuštění skladby či předchozího watch dotazu. Guardy: druh skladby/ID/zdroj/index, účet/připojení, closing, probíhající zápis.
- QML jednotlivá skladba → ⋮ → Hodnocení… → Oblíbená / Neoblíbená / Zrušit hodnocení. Známý LIKE/DISLIKE označen ✓. Stejná dostupnost typů jako dosavadní playerCanRate (song/video/upload_song s ID), multivýběr skrytý, offline a pending write neaktivní. Neznámý stav se nevydává za známý.
- Menu mění lokální modely až po úspěšné odpovědi YTM; chybová odpověď STATUS_FAILED nebo výjimka zachová data a odemkne další akci. Žádné automatické opakování zápisu. Horní tlačítka si ponechávají optimistický toggle a rollback, nově sdílejí _submit_rating_write a globální guard pro souběžné zápisy. Zachován současný kontrakt rate_song (odpověď nemusí mít status); explicitně neúspěšný status se odmítne.
- _rating_action_video_id a generace chrání potvrzenou změnu před starými dotazy na stav. Po přechodu na cílovou skladbu během zápisu se aktualizuje i playerLikeStatus; nesouvisející aktuální dotaz na rating se nezahazuje. Změna audia/času/fronty/pořadí není součástí akce.
- _propagate_like_status nově aktualizuje i aktivní load snapshoty, aby cover nebo hydratace již načteného obsahu nevrátila staré hodnocení. Duplicity se hodnotí podle videoId (hodnocení patří skladbě, ne výskytu). Známý seznam Oblíbených se obnoví stávající loadLiked cestou.
- **525 offline testů prošlo**, `git diff --check` bez chyb. Devět nových offline integrací pro explicitní tři stavy/unknown bez lookupu, propagaci do duplicit/modelů/coveru při hraní jiného titulu, blokovaný zápis + navigaci/změnu aktuální skladby, chyby a uvolnění guardu, horní toggle/rollback a souběh, staré rating probes i neztracený nesouvisející probe, aktivní load snapshoty/Oblíbené a neplatné cíle/offline/closing. API/audio mockované, žádné změny skutečného účtu.
- Dvě QML kontroly 900×600/1280×800: skutečné menu a rating popup, dostupnost tří akcí a známý stav, DISLIKE/Clear/LIKE, zablokování opakované akce během požadavku, nezměněné přehrávání jiné skladby a aktualizovaný znak ✓, offline a multivýběr. Bez QML varování. Screenshot 900×600 vizuálně zkontrolován.
- Skutečný test: během hraní jiné skladby otevřít ⋮ → Hodnocení…, nastavit Oblíbená/Neoblíbená/Zrušit a znovu otevřít menu/Informace. Vyzkoušet také tentýž titul jako aktuální skladba a horní tlačítka. Michal potvrdil funkčnost 2026-10-29. Plán 3 (Informace i hodnocení) přijatý a uzavřený. Hodnocení uložené v 06577cf; potom plán 4 – údaje v hlavičkách.


## 0.3.64-dev – Informace o vybrané skladbě, Michalem přijato

- Michal potvrdil commit 64e4e1a a povolil první podkrok plánu 3: pouze Informace o skladbě z menu, hodnocení zvlášť. Aktuální Info se zachovává.
- Nový trackInfoFrom(source, index) vrací oddělený snapshot dostupných metadat z modelu. Validuje zdroj/index a druh song/video/upload_song s videoId. Bez API požadavku, přehrání, změny audia/času/fronty/výběru/zdroje. Dostupná metadata: název, interpret, album, délka, thumbnail a známé hodnocení; chybějící hodnoty Nezjištěno/Neuvedeno/Neznámá. U právě aktuálního řádku Fronty využije známou playerDuration a playerLikeStatus.
- Sdílený trackInfoDialog má selectedInfo snapshot nebo živé information pro horní Info. Při přechodu na jinou skladbu se menu snapshot nemění; nové otevření horním Info resetuje na aktuální přehrávání. U zdrojů mimo Frontu nezobrazuje údaje o jiné aktuální frontě; pozice/název fronty jen u queue snapshotu. Při otevření z Fronty jsou to hodnoty k okamžiku otevření.
- Menu ⋮ → Informace u jednotlivých online i nahraných skladeb z knihovny/detailu/hledání/historie/Oblíbených/Fronty; při multivýběru skryté. Nevyžaduje připojení ani spuštěné audio, lze i nad načteným prefixem.
- **516 offline testů prošlo**, čtyři nové integrace: všechny zdroje/druhy bez spuštění a sítě, přesná duplicitní queue položka a aktuální runtime data, zachované audio/čas/fronta/výběr/zdroj a snapshot při změně modelu, chybějící údaje a neplatné cíle. **Dvě QML kontroly 900×600/1280×800 bez varování:** skutečné menu/otevření dialogu, duplicitní výskyt, přechod Next při otevřeném snapshotu, horní Info a jeho živá aktualizace, jiná knihovní skladba bez údajů aktuální fronty, skrytí při multivýběru. Screenshot 900×600 vizuálně zkontrolován. API/audio/thumbnail/probe mockované. git diff --check prošel.
- Skutečný test: ⋮ → Informace u jiné než aktuální skladby v playlistu/knihovně/Frontě, zkusit i nahranou. Přehrávání má pokračovat, dialog ukazuje zvolenou skladbu; horní Info stále aktuální. Michal potvrdil funkčnost 2026-10-29. Připraveno ke commitu, potom samostatně hodnocení z menu. Implementace a tests/test_track_info.py uložené v f169537.


## 0.3.63-dev – přesouvání výskytů přímo ve Frontě, Michalem přijato

- Michal potvrdil commit 76444a3 a povolil přesouvání. Nový moveQueueItem(index, direction) přesune jen konkrétní objekt fronty o jeden řádek. Kontroluje hranice/směr, closing, přechod přehrávání a čekání na nové skladby. Bez požadavků na API a bez změny zdrojového seznamu.
- Aktuální objekt se dohledá po přesunu podle identity, současně se přesunou _queue_source_indices a nastaví track marker. Audio, pozice, metadata/hodnocení, pauza/Stop, Repeat a Shuffle/Mix pokračují. Model používá rowsMoved, nikoli přestavbu fronty. Origin kontext/index i manuální a playlistové bindingy zůstávají.
- Při změně nástupce se zneplatní starý prefetch a připraví nový. _guiOrderEdited chrání ručně změněné pořadí před pozdější synchronizací pořadí uloženého playlistu; jednotlivé odebrání v uloženém playlistu dál synchronizuje přesné bindingy. Nezneužívá se shuffle_active.
- QML pouze ve Frontě bez multivýběru: Posunout nahoru / Posunout dolů, na hranici neaktivní. Přesouvání načteného prefixu funguje během dalšího načítání; během EOS čekání se dočasně nepovolí, aby kurzor pokračování nezměnil význam.
- **512 offline testů prošlo**, osm nových: přesné duplicity/aktuální objekt/historie, čas/rating/Repeat/zdroj/cover bez zápisu do API, změna prefetch a EOS/Previous, pauza/Stop/Shuffle/manuální kopie, pending odebrání aktuální, ochrana ručního pořadí proti playlist sync a zachované removal bindingy, guardy, doplnění dvoublokového playlistu po přesunu, zahození staré radio refill odpovědi a úspěšné nové doplnění.
- **Dvě QML kontroly 900×600 a 1280×800** bez varování: skutečné nabídky, disabled hranice, přesun aktuální i duplicitní položky, správný queue index a zdrojové indexy, nezměněné audio/čas, skrytí při multivýběru a mimo Frontu. API/audio/probe/thumbnail mockované. git diff --check prošel.
- Skutečný test: ve Frontě posunout další skladbu nahoru/dolů a ověřit nástupce. Zkusit duplicitní výskyt a aktuální skladbu během hraní/pauzy; audio nesmí přeskočit a cover vrátí původní kolekci. Uložený playlist zůstává stejný. Michal skutečně potvrdil funkčnost 2026-10-29. Implementace přesouvání již uložená v cb77085 (se stejným názvem jako předchozí commit 76444a3); tests/test_queue_move.py zůstal nesledovaný. Doplnit test a tento zápis přijetí samostatným commitem. Plán 2 uzavřený, potom plán 3 – Info/hodnocení jiné než aktuální skladby.


## 0.3.62-dev – spuštění playlistu otevře Frontu, Michalem přijato

- Michal přijal odebrání z Fronty 0.3.61-dev a výslovně požádal automaticky otevřít Frontu i po běžném spuštění skladby z playlistu. Další přesouvání není součástí této změny.
- QML onPlaybackSourceCaptured nejdřív zachytí původní kontext pro cover, potom při zdroji detail/kind playlist přepne currentPage na Frontu a odroluje na aktuální skladbu. Dvojklik i Enter sdílejí tutéž cestu; jiné zdroje a enqueue nepřepínají stránku. Přehrávací backend se v tomto doplňku nemění.
- Čtyři QML kontroly při 900×600 a 1280×800, dvojklik i skutečný Enter: spuštění třetího/duplicitního výskytu, Fronta, původní navigační kontext, cover zpět do playlistu na správný index bez restartu audia, enqueue bez přepnutí a regrese knihovní skladby. Bez QML varování; API/audio/thumbnail/probe mockované. git diff --check prošel. Předchozí backendové kontroly 0.3.61-dev: 504 offline testů.
- Skutečný test: spustit skladbu z playlistu dvojklikem nebo Enterem → Fronta; klik na cover → původní playlist a správný výskyt. Michal skutečným testem potvrdil funkčnost 2026-10-29; uloženo spolu s přijatým odebráním z Fronty jako 76444a3. Potom samostatně přesouvání výskytů přímo ve Frontě. Poslední commit 44833e6.


## 0.3.61-dev – odebrání konkrétního výskytu z Fronty, Michalem přijato

- Michal potvrdil commit 44833e6 a povolil další podkrok: pouze jednotlivé odebrání, přesouvání zvlášť. removeQueueItem cílí na přesný index skutečné fronty, kontroluje rozsah, closing a přechod přehrávání. Žádný API požadavek, změna zdrojového playlistu, snapshotu ani jeho pořadí.
- QML akce pouze ve Frontě a bez multivýběru. U hrající/pozastavené aktuální skladby text Odebrat z fronty po dohrání; po označení neaktivní Odebere se po dohrání. Používá existující _guiRemoveAfterPlayback a prune mechanismus. Ostatní výskyty ihned odstraněny, zachovaný aktuální objekt, audio/čas/pauza/Repeat/Mix, origin index a cover. Zastavená aktuální položka odstraněna ihned bez spuštění nástupce. Poslední odebraný výskyt může nechat prázdnou frontu, lze znovu vložit a spustit.
- Poslední označený výskyt načteného prefixu při EOS čeká na další blok; jeho první nová skladba se nepřeskočí. Stejná cesta uchovává čekání na radio refill. Stop ruší čekání a odstraní označený výskyt.
- **504 offline testů prošlo**, `git diff --check` bez chyb. Nové testy: duplicity/historie/nástupce, audio/čas a zdroj bez změn/API zápisu, deferred current a Repeat one, pauza/Stop, jiná odebraná položka během čekajícího odstranění aktuální, prázdná fronta a opětovné vložení, Next/Previous/Repeat all, ruční kopie/Mix, guardy. Dvě integrace playlistového pageru ověřují další bloky a EOS odstraněného posledního výskytu prefixu; radio integrace čekání na refill a spuštění jeho prvního nového výskytu.
- QML 900×600 a 1280×800: skutečné menu/aktivace odebrání jiné položky, označení aktuální/disabled text, skrytí v knihovně a Stop. Bez QML varování, API/audio/thumbnail/probe mockované.
- Skutečný test: ve Frontě přes ⋮ odebrat jeden duplicitní výskyt, ověřit pokračující audio a původní playlist přes cover. U aktuální skladby Odebrat z fronty po dohrání a ověřit Next/Stop, případně dohrání. Michal potvrdil funkčnost; navazující úprava 0.3.62-dev před společným commitem, přesouvání až následně. Zatím necommitováno.


## 0.3.60-dev – celý online playlist do fronty, Michalem přijato

- Michal potvrdil funkčnost alba 0.3.59-dev i navazujícího playlistu 0.3.60-dev (2026-10-29). Plán 1 je přijatý, oba podkroky uložené jako 44833e6.
- Menu ⋮ konečného online playlistu má Přehrát jako další / Přidat na konec fronty. Nový enqueuePlaylistCollection sdílí stávající _enqueue_items, validuje kind, úplnost, busy/closing a přechod přehrávání. Původní pořadí i duplicitní výskyty, žádné nové načítání nebo zápisy do YTM. Průběžný dynamicMix je výslovně vyloučený; jeho preview není celý playlist.
- Akce se zpřístupní až po dokončení všech bloků; při chybě načítání se neprovede vložení prefixu. Audio/pozice/pauza/Stop/Repeat/radio beze změny; prázdná fronta pouze připravena. Zdrojové snapshoty a indexy zachovají návrat coverem na konkrétní výskyt.
- **493 offline testů prošlo**, `git diff --check` bez chyb. Nové offline integrace pro next/append za nenulovou pozici, duplicity, návrat coverem bez reloadu, prázdnou frontu, pauzu/Stop, opakované vložení, guardy a skutečný dvoublokový mock pager. Dva QML scénáře 900×600/1280×800 ověřily skutečné nabídky/aktivaci obou akcí, pořadí fronty, nepřerušené audio, neúplný detail a skrytí u Mixu, bez QML varování. API/audio mockované.
- Skutečný test: rozehrát skladbu, otevřít jiný playlist, vložit jako další a ověřit souvislý blok ve Frontě; pak vložit na konec. Zkusit duplicity a cover z vložené skladby. U dlouhého playlistu akce počkají na dokončení načítání. Michal potvrdil funkčnost. Následuje společný commit alba a playlistu, potom plán 2 – úpravy přímo ve Frontě.


## 0.3.59-dev – celé online album do fronty, Michalem přijato

- Michal při zavřené aplikaci povolil plán 1, první podkrok 1a pouze online album. Menu ⋮ otevřeného alba obsahuje Přehrát jako další / Přidat na konec fronty. Nový slot enqueueAlbumCollection validuje typ a úplnost detailu, busy/closing a transport přes společný _enqueue_items. Žádné nové API volání, práce pouze s načtenými přehratelnými řádky, zachováno pořadí a duplicity.
- Použita již ověřená cesta pro vkládání: nezměněná aktuální skladba/pozice/audio, pauza/Stop, Repeat a radio_active; správné přesměrování prefetch při změně nástupce, původ jednotlivých výskytů a návrat coverem na album. Prázdná fronta pouze připravená bez přehrání. Akce nespouštějí album ihned a nemění jeho uložený obsah.
- **488 offline testů prošlo**, šest nových integrací: next/append za nenulovou aktuální pozici, duplicitní pořadí, audio/repeat/radio, odkazy a cover druhého shodného výskytu, prázdná fronta/pozdější Play, pauza/Stop, guardy neúplného/prázdného/jiného zdroje/busy/přechodu a nedostupné skladby. API/audio mockované.
- **Tři QML scénáře bez varování:** skutečné nabídky obou akcí při 900×600 a 1280×800, nepřístupnost neúplného alba a skrytí u playlistu; regrese existujících upload album akcí při 900×600. git diff --check prošel. Žádné zásahy do účtu.
- Skutečný test: rozehrát něco, otevřít jiné online album, přidat jako další a ověřit souvislý blok za současnou skladbou. Pak jiné album na konec, ověřit Frontu, nepřerušené audio a návrat coverem po spuštění vložené skladby. Případně prázdná/zastavená fronta: vložení samo nespouští audio.
- Po přijetí commit 1a; playlist 1b až jako další samostatný podkrok. Součástí pracovního stromu je i předchozí aktualizace plánu s prioritou Cast před MPRIS.


## Další práce – plán aktualizován 2026-10-28

- Michal potvrdil commit 443cfa1. Čtyři nadiktované poznámky uzavřené.
- Na jeho žádost nový srozumitelný plán s konkrétními přínosy a malými testovatelnými podkroky na začátku PLAN.md. Cast před MPRIS; MPRIS poslední nová funkce před kontrolou/vydáním.
- Nejbližší navržený podkrok: celé online album přes ⋮ jako další / na konec fronty, pak samostatně playlist. Programování zatím nezahájeno, aplikaci nebylo třeba zavírat.


## 0.3.58-dev – knihovní / všechny skladby interpreta, Michalem přijato

- Michal skutečně potvrdil body 3 i 4 jako funkční. Všechny čtyři nadiktované poznámky jsou tím hotové a přijaté. Body 1–2 uložené v c0c5ccf; body 3–4 uložené v 443cfa1.
- U skutečného knihovního ID MPLAUC oddělené songScopes: library z přesného browse endpointu, all z dosavadního katalogového get_artist + plného songs pointeru. Výchozí library; nic se neodvozuje podle názvu, Like nebo členství v playlistech. LibraryArtistSongPages používá instalovaný parser, respektuje přesná pokračování i prázdnou mezistránku, chrání opakovaný cursor a chybnou odpověď. Duplicity zachovány; pouze core.usable_tracks odfiltruje nepřehratelné pomocné řádky.
- QML místo tlačítka Skladby u knihovního interpreta ukazuje rozbalovací Skladby / Všechny skladby. Přepnutí vrátí i z Alb/Singlů na skladby, používá dosavadní řazení a nevyvolává síťový požadavek. Oba seznamy načtené při otevření detailu; nejde o novou trvalou cache ani nové progresivní načítání katalogu interpreta.
- Navigační a přehrávací snapshoty uchovají scope i oba seznamy. Řazení/přepnutí nemění audio/frontu. Dosavadní Náhodně stále používá celý katalog, i když je zobrazen knihovní výběr (pak nevydává katalogové indexy za knihovní); Mix zůstává serverový. Alba, Singly/EP a běžný katalogový interpret bez MPLAUC beze změny.
- **482 offline testů prošlo**, sedm nových: parser přesné ID/duplicitní výskyty/pokračování/prázdná mezistránka/opakovaný cursor/neplatné odpovědi; výchozí knihovní obsah/přepínání/řazení bez sítě; album→Zpět a audio; běžný katalog; chyba bez ztráty původního detailu; prázdná knihovna s funkčními původními akcemi interpreta.
- **Tři QML scénáře prošly bez varování:** knihovní scope a návrat z Alb při 900×600 a 1280×800, regrese online album karta→Zpět při 1280×800. Screenshot menšího okna vizuálně zkontrolován. API/audio mockované, žádné zápisy do účtu.
- Skutečný test přijat Michalem: Knihovna → Interpreti → Olympic (dříve karta 2 songs): výchozí Skladby mají odpovídající knihovní obsah; Všechny skladby celý katalog. Kontrolní rozsah: řazení, Alba/Singly→návrat přes nabídku Skladby, skladba→album→Zpět, běžící audio/fronta a cover.


Aktualizováno: 2026-10-29 (Europe/Prague).

## 0.3.57-dev – online skladba → album/interpret → zpět, Michalem přijato

- Michal uložil přijaté body 1–2 jako **c0c5ccf**, pracovní strom byl čistý. Po uzavření aplikace povolil bod 3. Bod 4 knihovní/všechny skladby interpreta zůstává mimo tento podkrok.
- `_track` uchovává katalogové artistLinks (UC/MPLAUC) a albumId (MPRE), zatímco upload normalizace zachová vlastní privátní ID odděleně. `_guiArtistLinks` je již přenáší do Fronty. Albumové řádky bez vlastního artist ID dostanou odkaz z dostupné hlavičky; přímé údaje skladby mají přednost. Songs pointer katalogového interpreta může doplnit jeho přesné známé ID a jméno z kontextu, pokud u řádků chybí. Žádné name search, domýšlení ID nebo přesměrování do Nahraných.
- Nový `openTrackTarget` sdílí s přijatým upload slotem validaci/historii při explicitním rozlišení druhu zdroje/ID/sekce. V seznamu online skladeb/playlistu/Frontě/hledání/Oblíbených/historii obě akce podle ID, v albu jen interpret, v interpretovi jen album. Více interpretů má výběr. Multivýběr tyto jednotlivé navigační akce nemá. Přechod vždy Knihovna → Alba/Interpreti; Zpět obnoví původní kontext včetně pořadí, přesných playlistových řádků a případného živého song loadu. Návrat do Oblíbených při stejné revizi zohlední jejich dokončené načítání a původní řazení. Fronta se při návratu nepřestavuje.
- Klik na kartu alba v diskografii interpreta nyní také předává navigační kontext, přepne horní menu na Alba a Zpět obnoví původní artist záložku. Ostatní katalogové sekce, Shuffle/Mix a načítání celého seznamu interpreta se nemění.
- **475 offline testů prošlo**, dvanáct nových: knihovna→album→interpret→zpět s audiem, artist řazení a návrat, vlastní playlist/duplicitní bindingy, queue a zachování ID, search/history, rostoucí Oblíbené, více interpretů a přesné ID bez search, album header a přednost řádku/queue, úplný artist songs pointer bez ID, guardy/chybějící ID/oddělení uploadů, endpoint error bez navigace a album karta→správná sekce→původní artist tab. API/audio mockované.
- Dvanáct online QML scénářů: šest vstupů (knihovní skladby/Fronta/hledání/Oblíbené/více interpretů/karta alba) × 900×600 a 1280×800. Skutečné nabídky, dostupnost jen příslušných akcí, výběr druhého interpreta, sekce Alba/Interpreti, Back řetězec včetně původní diskografické záložky a nezměněná fronta/audio. Navíc dvě QML regrese Nahraných (900×600 běžná navigace, 1280×800 výběr více interpretů). Bez QML varování, API/audio/obrázky/library probe mockované. `git diff --check` prošel.
- Omezená read-only kontrola skutečné online skladby a jejího alba: skladba má 1 katalogový artist link, hlavička alba také 1; album vrací 12 skladeb. Pouze první knihovní blok a jedno album, bez přehrávání/zápisů/dumpování odpovědí či auth.
- Reálný test: online skladba → ⋮ → album/interpret, ověřit horní menu a Zpět; v albu jen interpret a u interpreta jen album. Vyzkoušet z playlistu a Fronty během hraní, případně hledání/Oblíbených a albumovou kartu v diskografii. Po přijetí commit, potom bod 4. Zatím necommitováno.

## 0.3.56-dev – online knihovní Skladby po blocích a Shuffle, přijato

- Michal skutečným testem potvrdil funkčnost bodu 2. Body 1 a 2 (hromadné odebrání z playlistu + online Skladby po blocích/Shuffle, 0.3.55–0.3.56) přijaty a připraveny ke společnému commitu.

- Michal skutečně přijal bod 1 (hromadné odebrání) a povolil bod 2. Bod 1 dosud není commitovaný; oba podkroky navazují na 134f3b7. Předešlé read-only ověření bodu 4 je jen v dokumentaci. Rozsah tohoto kroku pouze Knihovna → Skladby, nikoli artist dropdown nebo online navigace.
- `LibrarySongPages` sdílí logiku shelf/kurzoru s UploadSongPages, ale používá public `get_library_songs(limit=0, order=...)` a parse_playlist_items; endpoint FEmusic_liked_videos je přesně ten, který používal původní get_library_songs. Nezaměňuje se za LM/main Oblíbené ani nahrané skladby. Tělo s řazením a další parametry se přenášejí do každého pokračování; všechny přehratelné výskyty zůstávají. Žádný limit počtu ani deduplikace podle videoId.
- Již ověřené řízení bloků knihovních skladeb nyní rozlišuje section songs/upload_songs, jejich parser, metadata a titulek. API uvolní globální busy po první stránce, další běží na pozadí s lokálním bannerem. Načtenou skladbu lze vybrat a přehrát dvojklikem/Enter; úplné/hromadné akce počkají. Spuštěná fronta se rozšiřuje ve stejném pořadí, zachová audio/čas/pauzu/Repeat/manuální položky; dočasný konec čeká a Stop ruší automatické pokračování. Změna řazení stejného zdroje zneplatní starý prefix. Prohlížení druhého typu skladeb (online/Nahrané) nerozbije právě přehrávané načítání prvního typu.
- Online hlavička má ⋮ pouze s Přehrát náhodně, až po úplném načtení a nad všemi načtenými výskyty lokálně. Nový Shuffle resetuje Repeat, ukáže Frontu, cover obnoví zdrojové řazení a marker konkrétního výskytu. Nepřidává se Mix/enqueue/save celého online seznamu; jednotlivé a vybrané skladby své dosavadní akce zachovávají. Nahrané mají nadále vlastní domluvené kolekční akce.
- Úplné aktivní song load snapshoty se aktualizují i při běžném přidání/odebrání skladby z online knihovny, aby je nová hydratace coveru nevracela zpět. Jde o konzistenci stávajících aktivních snapshotů, nikoli novou persistentní cache seznamů.
- **463 offline testů prošlo**. Deset nových online integrací: použitelný prefix a čekající whole-list akce, katalogová metadata/duplicity, úplný lokální Shuffle a přesné indexy/cover bez reloadu, Repeat a konec, EOS/Stop, nezávislé prohlížení upload skladeb při hraní online zdroje, nové řazení/starý prefix, chyby prefixu, pozdní/selhaný Shuffle, členství v knihovně vs cover a prázdný/nesprávný zdroj. Tři parser testy skutečného instalovaného get_library_songs ověřují oddělený endpoint, řazení/tělo, duplicity/kurzor a prázdné/opakované/vadné pokračování. Všechny upload/batch odebrání regrese prošly. Účet/audio mockované.
- Čtyři QML scénáře 900×600/1280×800: skutečný dvojklik v prefixu, Stop nebo odchod do Alb během doplňování, růst Fronty, cover do kompletního seznamu, jediná kolekční akce Shuffle s čekáním na úplnost, její aktivace a návrat coverem. Navíc dvě QML regrese Nahraných ve stejných rozměrech. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Omezené skutečné read-only ověření LibrarySongPages s order=a_to_z: první blok **23/23 přehratelných**, druhý **42/42**, oba s pokračováním. Sdílená API metoda nezměněna, pouze dva bloky, bez přehrávání/zápisů nebo dumpování odpovědí/auth. Velikost bloků ani počty nevynucujeme.
- Reálný test: Online Knihovna → Skladby, přehrát první dostupnou skladbu během doplňování a ověřit Frontu/Stop/cover. Po dokončení ⋮ → Přehrát náhodně, celá fronta a návrat do původního pořadí. Menu celku bez dalších akcí. Po přijetí commit bodů 1–2, teprve pak bod 3. Zatím necommitováno.

## 0.3.55-dev – hromadné odebrání z vlastního playlistu, přijato

- Michal uložil přijaté Nahrané jako **134f3b7**. Požádal realizovat své poznámky v pořadí 1 multivýběr/odebrání, 2 online Skladby/paging/Shuffle, 3 online navigace, 4 knihovní/všechny skladby interpreta. Aplikace zavřená, bod 1 povolen. V pracovním stromu před úpravou jen PLAN.md a STATUS.md z čtecího ověření bodu 4; ty zůstávají součástí předání.
- Pro více vybraných řádků v úplném vlastním playlistu nová volba Odebrat z playlistu v Akce ⋮ i v řádkovém menu označené skladby. Nezobrazuje se pro jednotlivý výběr, jiné zdroje/album/cizí či neúplný playlist ani pro řádky bez přesných videoId/setVideoId. Původní jednotlivé odebrání zůstává přímou akcí.
- Hromadná volba otevře potvrzení s počtem a názvem playlistu. Captured items/playlist/revize výběru se zachovají; zrušení nepíše a nechává výběr. Změna výběru nebo playlistu před potvrzením akci zneplatní. Po potvrzení se znovu čte celý playlist, ověří owned a jedinečnost/shoda každého vybraného setVideoId ještě před jediným remove_playlist_items batch zápisem. Již chybějící položky se nepokouší odstranit podle videoId; ostatní přítomné vybrané výskyty lze odebrat. Jakákoli nejednoznačná/chybná identita brání celému zápisu.
- Sdílená cesta jednotlivého i hromadného odebrání zachovává pending moves a tombstones proti opožděným serverovým datům. Úspěch aktualizuje detail/karty/cover snapshoty a synchronizuje navázané frontové výskyty jedním průchodem. Nezasahuje jiné ruční kopie stejné skladby. Aktuální hrající/pozastavený výskyt může dohrát jednou (i při Repeat One), ostatní odebrané řádky se z fronty odeberou okamžitě; dosavadní chování jednotlivého odebrání zachováno. Výběr se zruší až při úspěchu. Chyba čtení/zápisu/nejisté potvrzení nevyvolá automatické opakování; zobrazí bezpečnou zprávu bez odpovědi serveru.
- **450 offline testů prošlo** (včetně všech 21 regresí jednotlivého odebrání). Jedenáct nových testů: přesné duplikáty/jeden batch/odznačení, zrušení a stale výběr/playlist, vlastnictví a mismatch kteréhokoliv výskytu, již chybějící položky, nejistý zápis bez retry, synchronizace audia/času/indexů/manual kopií/cover, aktuální + Repeat One, Ctrl+A do prázdného playlistu s dohráním current, serverově opožděné řádky, pozdní výsledek bez přesměrování nebo odznačení jiného detailu, eligibility guardy. API/audio mockované, žádné skutečné mazání uživatelských dat.
- Čtyři QML scénáře (řádkové menu/hromadné Akce × 900×600 a 1280×800): skutečný Ctrl multivýběr dvou výskytů stejného videoId, otevření potvrzení, zrušení bez zápisu a s výběrem, následné potvrzení, jeden mock batch write, zachování jiného přehrávaného výskytu a zmizení výběru/lišt po úspěchu. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: vlastní playlist → označit více řádků Ctrl/Shift nebo Ctrl+A → Akce ⋮ → Odebrat z playlistu → potvrdit. Ověřit také zrušení, přesné duplicity a frontu během přehrávání (včetně odebrání aktuální skladby). Po přijetí commit, potom teprve bod 2. Zatím necommitováno.

## Ověření bodu 4 – knihovní vs všechny skladby interpreta (2026-10-28)

- Michal upřesnil původní poznámku a požádal pouze ověřit proveditelnost. Požaduje rozbalovací Skladby / Všechny skladby, změna jen této sekce; Alba/Singly/EP a další funkce zůstávají. Předchozí Nahrané uložené jako **134f3b7**, pracovní strom před ověřením čistý.
- Kontrola instalovaného kódu: get_library_artists čte FEmusic_library_corpus_track_artists a vrací skutečná knihovní ID; get_artist bezpodmínečně `removeprefix("MPLA")`, takže ze vstupu z knihovny vznikne obecný katalogový detail. To vysvětluje současný nesoulad čísla na kartě s celým katalogem.
- Omezený read-only průchod knihovních interpretů s ukončením při nalezení Olympicu, bez vypisování ostatních jmen/dat či request bodies. Olympic karta: 2 songs, přesné browseId s MPLA, bez params. Přímý browse vrací 2 přehratelné skladby (parse_playlist_items vrátí navíc 1 nepřehratelný pomocný řádek), bez pokračování. Samostatný katalogový get_artist má 5 úvodních skladeb a pointer k celému seznamu. Proveditelnost oddělených zdrojů potvrzena; nejde o domnělé lokální filtrování knihovny.
- Žádné přehrávání ani změny účtu/knihovny; omezený počet požadavků a 15s timeout. Dokumentace a instalovaný zdroj ověřeny, aplikační kód a verze se nemění. Případná pokračování jiných knihovních interpretů musí budoucí implementace respektovat. Detailní plán doplněn v PLAN.md.

## 0.3.54-dev – nahrané skladby po blocích, přijato

- Michal potvrdil funkčnost načítání po blocích a uzavřel domluvený rozsah Nahraných jako hotový. 0.3.53–0.3.54 přijaty a připraveny ke společnému commitu. Dodatečnou cache seznamů nyní výslovně nechce řešit. Otevřené poznámky z testování: multivýběr → odebrat z playlistu; online Knihovna → Skladby po blocích a Shuffle; online navigace album/interpret; „moje“ vs všechny skladby interpreta (Michal upřesní).

- Michal potvrdil pořadí/výchozí sekci 0.3.53 a povolil navazující stránkování nahraných skladeb. Oba podkroky zatím necommitované; poslední commit 188bba8.
- `UploadSongPages` používá instalovaný public parser `get_library_upload_songs(limit=0, order=...)` na mělké kopii API, pozoruje jediný první browse požadavek a zachová tělo/požadované řazení. Každé další pokračování použije přesný serverový additionalParams kurzor a musicShelfContinuation parser. Bez pevného cílového počtu, bez deduplikace skladeb; opakovaný kurzor je chyba před přijetím opakované stránky. Prázdný blok s novým pokračováním se nezamění za konec.
- Backend uvolní globální busy po první stránce. Další stránky jsou samostatné background úlohy s lokálním stavem načítání; mezi stránkami lze zadat další práci. Nahrané skladby mají vlastní loading/complete stav a revizi. Změna sekce/řazení a pozdní výsledky se rozlišují; opuštěný náhled bez přehrávané fronty nepokračuje v dalších dotazech, navázaný playlist pokračuje i během prohlížení jiné kolekce.
- Dvojklik/Enter na načtené skladbě vytvoří prefix fronty, která se dále doplňuje o všechny přehratelné výskyty v serverovém pořadí. Zachová metadata uploadů, přesné zdrojové indexy a duplicity, audio/čas/pauzu/Repeat i ruční vložení. Na dočasném konci EOS čeká; Stop zruší automatické navázání, Repeat All neobalí neúplný prefix a Repeat One opakuje aktuální. Nová fronta pozdní stránku nepřevezme; refresh upload seznamu označí starou nedoplněnou frontu neúplnou.
- Cover snapshot roste s frontou. Návrat obnoví úplný/pokračující seznam podle stejné revize bez přepisování jiné knihovní sekce. Navigační Zpět z alba/interpreta umí obnovit a znovu naplánovat opuštěný stejný upload load; nedostupná stará revize prefixu se neprohlásí za úplný seznam. Snapshot již úplného Shuffle zůstává úplný i po pozdějším refreshi prohlížení.
- QML lokální panel vysvětluje přehrávání během načítání, ukazuje počet a krátké dokončení, při chybě neúplnost. Navigace/přehrávání zůstávají dostupné. Během prefixu se nepovolují Shuffle, save/enqueue celku, kontextové a hromadné akce jako by šlo o úplný seznam; po dokončení se zpřístupní. Chyba další stránky ponechá prefix, nevyvolá modalní dialog a neblokuje aplikaci.
- **439 offline testů prošlo**: 14 nových integrací (první blok/akce/přehrávání, duplicity/audio/prefetch/ruční vložení/cover, EOS/Repeat All/One/Stop/pauza, navigace s/bez hraní, refresh/řazení/staré odpovědi, chyby první/další stránky, 2502 výskytů a prázdná mezistránka, prázdná knihovna, návrat z navigace, nová fronta, úplný Shuffle cover po refreshi). Čtyři nové parser testy používají skutečný instalovaný public parser nad syntetickými odpověďmi a ověřují tělo/řazení/kurzory/privátní ID/duplicity/žádné změny sdílené API metody/prázdné a vadné odpovědi. Společný audio test stub přidává jednorázové UploadSongPages. API/audio mockované.
- Čtyři QML scénáře (Stop a odchod na Alba při hraní × 900×600/1280×800): skutečný dvojklik na viditelný řádek ještě během blokované druhé stránky, použitelný prefix, lokální spinner, neaktivní whole-list Shuffle, dostupný Stop/navigace, růst queue bez změny audia, cover do dokončeného seznamu a aktivní Shuffle po dokončení. V malém okně je druhý řádek pod ořezem ListView, proto se kliká na první skutečně viditelný; vizuálně ověřen náhled. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Navíc omezené read-only ověření skutečného UploadSongPages s order=a_to_z: první blok **25/25 přehratelných**, druhý **50/50**, oba s pokračováním; sdílená API metoda nezměněna. Jen dva bloky, bez přehrávání/zápisů či dumpování auth/odpovědí. Velikost bloku se nevynucuje.
- Skutečný test: Nahrané → Skladby, dvojklik na dostupnou skladbu během lokálního načítání, ověřit růst Fronty, pokračování audia, Stop a cover. Zkusit odchod na Alba/Interprety při hraní, návrat a dokončení. Online Knihovna → Skladby v tomto podkroku nemění načítání; její stránkování a Shuffle jsou stále samostatný zapsaný požadavek.

## 0.3.53-dev – výchozí Alba a pořadí Nahraných, přijato

- Michal uložil přijatý Mix jako **188bba8**; pracovní strom čistý. Schválil pořadí Nahraných Alba → Interpreti → Skladby, výchozí Alba, pamatování poslední sekce a potom samostatně stránkování skladeb. Tato verze řeší pouze první malý QML podkrok.
- Hlavní tlačítko Nahrané volá `openUploads`, které poprvé zvolí upload_albums. `lastUploadSection` v kořenovém QML sleduje návštěvy tří upload sekcí; při odchodu do online knihovny se nepřepíše. Paměť zahrnuje také změny sekce přes navigaci do detailu a obnovu kontextu coverem/Zpět. Při dalším návratu zvolí naposledy navštívenou sekci. Platí během běhu aplikace; po restartu znovu Alba, bez zavádění perzistentních nastavení.
- Tlačítka podsekcí v pořadí Alba, Interpreti, Skladby. Žádné nové duplicitní Playlisty v Nahraných. Backend a způsob načítání/přehrávání beze změn; Skladby zatím stále načítají celý seznam, což řeší následující podkrok.
- QML 900×600 a 1280×800: skutečné Main.qml s mock API/audio/obrázky; první klik na Nahrané otevře Alba a nevolá upload songs/artists, ověřené vizuální pořadí tlačítek, přepnutí všech tří sekcí a opakované odchody do Playlistů/návraty i zapamatování sekce obnovené kontextem. Bez QML varování. Pro čistou QML navigační změnu plná offline sada neopakována (předchozí backend měl 421 testů); `git diff --check` prošel.
- Reálný test: po spuštění kliknout na Nahrané (Alba); ověřit pořadí podsekcí, přejít na Interprety nebo Skladby, odejít do běžné knihovny a vrátit se do Nahraných. Po přijetí teprve stránkování Skladeb. Zatím necommitováno.

## 0.3.52-dev – Mix nahraného interpreta, přijato

- Michal skutečně ověřil funkčnost a stejné chování jako webové YTM; funkci ponechává a uzavírá jako hotovou. Jeho poznámka do Gitu: **„mix na píču“** — používá jen vlastní nahrávky daného interpreta, takže při jediném nahraném albu míchá jen toto album. Není to doporučovací mix další hudby; omezená užitečnost je vlastnost této akce YTM, nikoli chyba aplikace. Připraveno ke commitu.

- Předchozí přijatá navigace Nahraných 3b uložená Michalem jako **170ac2f**. V pracovním stromu zůstala jen nová poznámka v PLAN.md o navigaci online sekce. Michal povolil implementaci Mixu nahraného interpreta; ostatní upload typy Mix nedostávají.
- `_artist_item` zachovává radioId pro upload_artist. Při načtení upload karet se mapování browseId→radioId ukládá do cache; detail jej převezme také z dostupné knihovní/hledané karty. Při přímé navigaci na dosud neznámého privátního interpreta se v témže background kroku načte seznam upload interpretů (`get_library_upload_artists(limit=None)`) a hledá přesné browseId, nikoli jméno. Výsledky se cachují pro další otevření. Selhání tohoto doplňkového lookupu ponechá běžné skladby a lokální Shuffle funkční, Mix bez ID není aktivní. První přímý vstup tedy může potřebovat tento dodatečný seznam; z karty se znovu nenačítá.
- Nový `startUploadArtistMix` používá vrácené ID přes WatchPages(shuffle=False, limit=None), bez konstrukce RD… nebo náhrady katalogovým interpretem. První použitelný blok hledá nejvýše třemi stránkami. Zachová serverové pořadí, všechny přehratelné výskyty včetně duplicit, upload druh a odkazy. Při úspěchu nová fronta resetuje Repeat a přepne na Frontu; cover obnoví snapshot nahraného interpreta s řazením a navigační historií.
- Fronta nemá CLI radio_active. Nenásleduje reseed katalogového rádia; bez pokračování normálně skončí. Pokud watch odpověď pokračování má, načtou se další stránky téhož kurzoru existující background cestou se zachováním upload metadat, přesných dostupných zdrojových výskytů, ručních vložení a přednačítání. Dočasný konec čeká; Repeat All se neobaluje přes neúplný seznam, Stop brání automatickému rozjezdu. Chyba pokračování ponechá prefix a označí neúplnost. Změna fronty/Stop/navigace/řazení zneplatní pozdní první výsledek, změna fronty také pozdní stránky.
- Menu nahraného interpreta: nejprve lokální „Přehrát náhodně“, poté „Spustit mix“. Mix je dostupný jen s radioId, připojením a editovatelným přehrávačem. Katalogový Mix/refill, upload album/skladba a samotné načítání upload seznamů se tímto krokem nemění.
- **421 offline testů prošlo**. Devět nových testů: serverové radioId/cache/pořadí/duplicity/metadata/cover/Repeat/konec; přímá navigace a přesný lookup; pokračování s ručně přidanými řádky a pauzou; EOS→čekání→Stop; zneplatnění po Stop/navigaci/novém přehrávání; chyba/prázdný mix/chyba pokračování; selhání lookupu neblokuje interpreta; EOS naváže na stejný kurzor; pozdní stránka nezasáhne novou frontu. API/audio mockované.
- Šest QML scénářů: vstup z karet/přímá navigace/pokračování × 900×600 a 1280×800. Ověřená dostupnost a pořadí menu Shuffle→Mix, Fronta, cover do původního upload interpreta, přirozený konec bez CLI refillu a Stop během dalšího bloku bez obnovení audia. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: Nahrané → Interpreti → interpret → ⋮ → Spustit mix, Fronta a návrat coverem, Next/Previous/Repeat/Stop a dohrání konce. Zkusit také interpreta otevřeného přes nahranou skladbu či album. Ověření samotného upload radioId endpointu proběhlo již v předchozí read-only fázi (20 a 39 vlastních nahrávek); nyní čekáme na skutečný test zapojeného GUI. Zatím necommitováno.

## 0.3.51-dev – odkazy interpreta z nahraného alba, přijato

- Michal skutečným testem potvrdil funkčnost. Navigace 3b včetně oprav nabídek, sekcí menu a albumových odkazů (0.3.49–0.3.51) přijata; připraveno ke společnému commitu.

- Michal potvrdil, že stejná skladba má odkaz na interpreta v hlavním seznamu, ale v albu nikoli, a povolil opravu při zavřené aplikaci. První hypotéza o potřebném fallbacku na hlavičku nebyla úplná: skutečný čtecí test vzorku alba dal 10 tracks, všech 10 artists=None, hlavička bez artists; ani karta alba neměla artist metadata. Proto pouhé doplnění hlavičky nestačilo.
- Omezená kontrola surového browse nalezla 10 privátních artist browseId v menuNavigationItemRenderer každého musicResponsiveListItemRenderer. ytmusicapi get_library_upload_album tyto menu odkazy nepřenáší, ačkoli hlavní seznam je u skladeb vrací. Nový `uploads.load_upload_album` na mělké kopii API klienta pozoruje tutéž odpověď public parseru a zachová vazbu videoId→privátní artist ID. Sdílenou metodu klienta nemění, nepřidává druhý dotaz na album a neodvozuje ID podle názvu.
- Přímé platné údaje skladby mají přednost; hlavičkové artist ID jsou další fallback, jsou-li skutečně dostupné. Odkazy z raw menu bez jména používají dočasný text Interpret; po otevření se název doplní z upload artist skladeb podle shodného ID. Zachován návrat do alba, výběr dalších známých interpretů a odkazy v přehrávací frontě. Při úplné absenci privátního ID se odkaz nevymýšlí.
- **412 offline testů prošlo**. Nově hlavička při artists=None/přednost konkrétního track interpreta/Fronta, více hlavičkových ID a chybějící/katalogové ID, skutečný název po otevření menu odkazu. Samostatné testy adaptéru ověřují vazbu na videoId, deduplikaci, více ID, neodpovídající řádky, jediný požadavek a nezměněnou sdílenou metodu i po chybě.
- Šest QML scénářů 900×600/1280×800 (hlavní seznam/Fronta/více interpretů), včetně album řádků artists=None a prázdné hlavičky se skutečnou cestou raw-menu adaptér → album → interpret → zpět. Nabídky/sekce dle 0.3.50, bez QML varování a bez nového audio startu. API/audio/obrázky mockované. `git diff --check` prošel.
- Navíc omezený skutečný read-only test adaptéru pro tentýž vzorek: 10 skladeb, **10 odkazů na privátní interprety**. Bez přehrávání, změn knihovny a dumpování odpovědí/auth. Nejde o univerzální garanci všech upload metadat. Reálný test: znovu otevřít problematické nahrané album → menu skladby → Otevřít nahraného interpreta → Zpět. 0.3.49–0.3.51 stále společně necommitované; poslední commit c5bc90c.

## 0.3.50-dev – nabídky a sekce navigace Nahraných, čeká na skutečný test

- Michal v reálném testu 0.3.49 upřesnil pravidlo: v detailu nahraného interpreta jen Otevřít album, v detailu nahraného alba jen Otevřít interpreta, v seznamu skladeb obojí. Nejde pouze o skrytí odkazu na stejné ID; omezuje se celý typ přechodu podle prohlíženého detailu. Ve Frontě a hledání obě akce podle dostupných ID. Po zavření aplikace povolil opravu.
- Pravidlo je v QML viditelnosti a také v backend validaci. Úspěšná navigace z libovolného místa přepne na stránku Knihovna a odpovídající upload_albums/upload_artists, včetně titulku. Backend sekce se aktualizuje také. Zpět obnoví původní sekci a řazení ještě před obnovou modelů, aby se správně invalidoval marker; QML vrací kontext i při návratu do Fronty/hledání. Při chybě se sekce nemění.
- **405 offline testů prošlo**; dvě nové regrese kontrolují omezení akcí v detailech, cílové sekce i návrat obou úrovní a přechod z hledání do správné knihovní sekce a zpět. Šest QML scénářů (hlavní seznam/Fronta/více interpretů × 900×600/1280×800) ověřilo viditelnost obou/jedné akce, přepnutí menu a obnovu sekcí při návratu, nezměněné audio/frontu. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: Nahrané skladby → album (menu Alba) → interpret (menu Interpreti) → Zpět (Alba) → Zpět (Skladby). U interpreta pouze přechod na album, v albu pouze na interpreta. Zopakovat z Fronty. 0.3.49 a oprava dosud necommitované; poslední commit c5bc90c.

## 0.3.49-dev – navigace nahraná skladba → album/interpret → zpět, čeká na skutečný test

- Michal uložil přijaté řazení/marker jako **c5bc90c**; pracovní strom čistý. Povolil podkrok 3b, aplikace zavřená. Rozsah pouze navigace Nahraných, nikoli Mix nebo stránkování.
- `_track` uchovává privátní artistLinks (ID a jméno); DictListModel je zpřístupňuje spolu s albumId. `_playback_track` přenáší odkazy do `_guiArtistLinks`, aby se neztratily při převodu fronty zpět na GUI model. Upload album může doplnit své skutečné browseId, chybí-li u řádku album ID; upload interpret může doplnit vlastní známé ID jako kontext, chybí-li artist link u jeho řádku. ID se neodvozují z názvů a katalogové UC/MPRE cíle se nepoužívají jako upload.
- Menu jedné nahrané skladby má „Otevřít nahrané album“ a „Otevřít nahraného interpreta“ podle dostupných soukromých ID. U více dostupných interpretů se otevře jejich výběr. Hromadný výběr tyto jednotlivé navigační akce nenabízí. Backend validuje typ řádku, index, cíl, konkrétní artist ID, busy/closing/připojené API.
- Před otevřením se uloží původní detail/history, případně hlavní seznam knihovny/hledání a navigační kontext. Úspěch přejde na detail; z Fronty do knihovního zobrazení. Zpět obnoví přesný předchozí detail/řazení nebo seznam/hledání/Frontu bez dalšího síťového dotazu. Navigace nemění audio, frontu ani čas. Při chybě endpointu zůstává předchozí detail a pending parent se zahodí; nevznikne nefunkční krok historie.
- **403 offline testů prošlo**, osm nových: skladba→album→interpret→dvakrát zpět při hraní, interpret→album→zpět s řazením/duplicitami, Fronta a zachování ID, hledání, více interpretů a konkrétní ID bez name search, fallback známých upload ID, chybějící ID/katalogové řádky/busy/nesprávné cíle a chyba endpointu bez změny historie. Účet/audio mockované.
- Šest QML scénářů (hlavní seznam/Fronta/více interpretů × 900×600/1280×800): skutečné řádkové menu, aktivace přechodu do alba/interpreta, výběr druhého interpreta, skutečné tlačítko Zpět a zachování audia/fronty. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: Nahrané skladby → ⋮ → album/interpret → Zpět; také z nahraného interpreta do alba a zpět s řazením. Zopakovat z Fronty při hraní. Akce se nabízejí jen tam, kde zdroj vrací potřebné ID. Po přijetí samostatný commit.

## Čtecí ověření Mixu Nahraných pro další plán (2026-10-28)

- Michal ve webu našel Mix u nahraného interpreta a požádal ověřit API, nikoli implementovat funkci. Dokumentace odděluje seznam upload interpretů a detail jeho skladeb; kontrola instalovaného parseru ukázala, že seznam zachovává menu radioId/shuffleId. GUI normalizace `_artist_item` tyto údaje aktuálně nepřenáší.
- Skutečný první blok seznamu: 25 interpretů, radioId i shuffleId 25/25. Přímé watch čtení pro dva vrácené radioId (prefix MLPAa_po) dalo 20 a 39 přehratelných skladeb; všechny řádky měly MUSIC_VIDEO_TYPE_PRIVATELY_OWNED_TRACK. WatchPages u obou bez pokračování. Srovnání s úplným upload detailem týchž interpretů: shodné množiny videoId a počty 20/20 a 39/39. Nezobecňovat absenci pokračování na všechny účty/interpretace bez odpovědi serveru.
- Pro plán: Mix lze nabídnout přes skutečné radioId z upload karty, zachovat původní detail a cover. Jde v ověřených případech o konečný upload seznam; nevynucovat nekonečné katalogové doplňování přes existující CLI rádio z poslední skladby. Respektovat vrácený konec/pokračování. Mix upload alba/skladby se nepřidává, playlisty jsou společné.
- Pouze omezené čtecí dotazy s 15s request timeoutem, bez přehrávání, zápisů do knihovny nebo dumpování cookies/tokenů/odpovědí. Žádná změna aplikačního kódu či verze v tomto ověřování.

## 0.3.48-dev – zvýraznění přehrávaného výskytu po řazení, přijato

- Michal potvrdil opravu jako funkční. Poznámka k zobrazení „moje“/všech skladeb v Knihovna → Interpreti → interpret uložená do PLAN.md; podrobnosti dodá později, nyní bez implementace.

- Michal ověřil řazení 0.3.47, ale našel ztrátu zvýraznění při přerovnání. Schválil opravu pouze ve čtyřech místech: Knihovna → Skladby, Nahrané → Skladby a detail katalogového/nahraného interpreta. Aplikace zavřená, úprava povolená. Předchozí commit e0b75ba; řazení 0.3.47 ještě necommitované.
- `_guiOrigin.index` a `playerSourceIndex` zůstávají původními přesnými zdrojovými indexy. Nový `playerVisibleSourceIndex` vyhledá výskyt v aktuálně zobrazeném seznamu, pokud jde o stejný zdroj. U interpreta hlídá kind/browseId/sekci, u hlavních seznamů songs/upload_songs příslušnou sekci; původ knihovny se zachytí při vytvoření fronty i ručním vložení. Náhled jiného interpreta či jiné sekce se shodným videoId nemá marker.
- Identita výskytu používá setVideoId, je-li dostupné, jinak kombinaci normalizovaných údajů a pořadí mezi identickými duplicitami. To respektuje stabilní řazení a neoznačí všechny výskyty videoId. Chybějící příslušný výskyt nemá marker. Výpočet se sdílí mezi delegáty cache a zneplatní po změně modelu, detailu nebo stavu přehrávače.
- QML používá viditelný index pro zvýraznění, dosavadní sledování při změně skladby a explicitní návrat coverem. Změna řazení nevysílá playerTrackChanged ani nepřestavuje frontu, nezahajuje audio a nespouští automatické sledování řádku. Cover zachovává dosavadní obnovu snapshotu s původním řazením. Ostatní typy zdrojů mají dosavadní index.
- **395 offline testů prošlo**. Šest nových testů: všechna čtyři místa s druhým identickým výskytem při A–Z/Z–A/původním pořadí, shodné video v jiném zdroji, chybějící výskyt, pause/Stop/Next/cover, ruční enqueue/Shuffle a cache pro více delegátů. Přitom kontrola nezměněné fronty/originů/audia/času a počtu track-change signálů. Účet/audio mockované.
- Osm QML scénářů (čtyři místa × 900×600/1280×800) ověřilo skutečný `TrackDelegate.currentTrack`: právě jeden správný řádek před i po řazení, žádný marker v jiné kolekci a správný návrat coverem. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Skutečný test: spustit skladbu v každém ze čtyř zdrojů, přepnout řazení a ověřit zvýraznění na nové pozici, pokračující audio a neměnnou Frontu. Ověřit i duplicitní výskyt, pokud je k dispozici. Načítání po blocích a Shuffle hlavního Knihovna → Skladby nejsou součástí této opravy.

## 0.3.47-dev – řazení skladeb nahraného interpreta, čeká na skutečný test

- Předchozí přijaté body 1–2 Nahraných uložené jako **e0b75ba**, pracovní strom byl čistý. Michal povolil první podkrok bodu 3: pouze lokální řazení nahraného interpreta.
- Upload interpret nyní ukládá původní normalizované skladby do metadat sekce songs a využívá existující `_artist_sorted_items`/`setArtistOrder`. Výchozí A–Z, dále Z–A a Původní pořadí; žádný nový API dotaz při změně. Zachované duplicity, upload druh i metadata. Albumové pořadí se nemění.
- Společný QML ArtistNavigation nabízí řazení také pro upload_artist, ale katalogové přepínače Skladby/Alba/Singly jsou pro něj skryté. Nenabízí nejnovější/nejstarší bez dostupných dat. Mix ani katalogové sekce upload interpretovi nepřibývají.
- Změna prohlíženého řazení nezasahuje do již sestavené fronty, audia/času/Repeat. Cover obnoví přesný snapshot včetně řazení a indexu zachyceného při spuštění, shodně s katalogovým interpretem. Nový Shuffle vychází z aktuálního viditelného řazení a zachová přesné výskyty.
- **389 offline testů prošlo**, včetně pěti nových pro výchozí/obrácené/původní pořadí a metadata/duplicity, změnu za hraní/cover bez restartu, Shuffle a přesné indexy, albumové pořadí a validaci voleb/busy, opožděný Shuffle a prázdného interpreta. Starší test metadat upraven na sekci songs. API/audio mockované.
- QML 900×600 a 1280×800: skutečný přepínač se třemi volbami, aktivace Z–A/původního/A–Z, skryté katalogové záložky, zachování audia/fronty, návrat coverem se správně obnovenou volbou a nepřítomnost řazení v albu. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: Nahrané → Interpreti → interpret, přepínat řazení; pak spustit skladbu nebo Shuffle a ověřit pokračování audia a cover. Po přijetí samostatný commit. Navigace skladba → nahrané album/interpret, rychlé otevření Nahraných a hromadné odebrání z playlistu zůstávají další samostatné kroky.

## 0.3.46-dev – akce Nahraných pro frontu a playlisty, přijato

- Michal potvrdil práci Nahraných s frontou a playlisty jako funkční. Body 1 a 2 (0.3.45–0.3.46) skutečně otestované a přijaté; připraveno ke společnému commitu. Další požadavky (multivýběr → odebrat z playlistu a rychlé otevření Nahraných) zapsané v PLAN.md, zatím neimplementované.

- Michal skutečně přijal bod 1 (0.3.45) a při zavřené aplikaci povolil bod 2. Předchozí podkrok dosud není commitovaný; oba navazují na 3689b13.
- Audit: jednotlivé upload skladby mají Next/Append/Playlist save; multivýběr používá stejné funkce a podporuje upload_song. Celá upload alba a interpreti už mají uložení do playlistu. Tyto funkce nebyly implementovány znovu. Nově jsou v ⋮ nahraného alba/interpreta „Přehrát jako další“ a „Přidat na konec fronty“ a stejné dvě akce plus „Přidat seznam do playlistu…“ v hlavním seznamu Nahrané skladby.
- Nový `enqueueUploadCollection` validuje podporovaný úplný upload zdroj a předá všechny přehratelné indexy existující `_enqueue_items`. Zachovává pořadí a duplicitní výskyty, upload metadata, přesné indexy/cover a běžící audio/čas/Repeat. Prázdná fronta se vytvoří zastavená (u hlavního seznamu název Nahrané skladby); pauza/Stop se nezruší. `openUploadSongsPlaylistSave` používá stávající ověřovaný save/create dialog včetně duplicit a soukromí.
- `_enqueue_items` nyní připraví jeden původ/snapshot pro celý batch místo kopírování detailového snapshotu pro každou skladbu. Každý výskyt má vlastní index; sdílené snapshoty zůstávají společné. Při kopírování výběru ze samotné fronty používá společný deepcopy memo. Regrese existujících queue a multiselect funkcí ověřeny celou sadou.
- **384 offline testů prošlo**. Šest nových testů s podscénáři pro tři zdroje: celé Next/Append s běžícím audiem, přesné duplicity a cover; prázdná fronta/pauza/Stop; jednotlivé i vybrané upload řádky a odznačení po akci; save do existujícího cíle s/bez duplicit i nový neveřejný playlist; 2101 položek s jediným vytvořením zdroje; odmítnutí nesprávného/neúplného/prázdného/busy/přecházejícího zdroje. Účet/audio mockované.
- Šest QML scénářů (tři zdroje × 900×600/1280×800) otevřelo skutečné nabídky, vyvolalo nové Next/Append, ověřilo zachování hraní a stránku, otevřelo save dialog a dokončilo ověřený mock zápis s automatickým zavřením. Bez QML varování. `git diff --check` prošel.
- Skutečný test: při hraní jiné skladby přidat z ⋮ celé Nahrané skladby, album či interpreta jako další a na konec; ověřit pořadí a pokračování audia. Z hlavního seznamu uložit celek do playlistu; zkontrolovat i jednotlivé a označené skladby. Navigace/řazení a průzkum Mixu zatím nejsou součástí tohoto kroku.

## 0.3.45-dev – lokální náhodné přehrávání Nahraných, přijato

- Michal uložil předchozí celek jako **3689b13**, pracovní strom byl čistý. Povolil první samostatný krok sjednocení Nahraných: náhodné přehrávání seznamu skladeb, nahraného alba a skladeb nahraného interpreta.
- Seznam Nahrané skladby má vlastní nabídku ⋮ → Přehrát náhodně. Nový `shuffleUploadSongs` míchá přesné indexy načtené knihovny; nezískává další katalogovou/watch frontu. Zdroj, řazení, snapshot a generace fronty zneplatní opožděný výsledek. Detail nahraného alba/interpreta používá dosavadní lokální `shuffleDetail`; dostupnost není vázaná na katalogové playlist ID. Detail nyní nese kind/browseId také pro tyto dva upload typy. Mix se nenabízí.
- U nahraného interpreta se `get_library_upload_artist` volá s `limit=None` místo dosavadních 2000. Podpora None ověřena v kódu instalované ytmusicapi: předává neomezený remaining_limit pokračováním. Nahrané skladby už None používaly a album vrací své tracks. V tomto kroku se nemění způsob plného načtení na stránkování.
- Všechny přehratelné výskyty včetně duplicit zůstávají; přesný zdrojový index, upload druh, thumbnail/album/interpret se zachovají. Prohlížený seznam se nemíchá. Po spuštění Fronta, cover vrátí původní sekci/detail bez restartu audia; nová fronta resetuje Repeat. Žádné vymyšlené playlistové edit bindingy pro upload kolekce.
- **378 offline testů prošlo**. Šest nových testů s podscénáři pro všechny tři zdroje: výskyty/metadata/cover a žádné opakované načtení pro Shuffle, Next/Previous/Repeat All/One/Stop/konec, selhání se zachováním audia a Repeat, opožděné výsledky po Stop/nové skladbě/navigaci, 2101 skladeb interpreta, filtrování nedostupných/chybějících ID a prázdné zdroje. Dva starší testy upraveny na novou podporu upload detailů a jejich metadata. Účet/audio mockované.
- QML 900×600/1280×800 × tři zdroje: otevření skutečné nabídky ⋮, aktivace Přehrát náhodně, přechod do Fronty, celý počet, původní pořadí zdroje a návrat přes `showPlayingList` do správné sekce při zachování fronty/audia. Bez QML varování, API/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: Nahrané skladby → ⋮ → Přehrát náhodně; pak totéž v otevřeném nahraném albu a interpretovi. Ověřit Frontu, cover, další/předchozí, Repeat a Stop. Zatím necommitováno; další akce až po přijetí tohoto kroku.

## 0.3.44-dev – cover z mixu zpět do zdrojové kolekce, přijato

- Michal skutečným testem potvrdil celek jako otestovaný a funkční. Změny 0.3.42–0.3.44 (playlisty po blocích, dynamické RD mixy a návrat coverem) přijaty a připraveny ke společnému commitu.

- Michal při testu 0.3.43 uvedl, že celek vypadá dobře, ale po spuštění Mixu z playlistu/alba/interpreta cover zůstával ve Frontě. Dosavadní kód takové frontě záměrně přiřazoval pouze původ `playing`; nešlo o poruchu kliknutí. Nově Mix stejně jako Shuffle zachytí původní kolekci, její detail/záložku a navigační kontext před přechodem do Fronty. Stejné chování má Mix z hlavní Oblíbené hudby.
- Doporučením se nepřiděluje index skladby v původním seznamu (index -1). Doplňování rádia uchovává původní zdroj i pro nové bloky; samostatný odkaz na zdroj fronty brání převzetí kontextu ručně vložené skladby. Cover obnoví snapshot bez nového API dotazu, přestavby fronty nebo restartu audia. Endpointy Mixu, výběr doporučení a načítání RD zdrojů se nemění; rádio z jednotlivé skladby má dosavadní chování.
- **372 offline testů prošlo**. Očekávání původního návratu pouze do Fronty nahrazena obnovou zdroje; ověřeny playlist/album, všechny záložky interpreta, Oblíbené, později doplněná doporučení, odchod do jiné kolekce, zachování fronty a žádný nový start audia. API/audio mockované.
- QML: šest scénářů (playlist/album/interpret × 900×600 a 1280×800), skutečné Main.qml a jeho `showPlayingList`, automatický přechod do Fronty po spuštění Mixu, návrat před i po doplnění. Bez QML varování; účet/audio/obrázky mockované. `git diff --check` prošel.
- Reálný test: u playlistu, alba a interpreta spustit Mix → Fronta → cover; má obnovit zdroj při pokračujícím poslechu. Zopakovat po doplnění a spuštění nové skladby z konce fronty. Změny 0.3.42–0.3.44 stále společně necommitované; poslední commit 0bc66cb.

## 0.3.43-dev – RD mixy na vyžádání podle přehrávání, čeká na reálný test

- Skutečný test 0.3.42 odkryl odlišné cesty pro „My Supermix“: Mixy pro vás zobrazily 120 položek, Knihovna → Playlisty přednačítala další stránky až do chyby. Přímým čtecím porovnáním home feedu a knihovny bylo ověřeno stejné playlistové ID obou karet. Watch cesta používala limit 100 (celé bloky daly 120), nikoli důkaz přirozeného konce. Browse test byl vlastní hranicí zastaven po 8×100 řádcích, stále s novými videoId a pokračováním; skutečná příčina pozdější uživatelské chyby není potvrzená a v tomto kroku se nedohledává.
- S Michalem domluvené praktické pravidlo: po odstranění volitelného VL prefixu **RD… → dynamický mix/rádio**, ostatní playlisty zachovat konečné načítání. Nejde o tvrzení o formální dokumentované garanci všech ID; je to zvolená strategie aplikace, která respektuje skutečné ukončení serverového pokračování. Samotný prefix RDTMAK mají v účtu i New Release/Discover/Replay; první browse odpovědi všech tří daly 100 řádků, neudaly trackCount a nabízely pokračování. Neodvozovat konečnost podle přeložených názvů či předpokládaných počtů.
- `loadMixTracks` pro RD přechází do stejné společné cesty jako `loadPlaylistTracks`. Nový náhled vezme pouze první přehratelný watch blok (`limit=0`, shuffle=False, bez vynuceného radio reseedu), zachová kurzor stejného mixu a nic dalšího při pouhém prohlížení nepřednačítá. Pokud je první blok prázdný/nepřehratelný a má pokračování, hledání náhledu má nejvýše tři stránky. Názvy a velikost bloků vrací YTM; 120/100/50 se nenastavuje jako velikost mixu.
- Po spuštění skladby z náhledu se sváže přesná fronta s touto instancí kurzoru. `_maybe_refill_radio` u této fronty používá původní kurzor mixu namísto CLI rádia z poslední skladby. Další jediný blok žádá až u konce fronty podle stávajícího refill prahu, během přehrávání nebo čekání na blok; žádné eager řetězení. Pauza a Stop nespouštějí další požadavky; rozpracovaný blok lze bezpečně připojit bez obnovení zvuku po Stop. Zachována přednačítaná skladba, audio/čas/Repeat, ruční i serverové opakované výskyty a rostoucí cover snapshot. Náhled stejného mixu otevřený druhou cestou nezruší již hrající kurzor.
- Stav „má pokračování“ je oddělen od „právě probíhá načítání“. Repeat All neobaluje dočasný konec mixu; EOS počká a naváže po příchodu bloku. Žádné pokračování = normální konec. Prázdný blok s kurzorem a transportní chyba mají 30s odstup před dalším pokusem, bez rychlé smyčky a bez modalního okna; chyba parsování/opakovaného pokračování označí doplňování jako neúplné. Ochrana WatchPages proti opakovaným tokenům se neruší ani se token automaticky neprohlašuje za normální konec.
- Detail nese `dynamicMix`, informuje „Dynamický mix · X načtených skladeb“ a vysvětluje doplňování během poslechu; řádky náhledu jsou použitelné. Kolekční Shuffle/edit/save celého nekonečného zdroje není nabízeno; jednotlivé a označené načtené skladby lze použít. Fronta ukazuje dynamický stav a při skutečném požadavku načítání/čekání. Pevné PL/LM/LL/OLA zdroje se pravidlem RD neoznačují; přijaté Rádio/Mix ze skladby/alba/interpreta zůstávají na dosavadním refill řešení.
- **371 offline testů prošlo**, včetně 16 nových: obě cesty/stejné ID/jen náhled, prefixy/VL, dva bloky až při postupu a serverový konec, cizí přehrávaná fronta, EOS/Stop/pauza/Repeat, ruční výskyty/duplicity, cover/navigace/nová fronta, opětovný náhled stejného mixu, retry stejného kurzoru s odstupem, prázdný blok, vadné pokračování a konec po prvním bloku. Dřívější radio test nepřidává další rádio nad již otevřeným RD zdrojem; jeho samostatnou cestu nyní ověřují nové testy. Účet/audio v testech mockované.
- QML 900×600 a 1280×800 pro obě vstupní místa (4 procesy): skutečný dvojklik, použitelný náhled bez spinneru a bez druhého dotazu, dynamická Fronta, doplnění až u konce, dostupný Stop během požadavku, žádný rozjezd po Stop a cover do narostlého zdroje. Bez QML varování, API/audio/obrázky mockované.
- Navíc omezená skutečná read-only kontrola existujícího Supermixu přes instalovaný WatchPages: první blok **24/24 přehratelných**, druhý **24/24**, oba s pokračováním. Pouze dva bloky, žádné přehrávání či zápis do historie/knihovny, žádné dumpování odpovědí/credentials. Nejde o test dlouhodobého poslechu.
- Reálný test 0.3.43: My Supermix z obou míst má po otevření jen náhled, počet sám neroste. Spustit skladbu a ve Frontě přejít blízko konce; přibude další blok stejného mixu. Ověřit cover, Stop/pauzu a zároveň běžný velký playlist (ten se dál doplní celý). 0.3.42 a jeho oprava zatím společně necommitované, poslední commit stále 0bc66cb. Až po potvrzení další krok/commit.

## 0.3.42-dev – playlistové detaily po blocích, čeká na skutečný test

- Michal uložil přijaté přemíchání fronty jako **0bc66cb** a povolil další krok. Detaily playlistů včetně automatického „Liked Music“ se nyní otevírají po prvním serverovém bloku přes PlaylistPages/get_playlist(limit=0); další browse pokračování běží po stránkách na pozadí bez globálního busy. PlaylistPages poskytuje metadata první stránky (title/owned bez tracks), žádný dodatečný dotaz na hlavičku. Limit celkového počtu se nepřidává.
- Viditelné skladby lze během doplňování vybrat jedním klikem a přehrát dvojklikem/Enterem. Ostatní kontextové/hromadné akce, Shuffle/Mix a úpravy/uložení celého playlistu čekají na dokončení. Hlavičky detailů v Knihovně/Hledání/Mixech mají lokální panel „Načítám další skladby…“, vysvětlení přehrávání, chybový stav a krátké potvrzení celého načtení. Přehrávací ovládání zůstává dostupné.
- Fronta spuštěná z prefixu se sváže s konkrétní obnovou playlistu; připojuje všechny další přehratelné výskyty v serverovém pořadí, včetně duplicit a přesných setVideoId bindingů. Zachová audio/čas/pauzu/rating/Repeat/ručně přidané objekty. Na dočasném konci počká, Repeat All nezabalí neúplný prefix, Repeat One opakuje aktuální; Stop zruší automatické navázání, načítání pokračuje. Nový bezprostřední nástupce přesměruje prefetch.
- Cover snapshot roste spolu se stejnou frontou; při odchodu do jiné kolekce pokračuje načítání přehrávaného playlistu bez přepisování nového detailu. Bez připojené fronty se opuštěné načítání dál neprodlužuje; obnovený nedokončený prefix se označí neúplný a lze playlist otevřít znovu. Nová fronta, obnova téhož playlistu a pozdní stránky jsou odlišené. Foreground busy odloží aplikaci background výsledku, aby nová navigace/zápis měly přednost.
- Chyba další stránky ponechá prefix viditelný, označí seznam/frontu neúplné a zruší čekání bez modalního okna. Chyba prvního bloku ponechá předchozí detail/audio, zobrazí bezpečnou chybu s typem výjimky. Surová data/tokeny se nevypisují. Nedostupné položky zpracovává dosavadní parser/usable_tracks; nejde o opravu nejasných počtů metadat YTM.
- Výjimka: pokud ještě máme lokálně čekající přesun položek playlistu, ponechává se původní úplné get_playlist(limit=None) a projekce pořadí před vystavením seznamu. Potvrzení čištění pending removed IDs se provádí až nad úplným seznamem, ne prvním prefixem. Aktualizace uložených playlistových snapshotů sdílí jednu hlubokou kopii seznamu namísto kopírování pro každý queue výskyt.
- **355 offline testů prošlo** (18 nových pro playlistové bloky: prefix/akce, přehrávání/doplnění/přesné výskyty, EOS/Stop/Repeat All/One/pauza/ruční vložení, chyby, cover/navigace, refresh/nová fronta/nový playlist, foreground busy, 3000 položek/prázdné stránky, první chyba a jednorázové prázdné dokončení). Parser test navíc kontroluje metadata. Dosavadní mock klienti používají jednorázovou stránku; save test očekává nový první limit=0, jeho zápisové ověření dál úplné. Celá sada žádný účet ani reálné audio nepoužívá.
- QML 900×600/1280×800: skutečný dvojklik na viditelnou skladbu během blokované druhé stránky, lokální banner/spinner, neaktivní Shuffle, růst Fronty, dostupný Stop, dokončení bez rozjezdu po Stop a cover do úplného playlistu; bez QML varování. Obrázky/API/audio mockované.
- Reálný test: velký playlist/„Liked Music“ v Knihovna → Playlisty, rychlý první seznam, dvojklik během indikace načítání (příprava audia dál může trvat), růst Fronty a dokončení. Ověřit cover a pak dostupné Shuffle/úpravy playlistu. Detaily alb a katalog interpreta zde nemění načítání; Nahrané/jejich Shuffle a ověření možností Mixu jsou další samostatné kroky po přijetí a commitu.

## 0.3.41-dev – lokální přemíchání aktuální fronty, přijato

- Michal skutečným testem potvrdil „funguje“. Lokální přemíchání fronty přijato, připraveno k commitu.
- Předchozí krok uložen Michalem jako **6135d69**, potom povolil přemíchání fronty. `shuffleQueue` nyní lokálně zamíchá kopii pořadí všech zbývajících přesných výskytů bez get_youtube_shuffle_tracks/get_watch_playlist. Ruční i kolekční výskyty se míchají společně. Vynechá se pouze aktuální pozice, nikoli všechny skladby se stejným videoId.
- Aktuální výskyt zůstává tentýž objekt a stane se prvním ve Frontě; audio se znovu nespouští, čas/pausa/rating/Repeat se nemění. Ostatní zahrnují i již přehrané skladby, jako dosud. Zachovány objekty, původy, edit bindingy a duplicity; přepočítají se source indexy/marker a přednačítání nového nástupce. Při Stop je fronta zamíchaná bez rozjezdu. Marker/generace/current hlídají opožděný výsledek; chyba nezmění frontu.
- Lokální míchání nepotřebuje source_playlist_id ani přihlášeného API klienta; podporuje také frontu interpreta/ručně sestavenou frontu. Dosavadní ochrany rádia, neúplné/načítající se fronty, přechodu audia, odebrané aktuální položky a smazaného zdrojového playlistu zachovány. QML tooltip už netvrdí, že míchá YTM. Mix/refill a načítání kolekcí se nemění.
- **337 offline testů prošlo**, z toho 18 upravených/nových testů aktuální fronty: běžná/náhodná/pauza/Stop, ruční výskyty, duplicity, přesné objekty/bindingy, čas/rating/Repeat, rušení starého prefetch a nový nástupce, opakované míchání, selhání a zastaralé výsledky, editace zdrojového playlistu, 2200 výskytů, fronta bez source ID i API a odmítnutí neúplných front. QML 900×600/1280×800: skutečný klik na Zamíchat, stejný audio objekt/čas bez restartu, nové pořadí a cover; bez QML varování. API/audio mockované.
- Skutečný test: ve Frontě Zamíchat během hraní i pauzy, včetně přidaných skladeb a fronty interpreta; čas a skladba mají pokračovat, ostatní pozice se promíchat. Ověřit i Stop a cover. Po přijetí/commitu dalším krokem sjednocení načítání playlistových detailů po blocích, nikoli další serverové Shuffle.

## 0.3.40-dev – stejné pořadí akcí interpreta jako u kolekcí, přijato

- Michal potvrdil také výsledné pořadí menu v 0.3.40: „je to ok“. Podkrok přijat, připravený k commitu.
- Michal skutečně potvrdil funkčnost lokálního Shuffle interpreta (0.3.39), požádal jen o prohození menu. Po zavření aplikace povolil úpravu: nejprve „Přehrát náhodně“, pod ním „Spustit mix“. Stejné pořadí jako u alba/playlistu; názvy, podmínky dostupnosti a napojené akce zachovány.
- QML kontrola v 900×600/1280×800 otevřela skutečné menu, ověřila viditelnost/dostupnost a svislé pořadí obou položek, poté Frontu, cover a Stop; bez QML varování, účet/audio mockované. Přehrávací kód se neměnil, plná sada se pro samotné prohození neopakovala (předchozí 334 testů prošlo).
- Poslední skutečný commit je nyní **045383a** (má stejný název jako albumový commit, ale obsahuje navazující změny); aktualizovaný `tests/test_artist_playback.py` zůstal mimo něj. Při následujícím commitu uložit tento test spolu s Main.qml, verzí a dokumentací. Není potřeba znovu ukládat již commitovaný backend.


## 0.3.39-dev – lokální Shuffle interpreta, čeká na skutečný test

- Michal uložil přijaté album jako **e408639** a povolil další podkrok. Interpret nyní míchá již načtenou sekci Skladby lokálně, nikoli stále stejné serverové shuffleId. Při otevření interpreta už existující `_load_artist_section` načítá dostupný songs browseId přes get_playlist(limit=None); toto načítání zůstává. Shuffle znovu nestahuje katalog, nevytváří watch frontu a neomezuje seznam na MIX_LIMIT.
- Dostupnost akce vychází z neprázdného načteného seznamu skladeb, nikoli shuffleId. Interpret bez načtených skladeb nemá lokální Shuffle; Mix může nadále fungovat podle radioId. Nejde o slib získání celého vydaného katalogu nad rámec toho, co YTM zpřístupní v sekci Skladby.
- Zachovány všechny přehratelné výskyty včetně duplicit. Na záložce Skladby má každý výskyt přesný index v jejím aktuálním řazení. Při spuštění ze záložky Alba/Singly cover obnoví tuto záložku; skladbám se nevymýšlí index albumové karty (mají -1). Prohlížený seznam se nepřehazuje, fronta je hned konečná. Nové spuštění resetuje Repeat. Stop, změna fronty i změna detailového snapshotu zneplatní pozdní výsledek.
- Mix interpreta, jeho endpoint a průběžné doplňování zůstávají na YTM. Akce Zamíchat existující frontu stále používá dřívější serverovou cestu a čeká na samostatný podkrok. Stránkování detailů playlistů též zatím neimplementováno.
- Testy artist playback aktualizovány na lokální Shuffle, radio regresní testy zachovány. Odstraněno 14 integračních testů `test_shuffle_paging.py` pro již nepoužívané uživatelské serverové Shuffle streamy; testy samotného WatchPages/parserů i porovnávací diagnostiky zůstávají. Soukromé pomocné metody watch streamů v backendu zatím ponechány, nedělá se rozsáhlé čištění v tomto funkčním podkroku.
- Kontroly: **334 offline testů prošlo**. Pět nových testů: Shuffle bez shuffleId, úplné dostupné načtení 205 výskytů přes pointer bez reloadu, přesné indexy a cover záložky Skladby, opakovaná randomizace/Repeat/konec a zneplatnění po Stop či změně záložky. Zachovány radio/refill/selhání/priority, duplicity a cover Alb. QML 900×600/1280×800: Fronta, celý počet bez doplňování, cover do interpreta a Stop; bez QML varování, API/audio mockované.
- Skutečný test: interpret → ⋮ → Přehrát náhodně (i z Alb/Singlů), zkontrolovat počet podle dostupné sekce Skladby, další spuštění/nové pořadí, cover a Repeat/Next/Previous. Mix zůstává samostatný. Po potvrzení commit, teprve pak lokální přemíchání existující fronty.

## 0.3.38-dev – lokální Shuffle alb přijato

- Michal skutečným testem potvrdil „album funguje“. Podkrok přijat; připraven k samostatnému commitu.
- Předchozí celek uložen Michalem jako **1bdf196**, pracovní strom byl čistý. Po souhlasu další samostatný podkrok: `shuffleDetail` používá stejné lokální míchání přesných indexů pro album i playlist. Vstupem je celý již načtený normalizovaný seznam; žádný nový get_album/get_playlist ani serverový get_watch_playlist pro náhodné pořadí. Výskyty, metadata a prohlížené pořadí se zachovají. Přesný playlistový edit binding se přidává pouze playlistům, nikoli albům.
- Zachován cover do původního alba, přednačítání, reset Repeat při nové frontě, Repeat All/One, Stop/Next/Previous a odmítnutí opožděného výsledku po změně zdroje/fronty. Nová fronta je hned konečná bez WatchPages. Dostupnost akce pro podporovaná alba zůstává dosavadní; nahraná alba nejsou tímto podkrokem zapojena. Mix alba a jeho doplňování se nemění.
- Albumové testy přepsány z očekávání starého serverového Shuffle na přesné lokální výskyty; testy WatchPages/parserů zůstávají a asynchronní konečné streamy se nyní integračně ověřují na dosud serverovém Shuffle interpreta. To stále nemapuje počáteční blok na přesné zdrojové pozice; očekávání testu zachovává dosavadní chování, nikoli novou opravu interpreta.
- Kontroly: **343 offline testů prošlo**; sedm cílených albumových testů zahrnuje přesné duplicitní výskyty/cover/prefetch/Repeat, opakované míchání bez reloadu, 1635 položek a konec, zneplatnění po Stop/navigaci, selhání, Repeat One a nepodporované/prázdné zdroje. QML 900×600/1280×800: Fronta, celý počet bez doplňování, cover do alba a Stop, bez QML varování. API/audio mockované.
- Skutečný test: otevřít album → ⋮ → Přehrát náhodně; celá kolekce ve Frontě, nové spuštění znovu míchá, cover vrátí původní pořadí alba. Ověřit Repeat a Next/Previous. Mix zůstává serverový. Další kroky až po přijetí a commitu: interpret, přemíchání fronty, stránkování detailů playlistů.

## Přijetí aktuální opravy a připravený commit

- Michal po skutečném testu 0.3.37-dev potvrdil „funkční“. Pomalá příprava hlavních Oblíbených je tímto přijatá. Ověření celé sady nových funkcí nadále rozlišovat podle historických záznamů níže.
- Poslední commit zůstává eb531ef; připravované uložení zahrnuje i dosavadní navazující změny: kolekční Mix, přepínatelnou diagnostiku, stránkování hlavních Oblíbených a souběžné přehrávání, diagnostiku/cyklické serverové Shuffle, lokální Shuffle playlistů/Oblíbených a opravu kopírování. Není to pouze dvouřádková optimalizace.
- Následují samostatně alba, interpreti, přemíchání fronty a sjednocení stránkování playlistů.

## 0.3.37-dev – odstranění pomalého kopírování při Shuffle hlavních Oblíbených

- Michal potvrdil funkčnost lokálního Shuffle, ale hlavní Oblíbené se připravovaly přibližně 20 s, kdežto „Liked Music“ přes detail playlistu přibližně sekundu po načtení seznamu. Načítání detailu playlistu nadále není po blocích. Hlavní Oblíbené čtou LM stejně jako instalované get_liked_songs; ID konkrétní automatické playlistové karty nebylo živě ověřeno. Obě vstupní cesty ponechat, cílově stejné chování.
- Příčina neefektivity v `_start_generated_queue`: pro každý výskyt samostatný deepcopy původu včetně celého zdrojového seznamu (kvadratická práce/paměť). Nově jeden společný memo pro hluboké kopírování celé fronty: společné snapshoty se kopírují jednou, individuální záznamy původu/indexy zůstávají oddělené a zdroj je izolovaný od vstupu. Nemění se pořadí, načítání, Shuffle algoritmus, Mix endpoint/refill ani navigace. Stejný helper používá i artist Shuffle; zachovává mu původní chování a odstraňuje stejnou neefektivitu.
- Místní izolované měření samotného kopírování se syntetickými normalizovanými položkami: původní 500 položek 2,1273 s / 500 kopií seznamu; opravené 500 položek 0,0077 s / 1 kopie; opravené 1635 položek 0,0229 s / 1 kopie. Nejde o čas celého přehrávání ani yt-dlp; skutečné zrychlení ověří Michal.
- **346 offline testů prošlo**, dva nové regresní testy sdílení snapshotu napříč výskyty, samostatných indexů a izolace od původního vstupu, včetně obnovy coverem po změně prohlížených dat. Předchozí velký test 1635 položek dál kontroluje všechny výskyty. QML 900×600/1280×800: celá Fronta, cover a Stop, bez QML varování, API/audio mockované.
- Připraveno k reálnému testu: hlavní Oblíbené po dokončení seznamu → Přehrát náhodně; zkontrolovat výrazně kratší přípravu fronty (příprava audia dál může trvat), celý počet a cover. Další podkroky zůstávají samostatné: lokální album/interpret/aktuální fronta a sjednocení stránkování detailů playlistů; nyní neimplementováno.

## 0.3.36-dev – lokální Shuffle Oblíbených z hlavního menu

- Michal upozornil na nejasné rozlišení dvou cest: detail „Liked Music“ v Knihovna → Playlisty už používá lokální playlistové Shuffle z 0.3.35, zatímco Oblíbené v hlavním menu používaly serverové WatchPages. Po souhlasu opraven nyní i tento samostatný pohled. Výsledek skutečného testu předchozího playlistového kroku zatím nebyl výslovně potvrzen, neoznačovat jej automaticky jako přijatý.
- `startLikedPlayback('shuffle')` míchá lokálně přesné indexy všech načtených výskytů v aktuálním snapshotu Oblíbených. Žádný watch požadavek ani nové stahování seznamu. Zachová duplicity, normalizovaná metadata a přesnou pozici každého výskytu pro cover/aktivní řádek. Celá fronta je konečná hned, bez WatchPages či indikace doplňování.
- Nadále nutné dokončené načtení celých Oblíbených (`likedComplete`); načítající se či neúplný seznam se nemíchá. Prohlížené řazení a cover kontext zůstávají. Každé nové spuštění míchá znovu a resetuje Repeat; chyba, Stop či změněný zdroj zneplatní výsledky stejně jako dříve. Mix přes RDAMPLLL a jeho doplňování nezměněny.
- **344 offline testů prošlo**, včetně pěti nových: 1635 přesných výskytů s duplicitami a bez reloadu, opakovaná randomizace/Repeat/Next/Previous/konec, odmítnutí neúplného seznamu, opožděný výsledek po Stop nebo změně seznamu a selhání se zachováním audia. Starý test coveru aktualizován na lokální Shuffle; serverové stránkování nadále testuje album/interpreta. QML 900×600 a 1280×800: Fronta, celý počet bez doplňování, cover do hlavních Oblíbených a Stop; bez QML varování. Účet/audio mockované.
- Čeká na skutečný test: **Oblíbené z hlavního menu → po dokončení načítání ⋮ → Přehrát náhodně**. Zkontrolovat celý počet, opakované spuštění, cover, Next/Previous a Repeat. Alba, interpreti a Zamíchat existující frontu stále čekají na svůj podkrok; Mix neměnit.

## 0.3.35-dev – lokální spuštění náhodného playlistu, čeká na Michalův test

- Diagnostika stejného playlistu potvrdila: metadata 1675, surové odpovědi 1635 řádků skladeb, parser 1635, GUI 1635; 1599 různých videoId, 36 opakovaných výskytů, GREY_OUT 0, pomocných pokračování 16, ostatních řádků 0. Žádná položka se neztratila parserem. Příčina rozdílu metadat 40 zůstává neznámá. Michal našel nedostupná videa na klasickém YT, ale jejich vazba na těchto 40 není prokázána. Export yt-dlp (přesměrovává Music na klasický YouTube) má podle Michala 1521 názvů / 1491 ID; totožnost účtu/kolekce a konkrétní ID dosud neporovnány. Neprohlašovat 1491 za ověřený úplný počet.
- Po souhlasu implementován pouze první podkrok: **Přehrát náhodně v detailu playlistu** míchá lokálně indexy všech již načtených přehratelných výskytů. Žádné opakované stahování obsahu ani serverové Shuffle; kopie pořadí nezmění prohlížený seznam. Nové spuštění znovu volá random.shuffle, bez pevného seedu; totožné pořadí náhodou není matematicky vyloučeno. Úmyslné duplicity zůstávají, přesné původní indexy i setVideoId bindingy dovolují synchronizaci úprav playlistu.
- Zachováno nahrazení starého audia až po úspěchu, reset Repeat při nové frontě, prefetch, Fronta a cover do původního playlistu. Lokální fronta je hned konečná, nepřipojuje WatchPages. Stop/navigace/změna staré fronty zneplatňují opožděný výsledek. Chyba zachová původní přehrávání.
- **Alba, Oblíbené v samostatném pohledu, interpreti i akce Zamíchat existující frontu zatím používají předchozí cestu.** Mix/Rádio/refill nezměněny. Tyto části patří do dalších samostatných podkroků; lokální Shuffle nelze před dokončením celého vstupu aplikovat jako úplné zamíchání.
- Kontroly: **339 offline testů prošlo**. Pět nových testů lokálního playlistu: přesné duplicitní výskyty/bindingy, cover/pořadí/Repeat/prefetch, opakovaná randomizace bez reloadu, 1635 výskytů a konec, opožděný výsledek a selhání. Staré testy serverového Shuffle ponechány pro album; stránkované testy dál pokrývají album/Oblíbené/interpreta. Test následného přemíchání fronty má deterministický počáteční lokální pořádek. API/audio pouze mockované.
- QML 900×600 a 1280×800 prošlo: skutečné Main.qml s mockovaným účtem/audio, přepnutí do Fronty, celý počet bez načítacího stavu, cover do původního playlistu a Stop; bez QML varování.
- Skutečný test: otevřít tentýž playlist, zvolit Přehrát náhodně; celá načtená kolekce se objeví ve Frontě bez cyklu a bez indikace doplňování, druhé spuštění znovu míchá. Cover vrací původní playlist, běžné pořadí prohlížení zůstává. Ověřit Repeat/Next/Previous. Commit až po Michalově potvrzení, pak další zdroj.

## Rozdíl 1675 / 1635 – diagnostika surových řádků připravena

- Michalův skutečný běžný test stejného playlistu: metadata **1675**, knihovna vrátila **1635** položek, všechny přehratelné podle GUI; **1599** různých videoId a **36** opakovaných výskytů. **17** požadavků bez shodného opakování. Oproti Shuffle (828 různých videoId) se běžný obsah načetl bez zachyceného cyklu. Zatím není doloženo, kde mizí zbývajících 40 položek.
- Povolená úprava pouze samostatného diagnostického nástroje: stejný `tools/compare_shuffle.py --ordinary` nyní zachytí v RAM seznamy řádků první playlistové police a navazujících odpovědí. Počítá řádky skladeb před parserem, GREY_OUT, pomocné pokračovací a ostatní řádky odděleně. Nad týmiž řádky lokálně znovu použije instalovaný `parse_playlist_items` s collaborative nastavením a vypíše vynechané řádky i rozdíl proti veřejnému výsledku knihovny. Žádné další síťové požadavky; žádný výpis názvů, ID, tokenů ani obsahu odpovědí. Neznámé schéma explicitně selže, nesmí se vykázat jako nula chybějících položek.
- GREY_OUT a vynechání parserem jsou oddělené veličiny. Instalovaný parser může nedostupný řádek zachovat; například konkrétní titul „Song deleted“ vynechává. Toto zjištění z kódu/testu zatím nevysvětluje konkrétních 40 položek skutečného playlistu.
- **12 cílených offline testů prošlo** (původních 10 + skutečný parser nad smazaným/nedostupným/pomocným řádkem a odmítnutí neznámého schématu); syntaxe a diff bez chyb. GUI ani přehrávání se nemění. Čeká se na opakování běžného testu Michalem.
- Domluvený další směr po této diagnostice: lokální Shuffle běžného seznamu, nejprve playlisty, potom samostatně ostatní zdroje; zachovat úmyslné výskyty. U interpreta nové pořadí dostupného vstupu, nikoli slib širšího výběru skladeb. Mix/Rádio ponechat doporučením YTM včetně průběžného doplňování. Dosud neimplementováno, před úpravami aplikace znovu domluvit zavření.

## Diagnostika běžného obsahu playlistu – čeká na skutečný test

- Opravené srovnání Shuffle skutečně doběhlo: původní helper 1667 položek / 828 různých videoId / 34 požadavků, z nich 16 opakovaných. Nový pager nad stejnými odpověďmi přijal 834 položek / stejných 828 videoId, se shodným pořadím prefixu. Stránka 18 vrátila opakované pokračování stránky 1 a 49 již viděných videoId. Potvrzen cyklus této náhodné fronty; nikoli skutečná velikost uloženého playlistu ani univerzální příčina.
- Michal upřesnil počet ve webovém YTM na **1675**, kdežto 1635 byl ručně předaný cíl srovnání. Z počtu unikátních videoId nelze určit počet skutečných výskytů v playlistu.
- Povolený další krok: `env/bin/python tools/compare_shuffle.py --ordinary`, zvolit tentýž playlist (dosud číslo 2). Nástroj použije veřejný instalovaný `get_playlist(limit=None)` bez Shuffle, related/suggestions a ručního cíle. Vypíše číselný trackCount z metadat (pokud jej API poskytne), všechny načtené řádky, přehratelné řádky podle GUI, různé videoId, opakované výskyty a řádky bez videoId. Nic nededuplikuje; nesoulad metadat s načtenými řádky neskrývá.
- Přesné signatury požadavků zůstávají pouze v RAM; opakovaný požadavek se odmítne ještě před odesláním. Bez úspěšného návratu knihovny se nevypíše dokončený souhrn. Limit 100 požadavků / 180 s mezi požadavky; aktivní HTTP se řídí timeoutem klienta. Výjimky pouze pevný důvod nebo název typu. Žádné audio, zápisy do účtu, výpisy tokenů/body ani změny GUI.
- Kontroly: všech **10 cílených offline testů** srovnávacího nástroje prošlo; pět původních plus běžný skutečný parser s pokračováním a úmyslnou duplicitou, opakovaný požadavek, limit, chybějící/nepřehratelné položky a zákaz kombinace --ordinary s ručním cílem. Další rozhodnutí až po skutečném běžném načtení; P2b nepřijímat, P3 nezahajovat.

## Oprava srovnávacího nástroje – vedlejší účinek _send_request

- První skutečný srovnávací běh přijal 34 odpovědí původní metodou, ale replay skončil po první stránce `replay_request_mismatch`. Z tohoto neúplného výstupu se nedělá závěr o shodě/chybě původního Shuffle.
- V instalovaném ytmusicapi `_send_request` před odesláním mění předaný body přes `body.update(self.context)`. Původní testovací replay vracel pouze odpověď a tento vedlejší účinek nenapodobil. Následující požadavek proto měl jiný body. Nově se v RAM zachytí i body po živém volání a replay přesně obnoví jeho stav. Striktní kontrola parametrů před voláním zůstává; žádné rozdíly se tiše neignorují. Žádný nový živý dotaz/replay na síť, žádné ukládání odpovědí/contextu na disk.
- Pět cílených offline testů prošlo, včetně nového regresního testu s mutací context/visitorData jako ve skutečné knihovně a kontrolou, že se tajná data nevypisují. Chování GUI a WatchPages se nemění. Nutno zopakovat stejný příkaz a dodat dokončené srovnání.

## Připravený srovnávací test původního a nového Shuffle (GUI stále 0.3.34-dev)

- Diagnostický log (3) doložil `repeated_continuation` na stránce 8: dosud 344 položek, cílově 1635, další blok 49 řádků / 0 nových videoId / 49 dříve viděných; pokračování totožné s tokenem stránky 1. Blok se podle posloupnosti videoId liší od bezprostředně předchozího. Ochrana jej odmítla před připojením. První blok byl načten za 0,544 s. Potvrzuje se cyklus v konkrétní běžící posloupnosti, nikoli zatím jeho příčina či úplná shoda s původním helperem.
- Michal souhlasí s porovnáním a aplikaci zavřel. Nový samostatný `tools/compare_shuffle.py` nemění přehrávání GUI. Spustí původní `get_youtube_shuffle_tracks` přes přesný původní `get_watch_playlist(limit=...)` a zachytí v RAM odpovědi i signatury požadavků. Potom tyto stejné odpovědi lokálně přehraje novému WatchPages. Každý nový požadavek musí přesně odpovídat původnímu endpointu/body/parametrům; odlišnost test ukončí, místo aby porovnával jiné fronty. Nevytváří se druhé náhodné serverové pořadí.
- Výstup: počet původních položek a různých videoId, opakované výskyty/požadavky, počet přijatých položek nového postupu, shoda pořadí společného začátku a bezpečný důvod zastavení. Duplicity uloženého playlistu mohou být úmyslné; jejich počet sám o sobě neprokazuje chybu.
- Příkaz pro stejný playlist z logu: `env/bin/python tools/compare_shuffle.py --limit 1635`. Bez --playlist nabídne číslovaný výběr z knihovny včetně Oblíbených. Zvolit stejný playlist; nevyrábět jinou kolekci. Omezeno na 100 odpovědí a 180 s kontroly mezi požadavky (probíhající HTTP může doběhnout podle session timeoutu). Odpovědi/tokeny zůstávají jen v RAM; nedumpují se credentials, URL, body ani text síťových výjimek. Žádné audio, zápisy do historie či playlistů; lokální přihlášení stejné jako GUI.
- Čtyři nové offline testy: skutečný původní helper + instalované watch parsery nad cyklickými odpověďmi (26 položek/4 různá videoId proti 4 přijatým položkám nového postupu se shodným prefixem), konečná posloupnost, odlišný požadavek a limit počtu síťových volání. Vše pouze mockované. Předchozích 322 regresních testů 0.3.34 už prošlo; v této úpravě běžely čtyři nové cílené testy, ne další skutečný test účtu.
- Čeká na Michalův skutečný srovnávací výstup. Zatím nedělat závěr, zda je původní výsledek chybný; P2b nepřijímat a P3 nezahajovat.

## Připraveno k diagnostickému testu: 0.3.34-dev – příčina neúplné náhodné fronty

- Skutečný test 0.3.33 skončil hláškou „Seznam není úplný“. Nový log potvrzuje rychlý první blok (0,644 s), souběžné audio (připraveno za 4,461 s, výstup 0,171 s) a řadu úspěšných dalších stránek. Poslední požadavek `api.shuffle_page` dostal HTTP 200 a následoval RuntimeError. Nejde o doložený timeout/503. Podezření na vlastní ochranu proti opakovanému continuation tokenu, ale starý log obsahuje jen typ výjimky, nikoli její důvod.
- Michal výslovně připouští návrat k pomalejšímu spolehlivému načtení náhodné fronty, pokud tato cesta nebude spolehlivá. Nejdříve ověřit chybu. P3 ani další funkce nyní nezahajovat; rychlé prohlížení Oblíbených je oddělené a nemusí se vracet spolu se Shuffle.
- V 0.3.34 se nemění tok požadavků, pokračovací parametry, limity ani reakce na chyby. Debug přidává `shuffle.page` / `shuffle.page_error`: pořadí stránky, počet řádků, dosavadní a vrácený součet, cíl, počet nových jedinečných videoId, počet dříve viděných a vnitřně duplicitních řádků, shoda posloupnosti videoId s předchozím blokem, opakování pokračování a stránka jeho prvního výskytu. Rozliší `repeated_continuation`, `unexpected_initial_requests` a fázi transport/parsování/kontrola.
- Nevypisují se samotné videoId, tokeny, response body, hlavičky ani volný text síťových výjimek. Srovnání bloků je podle pořadí videoId, nikoli důkaz totožnosti celých odpovědí. Bez --debug nevznikají nové diagnostické řádky. Již dosažený původní konečný limit dál končí úspěšně i při přítomnosti opakovaného tokenu.
- Kontroly: **322 offline testů**, tři nové diagnostické testy (opakovaný token s opakovanými i novými skladbami, transport proti parsování, dosažení cíle, vypnutý trace a redakce tajných dat). Dřívější regresní testy pořadí, prefixu, Stop/Repeat a zneplatnění nadále procházejí. QML/UI se nemění.
- Skutečný test: spustit `./run-gui.sh --debug`, zopakovat stejnou akci a dodat log i při opakované hlášce. Teprve z bezpečného důvodu/statistik rozhodnout o opravě ukončení nebo návratu této části k původnímu načítání. Samotný opakovaný token zatím neprohlašovat za korektní konec ani tiše přidávat znovu bloky.

## Připraveno k uživatelskému testu: 0.3.33-dev – rychlý start náhodné fronty (P2b)

- Michal skutečně ověřil souběh přípravy audia a doplňování Oblíbených v P2a: hudba začala přibližně dvě sekundy před koncem načítání. Diagnostický log z 2026-10-27 potvrzuje první stránku 0,787 s, celé načítání přibližně 10,76 s; audio od zařazení 6,16 s, z toho příprava k volbě formátu 4,55 s, připojení k CDN/počátek přenosu 0,60 s, samotný přenos 0,59 s, dokončení 0,25 s a výstup 0,17 s. Žádné čekání na audio worker v tomto pokusu. Optimalizace yt-dlp odložena, nyní pokračovat v blocích seznamů/front.
- Nový `WatchPages` používá původní parser instalovaného ytmusicapi a první `get_watch_playlist(limit=0)`, který načte jen úvodní serverový blok. Uchová přesný request body a continuation parametry a každou další stránku získá přes stejný endpoint `next`; nesestavuje nové zamíchání pro každý blok a nepoužívá lokální náhodné řazení.
- **Přehrát náhodně pro playlist, album, Oblíbené a interpreta** začne připravovat audio po prvním přehratelném bloku, další bloky připojuje na pozadí do stejné fronty. Playlist/album/LL používají shuffle params, interpret svůj vrácený shuffleId bez přidání dalšího shuffle parametru, stejně jako dosud. Nepřepisuje se sdílený API klient/session.
- Počet načítaných řádků zůstává omezen původním cílem: playlist/album/LL nejméně max(25, počet zdrojových skladeb), interpret MIX_LIMIT. Celý poslední serverový blok se zachová i s přesahy/duplicitami. Zvláště LL/interpret s radio-style tokeny nesmějí tiše vytvořit nekonečné rádio. Chybějící pokračování končí dříve, opakovaný token/chybné schéma jsou chybou.
- Sdílené řešení konečné fronty zachovává audio/pozici/rating/pauzu/Repeat, ruční výskyty a skutečné pořadí YTM. EOS na dočasném konci počká, Stop zruší automatické navázání. Nový zdroj ignoruje pozdní staré stránky; výsledek pozadí se po dobu foreground busy odloží, aby nezneplatnil marker nové uživatelské akce. Chyba označí prefix jako neúplný. Opětovné Zamíchat existující frontu je do dokončení/po chybě vypnuté, aby se nemíchal jen prefix.
- Cover a původní kolekce se nemění. Výskyty napříč stránkami mapují videoId na ještě nepoužitý zdrojový index; nadpočetné/neznámé výskyty zůstávají bez vymyšleného indexu. Mix/refill B1 a A2 přemíchání hotové fronty se touto etapou nezrychlují.
- Dostupnost akcí během načítání původní kolekce zatím zůstává původní: například menu Náhodně/Mix v Oblíbených až po dokončení jejich seznamu. P2b zkracuje čekání po následném spuštění akce, nikoli všechny dřívější kroky; P3 rozšíří stránkování prohlížení dalších kolekcí samostatně. Příprava audia nadále může trvat několik sekund.
- Kontroly: **319 offline testů** (19 nových): skutečný první watch parser a přesné continuation body/tokeny pro PL/OLAK/LL/artist, konečný limit bez ořezání výskytů, prázdné/chybné/opakované pokračování; asynchronní první blok, všechny zdroje, 3000 řádků, původy/cover, ruční výskyty, pauza/Stop/EOS/Repeat, chyba, výměna zdroje i nové Shuffle během starého, odložený výsledek při busy. Starší testovací mocky/čekané limity upraveny pro první stránku. QML 900×600/1280×800 u všech čtyř zdrojů: Fronta po prvním bloku, indikace doplňování/čekání, cover, dostupný Stop a dokončení bez rozjezdu po Stop; bez QML chyb. API/audio/obrázky pouze mockované.
- Čeká na skutečný test: po spuštění Náhodně se Fronta objeví po prvním bloku, počet dále roste; hudba může hrát během doplňování. U malé kolekce může být vše už v první odpovědi. Ověřit zejména velké Oblíbené/playlist; přesné zrychlení proti YTM nelze předem slíbit.

## Připraveno k uživatelskému testu: 0.3.32-dev – přehrávání z prvního bloku Oblíbených (P2a)

- Po výraznější indikaci Michal rozlišil, že v P1 skutečně nešlo přehrát skladbu před dokončením seznamu. Povolený další podkrok: normální spuštění z načtené části a pokračující rozšiřování téže fronty. Rychlý start Shuffle je další samostatná etapa.
- Viditelné skladby během doplňování lze spustit dvojklikem nebo jedním výběrem a Enterem. Ostatní kontextové/hromadné akce, Mix/Shuffle a řazení neúplného seznamu zatím zůstávají vypnuté. Načítací panel vysvětluje dostupné přehrávání.
- Nová normální fronta se sváže s konkrétní běžící obnovou Oblíbených a svým queue objektem. Každá další stránka připojí všechny přehratelné výskyty v pořadí YTM; bez resetu fronty, audia, pozice, ratingu, pauzy či Repeat. Zachovají se vložené ruční objekty a serverové duplicity. Přednačítání se přesměruje, pokud přibude nový bezprostřední nástupce.
- Při přirozeném konci dosud načtené části přehrávač počká a po doplnění automaticky naváže. Repeat All se během načítání nevrací na falešný konec prefixu; Repeat One dál opakuje skladbu. Stop zruší automatické navázání, fronta se může dál doplňovat. Chyba další stránky čekání ukončí a Frontu označí jako neúplnou. Nová fronta ani obnova zdroje nesmí dostat pozdní položky staré obnovy.
- Fronta ukazuje „Načítám další skladby…“, případně „Čekám na další skladby…“ či „Seznam není úplný“. Stop je dostupný i při čekání v idle. Časování HTTP/audio ani síťové parametry se touto etapou nemění.
- Cover má průběžně doplňovaný snapshot původních Oblíbených. Po dokončení se A–Z/Z–A aplikuje na celý prohlížený seznam a přepočítají se přesné původní indexy; již spuštěná fronta ponechá pořadí YTM. Výběr z dočasně neřazeného seznamu se při dokončení vyčistí.
- Kontroly: **300 offline testů**, 16 nových proti P1 a upravené očekávání dostupnosti přehrávání z prvního bloku. Zahrnují 3000 položek, duplicity/ruční vložení, zachování objektu/pozice/prefetch, EOS, pauzu, Stop před i během čekání, nový zdroj, obnovu, chybu, Repeat One/All, prázdné stránky, cover/řazení a Enter. QML 900×600/1280×800: skutečný dvojklik při pozdržené druhé stránce, deaktivované neúplné akce, cover, Fronta/čekání/Stop, dokončení bez automatického rozjezdu po Stop; bez QML chyb. API/audio a obrázky mockované.
- Čeká na skutečný test: spustit viditelnou skladbu ještě při kolečku, sledovat doplnění Fronty a běžné pokračování. Simulovaný konec bloku a tisíce položek ověřuje Klára, Michal nemusí poslouchat celý seznam. Pro Shuffle se zatím nadále čeká na celé načtení; P2b bude řešit jeho vlastní pokračovací endpoint.

## Připraveno k uživatelskému testu: 0.3.31-dev – zřetelný stav načítání

- Michal potvrdil extrémně rychlé otevření Oblíbených v P1. Z původního nenápadného textu ale nedokázal určit, kdy skončilo načítání celého seznamu; okamžik možnosti přehrát skladbu proto zůstává skutečným testem nerozlišený.
- Nad seznamem je výrazný lokální stavový panel s malým indikátorem a textem „Načítám další skladby…“. Po úspěšném dokončení ukáže „Vše načteno · X skladeb“ na čtyři sekundy; při chybě zůstane vysvětlení neúplného seznamu.
- Panel nezachytává vstup a nemění busy ani backend. Navigace a ovládání již hrající hudby zůstávají dostupné během načítání dalších stránek. Akce nad neúplnými Oblíbenými a jejich řazení jsou stále vypnuté podle P1; rychlý start z prvního bloku přijde samostatně.
- QML 900×600/1280×800: indikátor/text během pozdržené druhé stránky, skutečné spuštění Stop a přechod do Fronty během načítání, potvrzení dokončení a automatické skrytí po čtyřech sekundách, chybový stav bez globálního busy. Bez QML chyb; API/audio pouze mockované. Backend zůstává ve stavu ověřeném 284 offline testy P1.
- Čeká na skutečné ověření zřetelnosti indikace.

## Připraveno k uživatelskému testu: 0.3.30-dev – postupné načítání Oblíbené hudby (P1)

- Michal potvrdil obě úpravy 0.3.29: návrat k interpretovi i Shuffle/Mix Oblíbených. Následně hlásil cca 30 s při načtení Oblíbených i vytvoření náhodné fronty; web přibližně 3 s. Měření příčiny dosud není kompletní, ale kód čekal na celé seznamy přes více HTTP stránek.
- Dohodnut společný směr pro dlouhé kolekce/fronty, implementovaný po testovatelných etapách. P1 mění pouze prohlížení Oblíbených; náhodné přehrávání, playlisty a interpret zatím ponechány beze změny.
- Nový adaptér `paging.PlaylistPages` získá první playlist shelf přes původní parser ytmusicapi s limit=0 na mělké kopii klienta. Sdílený klient ani session se nepřepisují. Další stránky čte po jedné přes přesný continuation token a původní parser; běžné playlistové shelfy, nikoli univerzální adaptér pro alba/interprety/watch. Navazuje na interní formát ytmusicapi 1.12.3; změny schématu musí skončit chybou, nikoli tichým označením neúplného seznamu za úplný.
- Oblíbené čtou LM stejně jako původní `get_liked_songs`, ověřují auth a nově pokračují do konce bez limitu 2000. První stránka se zobrazí ihned, další se připojují přes rowsInserted na stávajícím API workeru; mezi stránkami se uvolní UI a mohou se zařadit jiné úlohy. Po první stránce už není globální busy. Pozdní odpověď předchozí obnovy/ukončení se ignoruje; background nemění cizí detail, audio, frontu ani busy jiné uživatelské úlohy.
- Do dokončení jsou akce nad Oblíbenými (včetně přehrávání/výběru) vypnuté a stav vysvětlen v počtu položek. Při chybě zůstane viditelný neúplný seznam s výzvou k novému otevření; akce zůstanou vypnuté. A–Z/Z–A se použije až nad úplným seznamem. Rychlý start přehrávání a průběžná fronta jsou další etapa, nikoli tvrzení o této verzi.
- Kontroly: **284 offline testů**, z toho 13 nových pro skutečné tokeny/parsery i veřejnou metodu instalované knihovny, jednu HTTP stránku na krok, prázdné/duplicitní výsledky, opakovaný token, chyby, 3001 položek, dokončení/řazení, zneplatnění a souběh s busy/audio. QML 900×600/1280×800: první blok viditelný před koncem, menu neaktivní do dokončení, přechod na jinou stránku během načítání a dostupnost menu po konci; bez QML chyb. API/audio jen mockované.
- Čeká na skutečný test P1: zda se první blok Oblíbených objeví rychleji, zbytek doroste a po dokončení se aktivují akce/řazení. Přesný čas není slíben, závisí také na síti a YTM.

## Připraveno k uživatelskému testu: 0.3.29-dev – návrat k interpretovi a Oblíbená hudba

- Michal potvrdil přechod Shuffle do Fronty a návrat coverem u alba/playlistu i opakované doplňování všech testovaných mixů. B3 tak prošlo skutečným testem. U interpreta odhalil chybějící návrat po Shuffle a v Oblíbené hudbě chybějící akce.
- Náhodná fronta interpreta nyní uchovává původní detail včetně karty, historie a navigačního kontextu. Cover obnoví interpreta bez restartu audia, včetně přechodu na další skladbu. Generované skladby nemají v původní diskografii vymyšlené indexy. Mix zůstává generovanou Frontou.
- Oblíbená hudba má v hlavičce menu ⋮ → Přehrát náhodně / Spustit mix. Shuffle používá skutečný YTM playlist LL a sdílený helper; cover obnovuje oblíbené v původním řazení, včetně mapování dostupných výskytů. Mix používá RDAMPLLL + radio=True, filtruje nepoužitelné/duplicitní výsledky a pokračuje přes B1. Prázdný seznam akce zneaktivní. Žádné zápisy do knihovny.
- Chyba/opožděný výsledek po Stop či změně fronty nenahrazuje frontu ani nemění navigaci/Repeat. Nová fronta resetuje Repeat až při úspěchu.
- Kontroly: **271 offline testů** (šest nových; starší očekávání coveru interpreta upraveno pro nový požadavek). QML 900×600/1280×800: akce skutečných položek menu Oblíbené hudby, přechody do Fronty, cover a obnova karty alba interpreta; bez QML chyb. API/audio pouze mockované. Čeká na skutečný test 0.3.29, zejména odpověď YTM pro mix Oblíbené hudby.

## Připraveno k uživatelskému testu: 0.3.28-dev – přepínač debug a navigace Shuffle

- Uživatel uvádí, že se pomalost aktuálně neprojevuje, a požádal zachovat diagnostiku jako volitelnou. Příčina dřívějších timeoutů/503 zůstává nepotvrzená; nepovažovat stav za opravený síťovým zásahem.
- Podrobné JSON logování je default vypnuté. `./run-gui.sh --debug` zapne `FELISMUSIC_DIAGNOSTICS=1`, spotřebuje náš argument před konstrukcí QGuiApplication a ostatní Qt argumenty ponechá. Nadále lze zapnout env proměnnou; explicitní přepínač přebije env hodnotu 0. Bez debug se používá původní chování hlášení chyb, beze změny timeoutů/retries.
- Uživatel nahlásil, že **Přehrát náhodně u alba/playlistu** ponechává otevřenou kolekci, zatímco interpret přepíná do Fronty. Po úspěšném Shuffle se nyní emituje samostatný signál, který otevře Frontu a ukáže aktuální řádek. Nejprve se zachytí původní kontext; cover dál vrací skutečnou kolekci, audio ani pořadí se přechodem nemění. Chyby a zneplatněné odpovědi nepřepínají stránku.
- Kontroly: **265 offline testů**, tři nové pro default vypnuto, `--debug`/prioritu vůči env a zachování Qt argumentů/env opt-in. Dřívější diagnostické testy explicitně zapínají diagnostiku; Shuffle testy ověřují signál pouze po úspěchu.
- QML při 1280×800/900×600 v normálním i debug režimu: skutečné menu Shuffle alba/playlistu přepne do Fronty, zdrojový kontext má původní stránku a cover obnoví kolekci. Normální běh bez diagnostických JSON řádků, `--debug` s nimi; bez QML chyb.
- Čeká na Michalův skutečný test; dřívější B3 stále neuzavírat jako přijatý.

## Připraveno k diagnostickému testu: 0.3.27-dev – pomalé načítání

- B3 zatím není uživatelsky přijaté. Uživatel hlásí regresi rychlosti po hibernaci; restart počítače nepomohl a webové YTM je podle něj normální. Log skutečně obsahuje opakované 20s read timeouty na rr5---sn-2oi5h5-5j.googlevideo.com a následně HTTP 503 při přednačítání konkrétní skladby. Také načtení playlistu dlouho drželo globální busy; uživatel upřesnil, že okno nezamrzlo, pouze běželo kolečko a ostatní ovládání nebylo dostupné.
- Nepřihlášený samostatný yt-dlp test metadat trval 4,382 s. Samostatné stažení formátu 140 celkem 14,570 s, povinné čekání oznámené yt-dlp 4 s, 3,04 MiB přeneseno za cca 5 s. Bez 429 v těchto výstupech. Tyto testy nejsou totožné s přihlášenou cestou GUI; příčina ani rate limit nejsou prokázané.
- `diagnostics.py` zavádí serializované bezpečné JSON řádky `[FelisMusic diag]`: relativní čas, job/task, queued/start/end/error, zvlášť audio.play a audio.prefetch a API operace. Měří čekání na executor i skutečnou dobu práce; současně umožní vidět, zda nové audio čeká za přednačítáním.
- Existující request metoda session ytmusicapi se obaluje až po konstrukci klienta, včetně samostatného klienta knihovního menu. Ponechá její původní argumenty, spojení a timeout (v této verzi knihovny default 30 s). Loguje host, bezpečný název endpointu, HTTP status nebo třídu chyby a délku. Počáteční síťové kroky uvnitř konstruktoru jsou zatím zahrnuté jen v celkovém času úlohy initialize/probe.
- GUI předává volitelný diagnostický objekt do `get_local_audio_source`; ne-GUI volání bez něj zůstávají původní. Bez změn audio formátu, cookies/hlaviček, timeoutů či retries. Logger rozpoznává známé metadata/JS/site-wait události a předává pouze bezpečné kategorie warning/error s HTTP stavem/timeoutem. Původní libovolné zprávy se netisknou. Audio urlopen obal zachytí CDN hostname a stav i při selhání před prvními daty; celé podepsané URL se nelogují.
- Progress je omezený na první/poslední zprávu a interval 5 s; rozlišuje první data, přenos, postprocessing, soubor/cache a start GStreameru. Čas do HTTP headers není čas celého přenosu; čas transfer_s nezahrnuje interval před prvním progress callbackem. Jde o diagnostiku, nikoli opravu síťového chování nebo novou možnost zrušit busy operaci.
- Kontroly: **262 offline testů** (253 dosavadních + 9 diagnostických), zpoždění/cancel executoru, vypnutí, zachování timeoutů/argumentů/výjimek, redakce cookies/auth/query/těl a podepsaných URL, bezpečný záznam 503/timeoutu/CDN před daty, logger fáze/čekání, zavřená logovací roura a reálná mock cesta play/prefetch/cache. QML při 1280×800 a 900×600: načtení detailu, skutečný dvojklik, přednačtení, Stop/Play z cache; bez QML chyb.
- Spuštění: `cd ~/src/FelisMusic && ./run-gui.sh 2>&1 | tee /tmp/felismusic-diagnostic.log`. Diagnostika je default zapnutá; vypnutí `FELISMUSIC_DIAGNOSTICS=0 ./run-gui.sh`. **Čeká na skutečný pomalý případ a log**, teprve podle něj zvolit opravu. Žádné aktualizace závislostí, obnovení přihlášení ani změny serverů se neprováděly.

## Připraveno k uživatelskému testu: 0.3.26-dev – B3 Mix alba/playlistu

- **⋮ v hlavičce otevřeného alba či playlistu → Spustit mix** posílá `get_watch_playlist(playlistId="RDAMPL" + source_id, limit=MIX_LIMIT, radio=True)`. Zdrojem je skutečné playlistId nebo album audioPlaylistId, nikdy první video ani album browseId. Odstraní se prefix VL a existující RDAMPL se nepřidává podruhé.
- Odpověď filtruje převzaté `usable_tracks` a `unique_new_radio_tracks`, respektuje testovací omezení bloku. Vytvoří novou radio_active Frontu, která průběžně pokračuje přes B1. Původní uložená kolekce zůstává beze změny; origin výsledků je playing / stránka 5 a cover vrací Frontu. Repeat se resetuje až po úspěchu, staré audio se pak zastaví před spuštěním nové skladby.
- Prázdná kolekce, chybějící ID a session smazaný playlist mají akci neaktivní; uploady, interpreti či podcasty tuto kolekční položku nenabízejí. Stávající album/playlist Shuffle i samostatná menu interpreta a skladby zůstávají zachované.
- Při chybě/žádných použitelných výsledcích se staré přehrávání nemění. Generace/identita obsahu fronty a kind/source ID detailu chrání proti zastaralé odpovědi i chybě. Nový kolekční Mix už při zadání zneplatní předchozí B1 refill. Společná instalace generované fronty je sdílená s akcemi interpreta a pokrytá jejich regresními testy.
- Kontroly: **253 offline testů**, z toho 12 nových v `tests/test_collection_radio.py`: přesná ID/parametry alba a playlistu, prefixy, samostatný zdroj oproti první skladbě, průběžné doplnění a EOS, filtry/testovací limit, neaktivní zdroje, audio/Repeat/chyby, zastaralé výsledky, přednost před starým refillem, původní obsah a cover. API/audio testovací, bez skutečného účtu.
- QML při 1280×800 a 900×600: skutečné otevření ⋮ a spuštění Mixu pro album i playlist, souběžně dostupná akce Náhodně, přesné požadavky RDAMPL, Fronta a cover, reset Repeat, nezměněný zdrojový seznam, další blok bez restartu audia a EOS na jeho první položku, neaktivní album bez ID a prázdný playlist. Bez QML chyb.
- **Čeká na Michalův skutečný test a přijetí.** Samotné otevírání existujících „Mixů pro vás“ touto změnou není upravené.

## Přijato uživatelem: 0.3.25-dev – B2 akce interpreta

- `get_artist` uchovává browseId a skutečná radioId/shuffleId v metadatech detailu, včetně přepínání karet a návratu z alba. **⋮ v hlavičce interpreta → Spustit mix / Přehrát náhodně** funguje na Skladbách, Albech i Singlech/EP. Bez dalších tlačítek, nezávislé povolení podle přítomnosti každého ID, menu i na prázdné katalogové části.
- Vlastní požadavek používá přímo CLI `artist_action_queue`: `get_watch_playlist(playlistId=radioId nebo shuffleId, limit=MIX_LIMIT)`, bez záměny za song seed či běžný playlistový shuffle přepínač. Mix filtruje duplicity a pokračuje pomocí B1; Shuffle zachovává vrácené použitelné pořadí/výskyty a je konečný.
- Výsledkem je nová Fronta se zdrojem playing a kontextem stránky 5. Cover míří do skutečné generované fronty, nikoli na katalog interpreta, který nemusí obsahovat všechny výsledky. Nová akce resetuje Repeat na off a zastaví staré audio až po úspěšném načtení před přípravou nové skladby.
- Chyba/žádné výsledky ponechá původní audio/frontu a Repeat. Generace přehrávání, obsah fronty a ID otevřeného interpreta chrání proti starému výsledku; Stop/Next/nová skladba, vložení do fronty a opuštění interpreta ho zneplatní. Akce už od zadání zneplatní staré doplňování B1, aby nepřepsalo novou uživatelskou volbu.
- Kontroly: **241 offline testů**, z toho 13 nových v `tests/test_artist_playback.py`: přímá správná ID/parametry, průběžné doplnění a EOS rádia, konečný Shuffle a prefetch, filtry/duplicity, karty a návrat, prázdný katalog a chybějící ID, čekání/chyba/Repeat, rušení a souběh se starým refillem, cover.
- QML při 1280×800 a 900×600: skutečné menu na všech třech kartách, včetně prázdných Singlů/EP; aktivace obou akcí, správná ID požadavků, Fronta a cover, reset Repeat, doplnění rádia a EOS do nového bloku, další skladba Shuffle a nezávisle neaktivní chybějící ID. Vizuálně zkontrolované menu; bez QML chyb, účet i audio testovací.
- **Michal 2026-10-26 potvrdil funkčnost a přijetí Mixu i Náhodně interpreta; commit `eb531ef`.** Při opakovaném spuštění pozoroval totožné fronty a křížově ověřil stejné chování na webovém YTM. Přesná příčina ani interval změny nejsou doložené; nevymýšlet dobu obnovy a nepovažovat pozorovanou shodu za chybu FelisMusic. Samostatné skutečné ověření dalších bloků interpreta z této zprávy nevyvozujeme; návaznost na B1 je ověřená automaticky/QML. B3 navazuje jako samostatná etapa.

## Přijato uživatelem: 0.3.24-dev – B1 průběžné doplňování rádia

- GUI poll volá `_maybe_refill_radio` pro aktivní/pauzovaný mix při nejvýše pěti budoucích skladbách, nebo při přirozeném konci čekajícím na další blok. Převzaté `core.refill_radio_queue` pracuje na snapshotu fronty mimo Qt vlákno; zachovává seed poslední skladbou, filtr dostupnosti/duplicit, testovací omezení bloku a 30sekundový odklad po chybě či bez nových výsledků.
- Nanejvýš jeden refill současně. Používá stejný jednovláknový API executor jako ostatní účetní požadavky, takže nedochází ke konkurenčnímu používání klienta. Nezapíná globální busy a jeho dokončení nezruší busy případné uživatelské operace. Přesun ve Frontě, pauza a transport mohou pokračovat.
- Na UI vlákně připojí pouze nové skladby do stejné fronty a modelu přes rowsInserted, bez resetu listu a falešné změny aktuální skladby. Zachová audio/čas/hodnocení/hlasitost/Repeat/pauzu i index a origin aktuálního výskytu. Nové položky mají zdroj playing / stránku Fronta; případný nový bezprostřední nástupce se přednačte.
- Identita fronty, její skladby a revize Stop/nového požadavku chrání před opožděnou odpovědí. Běžný Next/Previous nebo výběr jiné skladby v téže frontě blok nezneplatní. Nové přehrávání/Mix/Shuffle, ruční editace obsahu, Stop a shutdown ho zneplatní; nový uživatelský Mix/Shuffle má přednost už od svého zadání.
- Když poslední skladba přirozeně dohraje před příchodem odpovědi, GUI čeká v idle se stavovou zprávou a po nových doporučeních přejde na skutečného nového nástupce. Chyba nemá modální dialog; další pokus po nejméně 30 s. Stop je při tomto čekání dostupný a zruší pozdější automatické spuštění. Při obyčejném Stop se na pozadí další bloky nenačítají.
- Kontroly: **228 offline testů**, z toho 16 nových v `tests/test_radio_refill.py`: hranice/single-flight, dostupnost a duplicity, několik bloků, seed, ruční kopie, běžné Next, pauza/Repeat, prefetch/EOS, čekání a Stop, omezené opakování chyb, nový zdroj/Mix/Shuffle, editace, serializace API a zachování busy, testovací limit. U staršího testu přesunu se před porovnáním ratingu vyčká dokončení jeho původního asynchronního načítání; odstraněna závislost na pořadí callbacků.
- QML při 1280×800 a 900×600: spuštění přes skutečné menu skladby, doplnění při pollu bez restartu audia/změny scrollu, počet a index Fronty, pauza během požadavku, aktivní Stop při čekání, ignorování pozdní odpovědi a obnovené pokračování do dalšího bloku. Bez QML chyb. API/audio jsou testovací, bez přístupu k reálnému účtu.
- **Michal 2026-10-26 potvrdil skutečné doplňování a přijetí B1; commit `eac3b3d`.** V GUI i logu ověřil dva navazující bloky: ze 148 vrácených skladeb přibylo nejprve 43 (celkem 186), následně 90 (celkem 276). Log potvrzuje také probíhající přednačítání. Pauza, Stop a chybové scénáře jsou automaticky/QML ověřené; z této zprávy se jim nepřisuzuje samostatný skutečný uživatelský test. Mix interpreta a playlistu/alba jsou další samostatné kroky a budou v menu ⋮, bez nových samostatných tlačítek.

## Přijato uživatelem: 0.3.23-dev – A2 zamíchání existující fronty

- **Fronta → Zamíchat** používá společný CLI helper `get_youtube_shuffle_tracks` a current-first postup CLI `apply_youtube_shuffle`, adaptovaný na uchování objektů GUI. Normálně spuštěné album/playlist nyní uchovává zdrojové playlistId/audioPlaylistId; také A1 frontu lze znovu zamíchat.
- Zachová se tentýž queue/current objekt, audio, čas, pauza/Stop, hlasitost, hodnocení, Repeat a origin kontext. Aktuální výskyt se přesune na index 0; nepředstírá se nová skladba a nespouští se znovu audio ani dotaz na hodnocení. UI ukáže aktuální první řádek. Původní kolekce má nadále svoje řazení.
- Odpověď YTM řadí existující kolekční výskyty, jeden přesný objekt na jeden odpovídající řádek. Nevrácené položky se neztratí; připojí se za vrácené. Cizí/nepoužitelné výsledky a přebytečné duplicity nevytvářejí nové výskyty. Ručně vložené objekty mají `_guiManualEnqueue`, lokálně se promíchají a vloží do náhodných míst mezi kolekční část; vlastní původy a přesné identity zůstanou zachované. I dříve hrané skladby zůstávají v zamíchané kolekci, jako v CLI.
- Prefetch se zneplatní a přesměruje na skutečného nového nástupce. Náhodnou frontu nepřepíše následné přesunutí skladby v uloženém playlistu; odstranění známého přesného výskytu se dál synchronizuje. Z A1 watch odpovědi se nadále nevymýšlejí occurrence bindings.
- Opožděná odpověď i chyba se ignorují po Stop/Next/novém přehrávání nebo zásahu do fronty. Pouhé procházení, pauza, seek či změna Repeat zamíchání neruší. Chyba ponechá starou frontu/audio. Rádio, neznámý/kurátorovaný zdroj, smazaný playlist, přechod mezi skladbami a právě odstraňovaný aktuální výskyt akci nepovolí.
- Automatické kontroly: **212 offline testů**, z toho 15 nových v `tests/test_queue_shuffle.py`; přesné duplicity v různých místech YTM pořadí, ruční vložení stejného videoId, neúplná odpověď, opětovné zamíchání, aktivní/pauzované/zastavené audio, origin, Repeat, prefetch/cancel, zastaralé výsledky, pořadí a odebrání v playlistu. Bez účtu a fyzického audio zařízení.
- QML kontrola skutečným klikáním při 1280×800/900×600: tlačítko, index 1/N, nepřerušené přehrávání a čas, pauza/Stop, Repeat, album i playlist, cover do původního pořadí, EOS do nového nástupce a neaktivní nepodporovaný zdroj. Bez QML chyb.
- Po skutečném testu 0.3.22 uživatel požádal zahrnout do míchání také ručně vložené skladby. Oprava 0.3.23 zachovává YTM pořadí kolekční části, ale náhodně promíchá ruční výskyty a rozmístí je mezi ostatní. Testy zahrnují normální/již zamíchanou a playing/paused/stopped frontu, vložení jako další i na konec a právě hrající ruční výskyt.
- QML opravy 0.3.23: skutečný stisk Zamíchat pro normální i již zamíchanou, hrající i zastavenou frontu při 1280×800/900×600. Ověřené nové pozice obou ručních položek, nezměněná identita/current audio a přechod po EOS na ručního nového nástupce. Testovací náhoda má určený výsledek, bez QML chyb.
- **Michal 2026-10-26 potvrdil po několika ručních testech funkčnost a přijetí finální opravy; commit `869838b`.** Automatické doplňování rádia zatím není součástí této etapy.

## Přijato uživatelem: 0.3.21-dev – Repeat pro aktuální frontu

- Nová fronta z prohlíženého seznamu (včetně opětovného spuštění stejné kolekce), náhodné spuštění kolekce, nové Rádio/Mix a první vložení do prázdné fronty nastaví Repeat na Vypnuto. Reset probíhá až při úspěšném vytvoření fronty; chyba nebo zneplatněná odpověď zachová starý stav.
- Pohyb a výběr přímo ve Frontě, Pause/Play, Stop/Play, Next/Previous, procházení, cover a přidávání do existující fronty Repeat zachovávají. Budoucí A2 zamíchání téže fronty ho rovněž zachová.
- Automatické kontroly: 197 offline testů; aktualizované původní scénáře zapínají Repeat po spuštění kolekce. Nové kontroly pokrývají všechny prohlížecí zdroje, opětovné spuštění stejné kolekce, výběr ve Frontě, pauzu/Stop a návrat, procházení/cover, neplatný výběr a první vložení. Stávající testy Shuffle/Rádia navíc ověřují reset až po úspěchu a zachování při chybě.
- QML ověřené skutečným klikáním při 1280×800 a 900×600 pro oba režimy: viditelný reset tlačítka po novém albu/Shuffle, zachování při návratu přes cover, výběru ve Frontě, pauze, Stop/Play a Next/Previous. Bez QML chyb; API i audio jsou testovací.
- Michal potvrdil skutečný test a přijetí 2026-10-26: Repeat funguje podle domluvy. Uloženo v commitu `6272381`.

## Přijato uživatelem: 0.3.20-dev – A1 Shuffle kolekce

- Menu ⋮ otevřeného playlistu/alba obsahuje **Přehrát náhodně**. Používá převzaté `get_youtube_shuffle_tracks`: `get_watch_playlist(playlistId=…, shuffle=True)`, limit nejméně 25 nebo počet načtených skladeb. U alba se uchovává skutečné `audioPlaylistId`, nikoli jeho browseId.
- Fronta přebírá přesné pořadí použitelné odpovědi YTM, včetně opakovaných videoId; nejde o místní náhodné řazení. Přepnutí, Repeat a prefetch používají tutéž frontu. Uložené pořadí playlistu se nezapisuje ani nemění.
- Návrat přes cover zachová původní kolekci a navigační kontext. Vazba na řádek je podle dostupných výskytů; položka odpovědi mimo původně načtený seznam má index −1. Bez potvrzených occurrence ID se nevyrábějí `_guiPlaylistBinding`: náhodná fronta se neprohlašuje za přesné původní výskyty uloženého playlistu.
- U prázdné kolekce, nepodporovaného `RDCLAK…` či alba bez audioPlaylistId je akce neaktivní; u uploadů a interpreta se nezobrazuje. Stávající akce přidání kolekce do playlistu zůstává dostupná.
- Požadavek běží mimo UI vlákno. Původní audio/fronta zůstávají do úspěšné odpovědi; poté se staré audio zastaví před přípravou nového. Chyba nezničí starou frontu. Stop, změna přehrávání/fronty či opuštění detailu během dotazu zneplatní opožděný výsledek i chybu.
- Kontroly: **192 offline testů**, z toho 10 nových v `tests/test_shuffle.py`; skutečné QML kliknutí na menu, neaktivní nepodporovaná akce, návrat přes cover a pokračování podle fronty v 1280×800 a 900×600. Testy používají falešné API/audio, bez skutečného YTM účtu.
- **Michal potvrdil skutečný test a přijetí; commit `2c51536`.** Ověřeno album/playlist, Repeat, přechody tam/zpět a návrat přes cover. Uživatel chce zachovat rozdíl mezi původním řazením kolekce a skutečnou náhodně uspořádanou Frontou. Zamíchání už běžící fronty při zachování aktuální skladby (A2), interpret a doplňování rádia nejsou součástí tohoto podkroku.

## Aktuální souhrn po auditu 2026-10-26

- Přijatá verze **0.3.19-dev**, commit **`99dcad6`**. Správa playlistů **7a–7d hotová**; multivýběr a synchronizace změn playlistu do fronty rovněž přijaté. Poslední funkční etapa prošla 182 offline testy, QML kontrolami a skutečnými uživatelskými testy.
- [PLAN.md](PLAN.md) je přepsaný na aktuální stav, zbavený rozporů mezi historickými mezistavy. Níže zůstává podrobná historie přijatých etap. Porovnání původní reference `tmp/felismusic.py`, převzatého jádra a GUI je v [CLI-GUI.md](CLI-GUI.md).
- Přeskočené části: Shuffle 1b; kontextové/kolekční akce a samostatná editace fronty 3a–3c; metadata a přímé navigační vazby 4b/4c; doplňování rádia a artist/collection mixy 5b/5c; zbývající knihovní změny/odběry/odkazy 6a–6c. Samotný bod 7 je hotový; hromadné odebrání a přetahování jsou rozšíření.
- Oproti CLI GUI nezapojuje YTM Shuffle (včetně interpreta), průběžné rádio, rádio interpreta, resume session, interaktivní login a Cast. Relevantní převzaté definice byly při auditu ověřené proti původní CLI a shodují se v AST. Playlist management a multivýběr naopak jdou nad rámec CLI. MPRIS je nová integrace, nikoli hotový mechanismus CLI.
- Nejbližší návrh: Shuffle, potom s vysokou prioritou průběžné Rádio/Mix a akce interpreta/kolekcí. Následně uzavřít zbytek 3/4/6 a pokračovat 8 Session/login, 9 MPRIS, 10 Cast a 11 vydání. Zachovat lokální startup a ruční Cast discovery.
- Při tomto auditu se upravovala pouze dokumentace; nové programování, API zápisy ani nové skutečné testy zařízení se neprováděly.

## Uzavřený a otestovaný základ

Otestovaný základ **0.3.3.3-dev** je uložený v prvním commitu `f62ec06` na větvi `main`. Základ a následující opravy uživatel proklikal a přijal jako funkční výchozí bod pro další funkce.

- Knihovna, hledání YT Music / Knihovna / Nahrané, typové filtry a odstranění nepoužitelných výsledků.
- Lokální přehrávání přes GStreamer, předchozí/další skladba, automatický přechod, seek, hlasitost, mute a hodnocení.
- Autoscroll při změně skladby; během téže skladby lze seznam volně procházet.
- Kategorie Knihovny se při zúžení okna zalamují a délky skladeb zůstávají viditelné.
- Nahrané skladby v detailu alba přebírají jeho cover, pokud nemají vlastní. U uploadů se nepoužívá veřejný YouTube thumbnail jako náhrada.
- Kliknutí na cover přehrávače obnoví původní kolekci a její navigaci: stránku, příslušné kategorie, řazení, název a nadřazený seznam. Aktuální skladbu přivede do záběru bez restartu přehrávání nebo zrušení pauzy.

## Ověření

- Uživatel potvrdil hledání, autoscroll a opravu coverů; po poslední úpravě návratu přes cover oznámil, že vše dostupné proklikal a základ vypadá funkční.
- Automatická kontrola na testovacích datech: návrat do playlistu, nahraného alba, mixu, hledání, knihovních skladeb, Oblíbených a Historie při šířkách 900 a 1280 px. Ověřeno zachování fronty, pozice a pauzy, původních dat i funkce zpět a návratu bez nových požadavků na YTM.

## Další práce

### Otestováno uživatelem: 0.3.3.4-dev

- Přednačítání jedné následující skladby během přehrávání aktuální, s využitím stávající cache.
- Přehrávání i přednačítání používají jeden sériový audio worker; při přechodu během přípravy se využije stejné stažení.
- Selhání přednačítání nemění frontu ani aktuální přehrávání. Při zavření se příprava ruší a cache se uklízí až po skončení workeru.
- V této verzi zůstalo chování staré skladby během ručního výběru jiné zachované; následně uživatel zadal úpravu popsanou níže.
- Šest offline testů pokrývá přednačtení před dohráním, dohrání během stahování, chybu a opakování přípravy, zneplatnění nepotřebného přednačítání a zavření během přípravy aktuální i příští skladby.
- Uživatel po skutečném přehrání potvrdil: „výsledek je super“. Uloženo společně s 0.3.3.5-dev v commitu `7f3f704`. Git zápis je v prostředí asistenta blokovaný; commit provádí uživatel podle připraveného příkazu a posílá výsledek.

### Otestováno uživatelem: 0.3.3.5-dev

- Při kliknutí na skladbu a ručním Previous/Next se původní audio zastaví před přípravou nové položky, s ponecháním lokálního výstupu v READY kvůli zachování směrování.
- Řádek během přípravy ukazuje „Připravuji…“, po spuštění „Hraje“, při pauze „Pozastaveno“ a při zastavení „Zastaveno“.
- Neaktuální stahování a čekání na spuštění se zneplatní novým výběrem. Zastavení a spuštění výstupu se synchronizují, aby starší worker nemohl po novém kliknutí spustit původní skladbu.
- Automatické dohrání dál používá přednačítání bez dalšího stopu.
- Prošlo 10 offline testů přehrávání/přednačítání a samostatná kontrola skutečného kliknutí v QML: okamžité zastavení starého audia, příprava nové položky a správná změna označení po spuštění. Uživatel ověřil skutečné přehrávání a potvrdil: „funguje jak má“. Uloženo společně s přednačítáním v commitu `7f3f704`; po commitu byl pracovní strom čistý.

### Navazující funkce

- Závazný aktuální postup: `PLAN.md`, jeho původní znění je uložené v commitu `e8012e0`. Repeat je přijatý a commitnutý (`0a9b50c`). Uživatel následně výslovně zadal krok 2 – Fronta + Info; Shuffle zůstává odložený, neimplementovaný.
- Do desktopové 1.0 patří také správa vlastních playlistů a Cast s převzetím ověřené logiky CLI. Následují Fronta/Info, kontextové akce, detaily, rádio, knihovna/odběry, playlisty, obnova session/přihlášení, MPRIS, Cast a závěrečné ověření podle pořadí v plánu.
- Trvalé offline stahování až po 1.0. Připínání do „Poslouchejte znovu“ a poděkování u skladby jsou vyřazené. Sailfish port je samostatná etapa po stabilním desktopu.
- Návrat přes cover slouží k otevření původní kolekce. Samostatná Fronta v 0.3.5-dev je uživatelem otestovaná a uložená v commitu `f04c01b`, viz níže.
- Výchozí výstup při startu zůstává Toto zařízení. CLI 1.0.0 je samostatný zmrazený projekt.

### Otestováno uživatelem: 0.3.4-dev – Repeat (krok 1a)

- Tři režimy: vypnuto / celý seznam / jedna skladba. Tlačítko je vedle transportních ovladačů, s textem, barevným zvýrazněním a tooltipem.
- Používá přepínání režimů z CLI. Repeat-one se uplatní při dohrání; ruční Next/Previous přejdou na sousední skladbu. Repeat-all obaluje seznam při dohrání i ručním Next/Previous.
- Změna režimu zachová pozici i pauzu a sama nezačne přehrávat. Po startu aplikace je režim vypnutý, během relace zůstává i při výběru nové kolekce.
- Přednačítání respektuje skutečného následujícího kandidáta; repeat-one další skladbu nestahuje, repeat-all na konci připraví první. Změna režimu zneplatní nepotřebné přednačítání.
- Prošlo 18 offline testů (10 původních a 8 pro Repeat), plus QML kontrola načtení, viditelnosti a skutečného klikání na tlačítko při 900 a 1280 px.
- Uživatel 2026-10-25 potvrdil funkčnost Repeat po skutečném testu. Podkrok 1a je přijatý a uložený v commitu `0a9b50c`. Shuffle (1b) zatím neimplementovaný; na následný výslovný pokyn uživatele jsme přešli ke kroku 2.

### Otestováno uživatelem: 0.3.5-dev – Fronta + Info + Stop (krok 2)

- Nová položka Fronta v levé navigaci: model ze skutečné playback fronty, aktuální řádek, pozice `N / celkem`, vlastní scroll a tlačítko Na aktuální. Kliknutí na řádek zachovává existující frontu i původní zdroj/navigaci pro cover.
- Info v horní liště: živý detail aktuální skladby s interpretem, albem, délkou, hodnocením a pozicí ve frontě. Prázdná fronta má vysvětlení a Info je deaktivované.
- Stop je dostupný i během načítání; zneplatní požadavky a zastaví audio s výstupem v READY. Fronta, vybraná skladba a repeat zůstanou zachované. Play po Stop začíná vybranou skladbu od nuly; Pause zachovává pozici.
- Prošlo 26 offline testů (18 původních, 8 pro frontu/metadata/Stop). Ověřena i změna výběru během stahování, duplicitní skladby a zrušení přednačítání při Stop.
- QML ověřeno skutečným klikáním při 1280×800 a 900×600: prázdná fronta, výběr, nezávislé rolování, živé Info a zavření dialogu, Stop/Play i návrat přes cover.
- Uživatel 2026-10-25 potvrdil funkčnost celého kroku 2 na skutečném přehrávání. Etapa je uložená v commitu `f04c01b`.

### Otestováno uživatelem: 0.3.6-dev – skladbové menu a vkládání do fronty (část kroku 3a)

- Uživatel zadal krok 3 se zavřenou aplikací. První samostatně testovaný podkrok: nabídka přes „⋮“ / pravé tlačítko s akcemi Přehrát jako další / Přidat na konec fronty.
- Nové položky jsou kopie, včetně duplicit; vložení nemění aktuální skladbu, čas, pauzu ani Stop. Vícenásobné „jako další“ klade poslední volbu bezprostředně za aktuální skladbu. Prázdná fronta dostane jednu skladbu bez automatického přehrání.
- Vkládání je během přechodu/přípravy dočasně zakázané. Ve stabilním přehrávání nebo pauze aktualizuje model vložením jednoho řádku, bez resetu a bez přerušení audia.
- Přednačítání se zneplatňuje jen při změně následujícího videoId. Zachovává se Repeat, včetně návratu na první skladbu při all.
- Původ a navigační kontext jsou uložené u každého výskytu ve frontě. Změna skladby mezi různými zdroji proto obnovuje přes cover správnou kolekci a zdrojový index. Změny hodnocení se propisují také do těchto snapshotů.
- Prošlo 38 offline testů: 26 původních + 12 pro vkládání, přehrávání, přenačítání, duplicity, smíšené zdroje, pauzu, Stop a Repeat. QML ověřeno klikáním na obě varianty menu a jejich akce při 1280×800 i 900×600; zahrnutý návrat přes cover mezi vloženým albem a původním seznamem.
- Uživatel 2026-10-25 potvrdil funkčnost přehrání jako další a přidání do fronty. Na jeho návrh byla odstraněna duplicitní akce Přehrát odtud; přidání má přesnější název Přidat na konec fronty. Uživatel potvrdil i upravené menu. Podkrok je přijatý a uložený v commitu `a284740`. Akce pro celé kolekce, zbývající akce skladbového menu a odebírání/přesouvání položek zatím neimplementované.

### Otestováno uživatelem: 0.3.7-dev – interpret (podkrok 4a)

- Uživatel po commitu `a284740` výslovně zvolil krok 4 a potvrdil zavřenou aplikaci. Zbývající podkroky 3 zůstávají otevřené.
- Veřejný interpret z knihovny i hledání: části Skladby / Alba / Singly a EP. Uživatel původní variantu otestoval, následně schválil automatické načítání celých dostupných seznamů a řazení místo tlačítka Zobrazit vše. Skladby se načítají při otevření interpreta, ostatní části při prvním přepnutí. Používáme skutečné browseId/params z odpovědi YTM a `limit=None`; bez odkazu na rozšíření zobrazíme všechny dodané položky. Další přepnutí používá uložená data.
- Řazení každé části: výchozí A–Z, Z–A, Původní pořadí YTM; alba a singly/EP navíc podle roku oběma směry, chybějící rok vždy na konci. Zachováváme původní pořadí serveru pro možnost návratu. Změna řazení nepřestavuje přehrávanou frontu. Chyba načtení části ponechá dosavadní část; opakované kliknutí dotaz zopakuje.
- Album/single otevře detail skladeb. Zpět obnoví interpreta i vybranou část bez nového dotazu. Prázdné části nezavírají detail; chyba načtení zachová dosavadní obsah a možnost opakování.
- Snapshot původu přehrávání zahrnuje detail interpreta a návratovou historii alba. Cover je obnovuje; hodnocení se propisuje i do částí a historie. Procházení nepřerušuje zvuk ani nemění frontu.
- Nahraní interpreti zachovávají soukromý endpoint a seznam skladeb. Veřejné části jim nevyrábíme podle názvu.
- Prošlo 49 offline testů (38 původních + 11 pro interpreta a řazení). QML ověřeno klikáním při 1280×800 a 900×600: automatické načítání částí, řazení, otevření alba, Zpět, prázdná část a spuštění skladby; opět prošly i kontroly menu/fronty a smíšeného původu přes cover.
- Uživatel potvrdil funkčnost včetně automatického načítání a řazení. Řazení skladeb podle roku jsme po ověření dostupných údajů výslovně vynechali; roky zůstávají pouze u alb a singlů/EP. Uloženo společně s Mixem ze skladby v commitu `635fb27`. Hlavičky kolekcí a odkazy skladba → album → interpret (4b/4c), Shuffle a Mix nejsou tímto podkrokem dokončené.

### Otestováno uživatelem: 0.3.8-dev – Mix ze skladby (podkrok 5a)

- Uživatel po přijetí detailu interpreta výslovně zadal krok 5 a oznámil zavírání aplikace. Hlavičky kolekcí a odkazy z kroku 4b/4c zůstávají otevřené; změny 0.3.7-dev dosud nejsou commitnuté.
- Spustit mix v nabídce veřejné skladby/videa. Využívá CLI `get_radio_block`, `unique_new_radio_tracks` a testovací omezení bloků. Seed je první, doporučení bez neplatných/duplicitních videoId; prázdná doporučení skončí srozumitelnou chybou.
- Úspěšný mix nahradí playback frontu a otevře Frontu s názvem Mix: skladba. Právě hrající/pozastavený seed zachová audio, čas, hodnocení a stav; jiný či zastavený seed spustí od začátku. Repeat zůstává zachovaný, přednačítání se přesměruje na nového nástupce.
- Po dobu API požadavku je původní fronta/stav platný. Výsledek ověřuje generaci přehrávání a identitu/obsah fronty. Stop, jiný výběr a vložení položky během požadavku potlačí opožděný výsledek i jeho chybu. Běžná chyba mixu nemění přehrávání.
- Původ skladeb mixu odkazuje na živou Frontu; cover ji otevře bez obnovování zastaralého snapshotu. Nahrané skladby a epizody nemají akci mixu.
- Prošlo 59 offline testů (49 dosavadních + 10 pro rádio). QML ověřeno skutečným klikáním při 1280×800 a 900×600: nabídka, mix aktuální/jiné skladby, zobrazení fronty, cover a nepřítomnost akce u uploadů.
- Uživatel 2026-10-25 potvrdil funkčnost na skutečném YTM a audiu. Podkrok 5a je přijatý a uložený společně s detailem interpreta 0.3.7-dev v commitu `635fb27`. Zatím jeden blok doporučení; automatické doplňování 5b a mixy interpreta/kolekce 5c dosud neimplementované.

### Otestováno uživatelem: 0.3.9-dev – knihovna skladeb (první část 6a)

- Uživatel výslovně zvolil krok 6 a potvrdil vypnutou aplikaci. Zbývající nabídky kolekcí 3b, fronta 3c, hlavičky/navigace 4b/4c a rádio 5b/5c zůstávají otevřené.
- Původní variantu s dialogem uživatel otestoval jako funkční, následně schválil přímou akci v menu a výslovně požadoval provozuschopnost ostatních akcí během zjišťování stavu. Před touto úpravou potvrdil zavřenou aplikaci.
- Po porovnání s webovým YTM uživatel přijal dostupnost akcí podle vrácených údajů. Následně schválil skrytí knihovní položky během zjišťování i při nedostupném ovládání a opravu předání ID alba; před úpravou potvrdil zavřenou aplikaci.
- Menu nyní knihovní položku zpočátku skrývá. Pouze při potvrzené dostupné akci se na konci objeví Přidat/Odebrat podle skutečného stavu; bez dialogu a bez posunu stávajících akcí. Samostatný jednovláknový executor a vlastní autentizovaný YTMusic klient pro čtení uvolňují hlavní API worker pro Mix a další požadavky. Čtení nezvedá globální busy ani nemění stavový text přehrávání.
- Každé menu má identifikátor požadavku. Zavření, zánik delegátu nebo jiné menu zneplatní starou odpověď; čekající zbytečné úlohy se ruší. Nepodporovaný stav nebo chyba čtení ponechá knihovní položku skrytou. Uploady a epizody vynechané.
- Skladby otevřeného veřejného alba přebírají známé browseId alba jako albumId, pokud nemají vlastní konkrétní ID. Normalizace a fronta ID zachovávají; regresní test ověřuje skutečnou cestu otevření alba → fronta → náhradní dotaz na album.
- Nejprve `get_watch_playlist(videoId, limit=1)`; pokud chybí ovládání, dotaz na skutečné albumId a přesná shoda videoId v `get_album`. Bez stavu a správného feedback tokenu nedovolíme zápis. Používá `edit_song_library_status`, nikoli `rate_song`. Po zápisu nezávisle ověří stav; neověřený výsledek nehlásí jako úspěch. Chyba zápisu/ověření se zobrazí, členství není odhadované podle Like.
- Přehrávání, pozice, pauza/Stop, hodnocení a obsah fronty se změnou členství nemění. Ověřená změna aktualizuje knihovní seznam a původní snapshoty pro cover včetně indexů. Viditelná sekce Knihovna/Skladby se znovu načte ze serveru.
- Prošlo 75 offline testů (59 před knihovnou + 16 pro knihovnu včetně souběhu, rušení a předání ID alba). QML ověřeno klikáním při 1280×800 a 900×600: během zablokovaného čtení skutečně použity obě vkládací akce a Mix, pak přímé přidání/odebrání bez dialogu a ignorování staré odpovědi při změně menu. Ověřené skrytí položky během čekání i po odpovědi bez dostupné akce. Předchozí kontroly ověřily také obnovení seznamu/cover a uploady.
- Uživatel 2026-10-25 potvrdil finální menu i chování skladeb z alba křížovým porovnáním s webovým YTM. První část 6a je přijatá a uložená v commitu `c3de56b`. Alba/playlisty v knihovně, odběry interpretů a kopírování odkazů dosud nejsou implementované.

### Otestováno uživatelem: 0.3.10-dev – uložení skladby do playlistu (první část 7a)

- Uživatel potvrdil commit `c3de56b`, zavřenou aplikaci a výslovně zvolil krok 7. Zbývající části kroku 6 a dřívějšího plánu zůstávají otevřené.
- Přidat do playlistu… v menu skladby/videa/uploadu. Dialog načte všechny vlastní playlisty (`get_library_playlists(limit=None)`, owned=True); cizí, neznámé a automatické cíle se nenabízejí. Před zápisem nový `get_playlist(limit=None)` ověří vlastnictví i duplicity.
- Výchozí přesné duplicity podle videoId se nepřidají, dialog to oznámí. Výslovné Povolit další výskyt zapne `duplicates=True`. Přidání přes `add_playlist_items`, následný úplný dotaz ověřuje nárůst počtu výskytů vybraného videoId. Obsah se neodvozuje z názvu.
- Vytvoření nového soukromého playlistu se skladbou jedním `create_playlist(..., privacy_status=PRIVATE, video_ids=[id])`, následná kontrola obsahu. Prázdný název a < > odmítnuté. Při nejasném výsledku po zahájeném zápisu se opakované odeslání zablokuje do nového otevření; pokud už playlist vznikl, zpráva to výslovně uvede.
- Volba skladby zůstává navázaná na původní výběr. Audio, pozice, hodnocení a playback queue se nemění. Aktuálně prohlížený cílový playlist dostane ověřený obsah bez přestavění playback queue; přehled playlistů se při zobrazení obnoví.
- Uživatel při skutečném testu nahlásil chybu kontrolního načtení po vytvoření playlistu (odpověď bez contents). Ve webovém YTM ověřil, že playlist i vybraná skladba existují. Vlastní zápis tedy uspěl; příčina chybějícího obsahu v kontrolním dotazu není potvrzená. Po potvrzení zavřené aplikace upravené oddělení zápisu od ověření: tři pokusy pouze o čtení s odstupy 0 / 0,5 / 1,5 s, stručná zpráva a tlačítko Ověřit znovu, které už nikdy neopakuje vytvoření/přidání. Obsah se neoznačí za ověřený, dokud skutečně nepřijde. Technická těla odpovědí se nevypisují do dialogu.
- V průběhu práce je v Gitu commit `08a6493` obsahující první implementaci; aktuální oprava a tests/test_playlist_save.py čekají na uložení.
- Prošlo 89 offline testů (75 původních + 14 pro ukládání a ověřování playlistů). QML ověřeno klikáním při 1280×800 a 900×600: nabídka, výběr vlastního cíle, duplicity a opt-in dalšího výskytu, vytvoření soukromého playlistu a zachování audia/fronty. Navíc ověřeno stručné zobrazení neověřeného obsahu a úspěšné ruční Ověřit znovu po simulované chybě parseru bez opakování zápisu.
- Uživatel potvrdil, že po opravě vzniká playlist bez chyby a se skladbou, funguje přidání do existujícího playlistu i obě varianty duplicit. Následně schválil automatické zavření po ověřeném úspěchu a výrazné potvrzení duplicity přes OK; před úpravou potvrdil zavřenou aplikaci.
- Ověřený úspěch nyní zavře ukládací dialog, zpráva zůstane ve stavové liště. U nepovolené duplicity jsou vstupy skryté, zobrazené výrazné oznámení a pouze OK. Při chybě či neověřeném obsahu dialog zůstává otevřený; úspěšné Ověřit znovu ho také zavře. Kontrola QML při 1280×800 a 900×600 zahrnuje všechny tyto větve i povolenou duplicitu a zachování audia/fronty; 89 offline testů prochází.
- Uživatel 2026-10-25 potvrdil i finální dokončení dialogu jako funkční. První část 7a je přijatá; opravy a testy jsou uložené v commitu `cb4ce81`. YTM dovoluje shodné názvy playlistů, aplikace pracuje s jejich jedinečnými ID a názvovou jedinečnost nevynucuje. Přidání kolekcí (zbytek 7a), obecná tvorba/prázdný playlist a přejmenování/popisy/viditelnost (7b), odebrání/přesun (7c) a smazání (7d) dosud nehotové.

### Otestováno uživatelem: 0.3.11-dev – uložení seznamu do playlistu (druhá část 7a)

- Uživatel potvrdil commit `cb4ce81` a zavřenou aplikaci, pokračujeme druhou částí 7a.
- Přidat seznam do playlistu… v otevřených detailech se skladbami (album, playlist, část Skladby interpreta; také dostupné nahrané seznamy/mixy). Počet a pořadí vycházejí ze zachyceného modelu, bez odkazů odhadovaných podle názvu. Akce je skrytá na seznamech alb/singlů bez skladeb. Playlisty načítány celé přes limit=None.
- Výchozí režim vynechá existující videoId a opakování uvnitř výběru; výslovné povolení duplicit zachová všechny výskyty. Zbývající skladby se odešlou v původním pořadí. Nový soukromý playlist vytvořen jedním požadavkem bez opakujících se videoId. Celý duplicitní výběr zobrazí výrazné potvrzení přes OK.
- Kontrolní načtení ověřuje minimální výsledný počet všech přidávaných videoId, včetně více stejných výskytů. Neúplné potvrzení zachová možnost čtecího Ověřit znovu, bez opakování zápisu. Úspěšná stavová zpráva uvádí přidáno/vynecháno.
- Zůstává zachovaná kontrola vlastnictví, vazba dialogu na původní výběr, automatické zavření po ověřeném úspěchu a nezávislost playback queue/audia.
- Prošlo 95 offline testů (89 dosavadních + 6 pro dávky/kolekce). QML ověřeno klikáním při 1280×800 a 900×600: tlačítko kolekce, počet/pořadí, výchozí a povolené duplicity, vytvoření playlistu z výběru, skrytí na albové části interpreta, zachování audia/fronty.
- Uživatel potvrdil funkčnost celé této části, následně ověřil dostupnost i u nahraných seznamů. Druhá část 7a je přijatá a uložená v commitu `b114cea`. Následuje samostatná úprava rozložení popsaná níže. Prázdný playlist/úpravy údajů 7b, úpravy položek 7c a smazání 7d následují samostatně; dříve odložené kroky zůstávají otevřené.

### Otestováno uživatelem: 0.3.12-dev – kompaktní hlavičky a menu kolekcí

- Uživatel potvrdil commit `b114cea`, zavřenou aplikaci a povolil domluvenou úpravu vzhledu.
- Sdílená QML CollectionHeader pro detail hledání, knihovny a mixů: Zpět, název s elipsou a počet aktuálně zobrazených položek, vpravo ⋮. Menu obsahuje stávající Přidat seznam do playlistu…; není-li zapojená akce dostupná, ⋮ je skryté. Odstraněné samostatné akční tlačítko na dalším řádku.
- ArtistNavigation používá Flow: záložky a řazení na jednom řádku, při užší ploše se řazení zalomí. Pořadí a logika akcí, backend, playback queue a audio se neměnily.
- Prošlo všech 95 dosavadních offline testů. QML ověřeno při 1280×800 a 900×600: menu kolekce a celé uložení včetně duplicit/nového playlistu, přepínání interpreta, dlouhý název, návraty z knihovny/hledání/mixů, zachování audia/fronty. Zalomení řazení ověřeno také v uměle zúžené testovací ploše.
- Uživatel 2026-10-25 potvrdil funkčnost úpravy. Mezikrok vzhledu je přijatý a uložený v commitu `543732c`. Metadata typu rok/autor/cover a další akce kolekcí zůstávají plánované, stejně jako zbytek kroku 7 a starší otevřené podkroky.

### Otestováno uživatelem: 0.3.13-dev – nový prázdný playlist (první část 7b)

- Uživatel po commitu `543732c` potvrdil zavřenou aplikaci a povolil pokračování vytvořením prázdného playlistu.
- Nabídka ⋮ → Nový playlist… v přehledu Knihovna/Playlisty otevře samostatný formulář. `create_playlist(title, "", privacy_status=PRIVATE)` bez video_ids/source_playlist; nikdy nepoužije skladby z výběru ani playback queue.
- Ověřuje neprázdný název bez < >, názvovou jedinečnost nevynucuje. Úspěch podle vráceného playlistId zavře formulář a obnoví knihovní přehled. Samotné potvrzení vytvoření se neváže na kontrolní parser obsahu prázdného playlistu.
- Chyba/nepotvrzený výsledek má stručnou zprávu a zablokuje opakované odeslání; dvojklik a nové otevření během zápisu odmítnuté. Další pokus až po novém otevření a kontrole skutečného stavu. Audio, fronta, pozice a hodnocení nezměněné.
- Prošlo 101 offline testů (95 dosavadních + 6 pro prázdný playlist). QML ověřeno při 1280×800 a 900×600: umístění tlačítka, validace, vytvoření/obnova přehledu, otevření prázdné karty a Zpět, zrušení, chyba a blokování opakování, zachování audia/fronty.
- Uživatel ověřil vytvoření, ale nahlásil opožděné zobrazení karty až po ruční obnově. Po potvrzení zavřené aplikace upraveno: potvrzené nově vytvořené karty se uchovají v paměti do prvního skutečného výskytu ID v knihovní odpovědi; respektují řazení a shodné názvy, po převzetí serverových údajů nevzniká duplicita ani obnovení později smazané karty. Tlačítko nahrazeno nabídkou ⋮. Prošlo 103 offline testů a QML kontrola při 1280×800/900×600 včetně trvale opožděného knihovního přehledu, vytvoření přes menu, otevření prázdné karty, chyb a zachování audia/fronty.
- Uživatel 2026-10-25 potvrdil funkčnost finální opravy. První část 7b je přijatá a uložená v commitu `d811929`. Úpravy názvu/popisu/viditelnosti a další viditelnosti při tvorbě jsou další část 7b; úpravy obsahu/pořadí 7c, smazání 7d a starší otevřené části plánu zůstávají nedokončené.

### Otestováno uživatelem: 0.3.14-dev – údaje vlastního playlistu (další část 7b)

- Uživatel potvrdil commit `d811929`, schválil další podkrok úpravy názvu/popisu/viditelnosti a povolil programování po zavření aplikace.
- Detail playlistu zachovává příznak owned z get_playlist; akce ⋮ → Upravit playlist… dostupná jen pro owned=True, také u prázdného playlistu. Před formulářem se znovu načtou aktuální údaje, chybějící vlastnictví/viditelnost vyvolá stručnou chybu bez otevření formuláře.
- Formulář upravuje název, víceřádkový popis a PRIVATE/UNLISTED/PUBLIC; dovoluje vymazání popisu. Instalovaná ytmusicapi při prázdném description přeskakuje akci, proto tato větev používá stejný browse/edit_playlist endpoint s explicitní prázdnou ACTION_SET_PLAYLIST_DESCRIPTION a dalšími dvěma akcemi v jednom požadavku. Neprázdný popis používá veřejné edit_playlist.
- Zápis je vázaný na ID načtené formulářem a před ním se znovu ověřuje owned=True. Úspěch potvrzuje STATUS_SUCCEEDED; pak se zavře formulář a upraví název detailu, údaje již načtených karet a případná čekající karta nového playlistu. Fronta, audio a pozice se nemění. Neověřený zápis má stručnou zprávu a blokuje opakované odeslání; chyba před zápisem ponechá možnost dalšího pokusu. Syrové odpovědi se nevypisují.
- Prošlo 111 offline testů (103 předchozích + 8 pro metadata) a QML kontrola při 1280×800 a 900×600: vlastní prázdný playlist, aktuální údaje, skutečné ovládání volby viditelnosti, změna/zavření, zrušení, vymazání popisu, chyba a blokování dalšího odeslání, nepřítomnost menu u prázdného cizího playlistu a zachování audia/fronty.
- Uživatel 2026-10-25 potvrdil funkčnost úpravy údajů playlistu. Tato část 7b je přijatá a uložená v commitu `39ab6cc`. Následně domluveno doplnění výběru Soukromý/Neveřejný/Veřejný při všech způsobech vytvoření nového playlistu (prázdný, ze skladby, z kolekce), s výchozím Soukromý. Další viditelnosti přímo při tvorbě dosud nezapojené; obsah/pořadí 7c, smazání 7d a starší otevřené části plánu následují samostatně.

### Otestováno uživatelem: 0.3.15-dev – viditelnost při vytvoření playlistu (dokončení 7b)

- Uživatel potvrdil commit `39ab6cc` a povolil doplnění výběru viditelnosti ve všech způsobech vytvoření playlistu.
- Sdílený QML výběr Soukromý/Neveřejný (přístup přes odkaz)/Veřejný v dialogu prázdného playlistu i v režimu Nový playlist při ukládání skladby/kolekce. Při každém otevření reset na Soukromý. V existujícím playlistu se volba nezobrazuje a viditelnost se nemění.
- Backend přijímá jen PRIVATE/UNLISTED/PUBLIC, neplatné hodnoty odmítne před zápisem a umožní opravu. Volba se zachytí při odeslání a předá create_playlist přímo, bez následného editování. Dosavadní volání bez druhého argumentu zůstávají soukromá. Obsah, pořadí, duplicity a předchozí ověřování výsledku zachované.
- Prošlo 114 offline testů (111 dosavadních + 3 pro volby ve všech cestách a neplatné hodnoty). Kontrola QML při 1280×800 a 900×600 pokrývá všechny tři viditelnosti ve všech třech cestách, výchozí reset na soukromý, skrytí v existujícím playlistu a zachování audia/fronty.
- Uživatel 2026-10-25 potvrdil funkčnost výběru viditelnosti. Podkrok 7b je přijatý a uložený v commitu `413ba83`. Odebrání/přesun položek 7c, smazání 7d a starší otevřené podkroky zůstávají nedokončené.

### Otestováno uživatelem: 0.3.16-dev – odebrání výskytu skladby (první část 7c)

- Uživatel potvrdil commit `413ba83` a povolil první část 7c. Menu skladby v detailu vlastního playlistu obsahuje Odebrat z tohoto playlistu; není dostupné v jiném zdroji nebo bez přesné identity výskytu.
- Model, normalizace i playback track zachovávají setVideoId. Před zápisem se get_playlist(limit=None) znovu ověří owned=True a přesná shoda videoId/setVideoId. remove_playlist_items dostane jediný tento pár, nikoli index filtrovaného modelu nebo samotné videoId. Chybějící výskyt pouze obnoví detail, rozporná identita nebo chybějící vlastnictví nic nezapisují.
- Úspěch dle STATUS_SUCCEEDED lokálně odebere výskyt z čerstvého seznamu; běžné odebrání řádku používá beginRemoveRows místo resetu. Potvrzená odebrání se v paměti filtrují i z opožděných odpovědí, do prvního potvrzeného zmizení ID ze serveru. Nový výskyt stejného videoId s jiným setVideoId se neztrácí. Prázdný playlist zůstává otevřený s možností úpravy údajů.
- Uložené browsing snapshots a jejich indexy se upraví pro návrat přes cover. Uživatel potvrdil samotné odebrání, ale požádal také o synchronizaci fronty; po zavření aplikace schválil navržené chování.
- Původní výskyty při spuštění playlistu nesou vlastní vazbu playlistId/setVideoId. Potvrzené odebrání vyřadí odpovídající čekající původní výskyt z fronty ihned, bez resetu času/ratingu/audia; aktuální playing/paused/loading ponechá označený do opuštění. Po EOS se vyřadí i při Repeat One, následuje skutečný nástupce; Repeat All se vrací jen do zbývající fronty. Manual Next/Previous/výběr jiné skladby, Stop nebo selhání přípravy vyřadí označené opuštěné položky. Zastavený aktuální výskyt se odstraní ihned. Ruční vložení nekopíruje původní vazbu, takže ručně přidané kopie i jiné playlisty zůstávají zachované. Index, model fronty, marker a přednačítání se přizpůsobí, pořadí ostatních skladeb se nepřestavuje.
- Prošlo 135 offline testů (114 dosavadních + 10 pro odebrání a 11 pro synchronizaci fronty): duplicity, filtrování nedostupných skladeb, aktuální vlastnictví/ID, chybějící výskyt, neplatné zdroje, chyby čtení/zápisu, dvojklik a vazba na původní ID, opožděné odpovědi, nově přidaný výskyt, prázdný playlist, upload a zachování playbacku/obnovení přes cover. QML při 1280×800 a 900×600 ověřeno skutečným menu druhé duplicitní skladby, její odebrání během přehrávání, zachování druhé kopie/fronty/audia, návrat přes cover a nepřítomnost akce v cizím playlistu.
- Dodatečné offline kontroly: čekající a předchozí výskyty, zachování ruční kopie, posun indexu bez změny audia/času a bez falešného trackChanged, EOS/Repeat One/All, konec/vyprázdnění fronty, ruční přechody/výběr, paused/Stop, idle, jiný playlist, přerušení přednačítání a odebrání během přípravy audia. Aktualizovaná QML kontrola v obou velikostech ověřila vyřazení právě hrajícího výskytu po EOS, správného nástupce, okamžité vyřazení čekajícího původního výskytu a zachování ruční kopie.
- Uživatel 2026-10-25 potvrdil samotné odebrání i doplněnou synchronizaci fronty. První část 7c je přijatá a uložená v commitu `ca8c39e`. Přesouvání položek (zbytek 7c), smazání playlistu 7d a dříve otevřené podkroky dosud nehotové.

### Otestováno uživatelem: 0.3.17-dev – multivýběr a dvojklik

- Uživatel po commitu `ca8c39e` dodal screenshot multivýběru YTM a navrhl přesun přehrávání z jednoho kliku na dvojklik. Schválil předřazení multivýběru změně pořadí a povolil programování.
- Backend drží jediný výběr se zdrojem, seřazenými indexy řádků, kotvou a fokusem. Klik vybere jeden řádek; Ctrl přepíná, Shift vybírá rozsah, Ctrl+Shift sjednotí rozsah s výběrem, Ctrl+A všechny přehratelné řádky, Escape/Zrušit výběr ruší. Duplicity zůstávají samostatnými výskyty. Strukturální změny zdrojového modelu výběr invalidují; změna hodnocení ho zachová.
- QML ve všech track seznamech včetně Hledání a Fronty používá jeden klik pro výběr, dvojklik/Enter pro dosavadní playFrom. Kolekce bez videoId mají nadále jednoklikové otevření. Výběr má vlastní barvu, aktuální audio dosavadní značku. Společná lišta nad přehrávačem zobrazuje počet, Akce ⋮ a Zrušit výběr.
- Pravé tlačítko/⋮ zachová skupinu na vybraném řádku, jinak vybere nový samostatný řádek. Skupina používá tři společné akce (jako další, na konec, do playlistu); individuální mix/knihovna/odebrání jsou pro ni skryté. Uložení zachytí celou skupinu ve viditelném pořadí a používá stávající pravidla duplicit a viditelnosti. Nepodporované typy nemají společné uložení do playlistu.
- Enqueue byl sjednocen pro jednu i více skladeb: před úpravou zachytí všechny řádky a původní kontexty, potom vloží dávku v původním pořadí včetně opakovaných videoId. Ze samotné fronty se zachytí před vkládáním, aby se indexy neposunuly pod rukama. Ručně přidané kopie nezískávají automatickou vazbu pro synchronizaci s uloženým playlistem. Prázdná fronta se připraví bez startu audia, aktivní přehrávání/čas/pořadí zbývajících položek zůstávají zachované, prefetch se přesměruje podle nástupce.
- Prošlo 145 offline testů (135 dosavadních + 10 pro výběr a dávkové akce). QML při 1280×800 a 900×600 ověřeno skutečným klikáním/klávesnicí: klik bez přehrání, Ctrl/Shift/Ctrl+A/Escape, Enter a dvojklik, skupinové pravé menu, pořadí jako další, výběr do playlistového formuláře, zrušení, výběr/Enter v existující frontě a jednoklikové otevření alba. V užším okně test před kliknutím roluje na cílový řádek, aby neklikal do oříznuté části seznamu. Vizuálně ověřena lišta a odlišení vybraných řádků.
- Uživatel potvrdil funkčnost multivýběru a požádal o zobrazení lišty hromadných akcí pouze při alespoň dvou vybraných skladbách. Po potvrzení zavřené aplikace upravena viditelnost lišty a podmínky jejích akcí; menu ⋮ u jednotlivých řádků zůstává dostupné. QML znovu ověřeno při 1280×800 a 900×600 včetně přechodů 0→1→2 a 2→1→0, zachování ⋮, přehrávání a společných akcí. Uživatel ověřil i viditelnost lišty a následně požádal o odznačení po úspěšné akci. Po potvrzení zavřené aplikace doplněno zrušení původního výběru po úspěšném enqueue a po ověřeném uložení do playlistu. Chyba, neověřený obsah a pouhé zavření formuláře výběr zachovávají; úspěšné Ověřit znovu ho zruší jen tehdy, pokud jde stále o původní výběr. Revize výběru chrání pozdější výběr i se stejnými indexy před dokončením staršího formuláře. Prošlo 149 offline testů (145 předchozích + 4 pro dokončení a chyby). QML při 1280×800/900×600 navíc ověřilo zmizení výběru/lišt po enqueue a uložení do existujícího playlistu, zachování při zavření bez uložení a dosavadní výběr/přehrávání. Uživatel 2026-10-25 potvrdil finální chování podle představ. Multivýběr včetně dvojkliku, viditelnosti lišty a odznačení po úspěchu je přijatý a uložený v commitu `142bb2d`. Hromadné odebrání, změna pořadí playlistu, smazání playlistu a dřívější otevřené podkroky zůstávají nedokončené.

### Otestováno uživatelem: 0.3.18-dev – přesun položek playlistu (druhá část 7c)

- Uživatel potvrdil commit `142bb2d` a povolil pokračování přesouváním jednotlivých položek nahoru/dolů přes jejich menu.
- Akce pouze pro jednu položku vlastního detailu s videoId/setVideoId. Před uložením get_playlist(limit=None), owned=True, jedinečné identity obou výskytů i skutečné sousedství ve viditelném seznamu. Nahoru přes moveItem=(selected, previous); dolů přes moveItem=(selected, raw successor after next visible) nebo samotné selected pro konec. Žádné odhadování podle názvu/videoId ani záměna s indexem filtrovaným o nedostupné řádky.
- Úspěch potvrzuje STATUS_SUCCEEDED; běžný přesun používá beginMoveRows a zruší výběr jako jiná změna pořadí. Při změně obsahu na serveru lze model nahradit čerstvými daty. Čtecí a neověřené zápisové chyby mají stručné zprávy bez syrových odpovědí, původní zobrazení zůstává při chybě zachované.
- Potvrzené přesuny jsou dočasně vedené s výsledným raw pořadím výskytů. Při opožděném čtení se promítá jen suffix operací za posledním pozorovaným stavem; prosté opakování všech přesunů není idempotentní a bylo během testování opravené. Loader po dorovnání serveru pomocná data odstraní. Také odebrání položky používá promítnuté pořadí, aby nevrátilo předchozí přesun.
- Aktualizované browsing snapshots a indexy pro návrat přes cover. Původní řešení přerovnávalo jen část za aktuální pozicí; uživatel při testu nahlásil nesoulad fronty při přesunech aktuální/předchozí části a při zastavení. Po potvrzení zavřené aplikace opraveno: seřadí se všechny původní výskyty stejného playlistu na jejich místech, zachová se identita aktuální skladby a přepočítá její index i marker. Ručně vložené sloty zůstávají. Audio/čas/rating se nezmění a nedojde k falešnému trackChanged. Čtení aktuální položky a přechod po chybě přípravy jsou koordinované s přerovnáním přes transport lock. Prefetch se zneplatní a podle potřeby přednačte nový nástupce.
- Prošlo 160 offline testů (149 dosavadních + 11 pro přesuny): duplicity, hranice, nedostupné řádky, konec, aktuální vlastnictví/identity/sousedství, chyby čtení/zápisu, dvojklik a vazba na ID, opožděné čtení, opakované přesuny včetně 15 navazujících změn, zachování ručních slotů/current audio/času, cover a přesměrování prefetch. QML při 1280×800/900×600 ověřeno skutečným menu nahoru/dolů/na konec, neaktivní hranice, přesné duplicitní výskyty, nové pořadí čekající fronty a nástupce po EOS, cover, skrytí pro skupinu/cizí playlist. Menu vizuálně zkontrolované.
- Nově prochází 164 offline testů (160 předchozích + 4 regresní): přesun aktuálního duplicitního výskytu bez změny audia/času/ratingu, přesun předchozí položky za aktuální a správný nástupce po EOS, okamžitá synchronizace zastavené/pozastavené fronty a přesun během přípravy audia. Původní test s ručními sloty upraven pro nové umístění aktuální skladby. Aktualizovaná QML kontrola při 1280×800/900×600 ověřila také skutečné zobrazení Fronty po přesunu aktuální skladby na nový index a přesun při zastavení přes tlačítko Stop bez spuštění audia. Uživatel 2026-10-25 potvrdil funkčnost finální opravy včetně celé fronty. Přesouvání přes menu a synchronizace jsou přijaté a uložené v commitu `a3e106e`. Přetahování myší a hromadné odebrání jsou další možné podkroky; smazání vlastního playlistu 7d a dřívější otevřené části zůstávají nedokončené.

### Otestováno uživatelem: 0.3.19-dev – smazání vlastního playlistu (7d)

- Uživatel potvrdil commit `a3e106e` a povolil smazání vlastního playlistu s potvrzením, včetně zachování běžícího přehrávání.
- Detail nabízí ⋮ → Smazat playlist… pouze pro owned=True s platným ID, kromě známých automatických LM/SE/RD (také VL variant). Před otevřením se načte aktuální title/owned; potvrzení drží přesné playlistId. Zrušení/Escape před odesláním zneplatní potvrzení a nic nezapisuje.
- Před delete_playlist se znovu načte owned a potvrzený title. Změněné vlastnictví/název nic nesmaže a zablokuje staré potvrzení; výpadek čtení umožní opakování bez předchozího zápisu. Po odeslání je dvojklik, nové otevření a zavření blokované. STATUS_SUCCEEDED potvrzuje úspěch přímo. Při jiné/neúplné odpovědi nebo výjimce po odeslání následuje omezené čtecí ověření: před zápisem zachycené členství ID v úplné knihovně a po zápisu jeho zmizení. Neověřený zápis má neutrální zprávu a čtecí Ověřit znovu, blokuje opakované odeslání a nemění místní přehled jako by šlo o úspěch. Výslovný STATUS_FAILED/error zůstává chybou, dostupné je pouze čtecí ověření.
- Úspěch odstraní přesnou kartu z načtených modelů a snapshotů, uklidí pomocné informace pro vytvoření/přesuny/odebrání, zapamatuje smazané ID proti opožděným výsledkům knihovny/hledání a vyřadí ho z nových cílů ukládání. Stejný název jiného ID zůstává. Návrat do knihovního přehledu proběhne po busy=False jen pokud uživatel stále měl otevřený tento detail.
- Fronta se nepřestavuje a audio/čas/pořadí se nemění. Origins skladeb z vymazaného zdroje se odpojí na source=playing/context page 5; cover otevře skutečnou Frontu a další skladby pokračují. Vyčistí se také rodičovské přehledy a historie, aby návrat neobnovil smazanou kartu/detail.
- Prošlo 174 offline testů (164 předchozích + 10 pro smazání): potvrzení/zrušení, přesné stejnojmenné ID, prázdný playlist, čerstvé vlastnictví/název, automatické/cizí/nesprávné typy, výpadky a nepovolené opakování, neověřený stav, běžící fronta/čas/cover/EOS, opožděné karty a cíle uložení, dvojklik a změna pohledu za běhu požadavku. QML při 1280×800/900×600 ověřeno skutečným menu a dialogem: zrušení bez zápisu, potvrzení, přeživší stejnojmenná karta, filtrování trvale opožděného přehledu, zachování audia/fronty, cover na Frontu, stručná blokovaná chyba, skrytí u cizího a smazání prázdného playlistu. Dialog vizuálně zkontrolován.
- Uživatel při skutečném testu nahlásil, že playlist byl smazán, ale dialog hlásil nepotvrzený výsledek (log pouze RuntimeError). Následný uživatelský log potvrdil typ dict bez položky status, s přítomným responseContext; úplné tělo odpovědi se nezaznamenává. Po zavření aplikace opravené vyhodnocení: zachování jednoho zápisu, doověření přes úplnou knihovnu s validací skutečného grid rendereru a zahrnutí první stránky do úplného výsledku. Chybějící renderer/parsování/síť se nesmí zaměnit za prázdnou knihovnu. Bez zachyceného členství před zápisem lze potvrdit jen explicitní 404 daného playlistu spolu s čitelným knihovním přehledem; obecný parser error není důkaz. Pro nejasný stav doplněné Ověřit znovu bez dalšího delete_playlist. Diagnostika vypíše jen typ odpovědi, známý stav a přítomnost vybraných klíčů, nikdy tělo odpovědi/auth data.
- Prochází 182 offline testů (174 předchozích + 8 pro ověření): odpověď bez statusu, výjimka po skutečném smazání, opakované čtení až k potvrzení bez dalšího zápisu, neplatný knihovní renderer, síťová chyba, předem chybějící členství, explicitní not-found a nesoulad validované první stránky s neúplným seznamem. QML při 1280×800/900×600 znovu ověřilo odpověď bez statusu s automatickým doověřením, neutrální neověřený stav a úspěšné Ověřit znovu bez dalšího zápisu, včetně zachovaného audia/fronty. Uživatel 2026-10-26 potvrdil, že mazání funguje a aplikace už výsledek správně potvrdí. Podkrok 7d včetně opravy ověřování je přijatý a uložený v commitu `99dcad6`. Hromadné odebrání, přetahování myší a dřívější otevřené části plánu zůstávají nedokončené; zatím neoznačovat celý plán 1.0 za hotový.

## Pracovní domluva

- Řešit jeden problém za druhým.
- Před změnami aplikace upozornit uživatele na zavření aplikace; uživatel potvrzuje, že lze upravovat. Při pouhém čtení může aplikace běžet. Příprava příkazu pro commit a zápis přijetí do dokumentace nevyžadují další pokyn; na potvrzení čekat až před programováním aplikace.
- Po změně stručně popsat výsledek, ověření a co má uživatel vyzkoušet.
- Shellové příkazy pro uživatele psát vždy na jediném řádku.
- Git má zachytit přijatý základ a potom přehledné dokončené změny; první commit je výslovně autorizovaný. Push ani publikace nebyly zadány.

## Soubory a spuštění

- Projekt: `/home/michal/src/FelisMusic`.
- Spuštění: `./run-gui.sh` (skript aktivuje `env`, pokud existuje).
- Virtualenv vyžaduje `--system-site-packages` kvůli GStreameru/PyGObject.
- Přihlášení je mimo projekt v `~/.config/felismusic/`; autentizační soubory nepatří do Gitu.
- `legacy_core.py` je převzaté CLI jádro s desktopovými úpravami audio výstupu, nikoli nezměněná kopie CLI.
- Podrobná historie a plán: `FelisMusic-STATUS-2026-10-21.md`. Pro současný stav má přednost tento soubor a README.
