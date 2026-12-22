# Hry

Tři 3D hry v prohlížeči (three.js 0.160 z CDN, bez instalace a bez sestavování) a úvodní stránka.
Web: https://jirka8.github.io/hry/ – nasazuje se sám po každém pushi do `main`.

| Složka | Hra | Co upravovat |
|---|---|---|
| `mesto/` | velkoměsto, auta, závody | přímo `mesto/index.html` |
| `priroda/` | les, detektor XP ICON, kopání pokladů | přímo `priroda/index.html` |
| `pelhrimov/` | Pelhřimov roku 1936 | **`pelhrimov/zdroj/sablona.html`**, pak spustit `python3 nastroje/sestav-pelhrimov.py` |

`pelhrimov/index.html` se generuje. Ruční změna v něm se při dalším složení ztratí.

## Spuštění a kontrola
- Hry: `python3 -m http.server 8123 --bind 127.0.0.1` v této složce, pak http://127.0.0.1:8123/ (na Windows `py` místo `python3`). Otevření souboru dvojklikem nestačí.
- Kontrola kódu: `node nastroje/kontrola.mjs`. Potom hru vždy spustit v prohlížeči a podívat se do konzole na chyby.

## Pravidla
- Hraje dítě: mluv česky, krátce a jednoduše. Obsah her musí být pro děti.
- Příroda a Pelhřimov mají fungovat na počítači i na telefonu (šipky na obrazovce) a barevně i černobíle. Město je jen pro počítač.
- Cíl je aspoň 50 snímků za sekundu. Hry si při zpomalení samy snižují kvalitu.
- Poklady v Přírodě se hledají náhodou: světlušky ani šipka na ně nesmí ukazovat.
- Neměň klíče v `localStorage` (`poklad-hra`, `poklad-barva`, `pelhrimov-…`), hráči by přišli o body a rekordy.
- Repozitář i web jsou veřejné: žádná hesla, celá jména, adresy ani fotky.
- V Pelhřimově musí zůstat popisek „© přispěvatelé OpenStreetMap“.

## Ladění
V konzoli prohlížeče je `les` (Příroda) a `hra` (Pelhřimov), např. `les.poklady`, `les.W` (hráč), `hra.setTime('den')`.
