# PAREK (v0.4) — lietuviška santrauka praktikams

**PAREK** yra atviras ES postkvantinės kriptografijos (PQC) perėjimo vadovas ir praktinis įrankių rinkinys. Jis padeda organizacijoms inventorizuoti kriptografiją, įvertinti kvantinę riziką, sudaryti kelrodį, vykdyti migraciją ir palaikyti raktų valdymą. Pilnas angliškas vadovas yra saugyklos šaknyje. Interaktyvūs įrankiai ir dvikalbė portalų medžiaga — [https://www.pqc.lt/](https://www.pqc.lt/).

## Kas yra PAREK (P–A–R–E–K)

Penkių etapų gyvavimo ciklas:

1. **P — inventorizacija.** Sudaromas postkvantinis turtų ir algoritmų inventorius (CBOM). Fiksuojami algoritmai, raktai, sertifikatai, bibliotekos, tiekėjai ir pakeičiamumas.
2. **A — rizikos vertinimas.** Kiekvienam turtui skaičiuojamas **QARS** balas. Prioritetas skiriamas ilgai saugomiems ir aukštos poveikio duomenims.
3. **R — kelrodis ir pasirengimas.** QARS ir teisiniai terminai virsta etapiniu planu, biudžetu ir tiekėjų derinimo darbais.
4. **E — vykdymas ir migracija.** Diegiami hibridiniai sprendimai, vėliau — grynieji PQC algoritmai, su kontroliuojamu diegimu ir grįžimu atgal.
5. **K — raktų valdymas ir nuolatinis tobulinimas.** Palaikomas kriptografinis agilumas, KPI, tiekėjų ataskaitos ir inventoriaus atnaujinimas.

Ciklas kartojamas. Nauji CBOM skirtumai grįžta į etapą P.

## Privalomi Lietuvos terminai (Vyriausybės nutarimas Nr. 185, 2026-03-25)

Nutarimas Nr. 185 nustato **privalomus** postkvantinės kriptografijos perėjimo terminus esminiams ir kitiems kibernetinio saugumo subjektams (operacinė detalė — KAM/NKSC gairėse):

| Terminas | Pareiga |
| -------- | ------- |
| **2027-05-01** | Baigti kriptografijos inventorizaciją, nustatyti aukštos rizikos sistemas ir parengti PQC diegimo planą. Inventorizacija kartojama ne rečiau kaip kas **trejus metus** (≤ 36 mėn. ciklas). |
| **2031-01-01** | Aukštos rizikos sistemose veikia **PQC arba hibridiniai sprendimai**. |
| **2036-01-01** | Visose kibernetinio saugumo subjektų sistemose naudojama **tik PQC**. Kvantui pažeidžiami klasikiniai viešojo rakto algoritmai pašalinami. |

Koordinatorius — **KAM**. Priežiūra — **NKSC**.

## QARS trumpai (suderinta su pqc.lt)

**QARS** (*Quantum-Adjusted Risk Score*) — kanoninė kvantinės rizikos formulė, sutampanti su [pqc.lt](https://www.pqc.lt/) ir `scripts/qars_calc.py`:

```
QARS_linear =
    w1 * min(T_shelf / T_threat, 2.0)
  + w2 * min(T_migration / T_buffer, 2.0)
  + w3 * Data_Sensitivity
  + w4 * Exposure_Surface
  + w5 * Compliance_Penalty
```

`QARS_linear` apribojamas intervale `[0, 1]`. Numatytieji svoriai: **0.30 / 0.20 / 0.25 / 0.15 / 0.10**. `T_threat` pagal nutylėjimą — **12** m., `T_buffer` — **3** m.

**Gretimos rizikos juostos** (be tarpų):

- **Žema (Low):** QARS mažesnis nei 0.35
- **Vidutinė (Medium):** QARS nuo 0.35 imtinai iki 0.65 neimtinai
- **Aukšta (High):** QARS lygus 0.65 arba didesnis

Jei sistemai taikomi Lietuvos aukštos kvantinės rizikos kriterijai **55.4.1–55.4.5** ir tenkinamas bent vienas, sistema klasifikuojama kaip aukštos rizikos pagal [teisės aktą](https://www.e-tar.lt/rs/actualedition/aea15050a53411e8acb39f2e6db7935b/abmwGmRRQx/). PAREK metodikoje tokiam įvertinimui atskirai taikoma **0,65 balo riba** (`max(QARS_linear, 0.65)`). Tai metodikos taisyklė, ne teisės akte nustatytas skaitinis balas. Atskiro kriptografinio turto įrašas gali paveldėti pagrįstą sistemos klasifikaciją. Jei kriterijai neįvertinti, pateikiamas tik preliminarus bazinis balas, o galutinis balas lieka nenustatytas. CLI naudokite `--lt-high-risk` arba `--lt-not-high-risk` tik atlikę kriterijų vertinimą. Neapibrėžtos ar neleistinos skaitinės įvestys atmetamos.

## Greitas startas

| Artefaktas | Kelias |
| ---------- | ------ |
| Inventoriaus, QARS, CBOM ir kontrolės šablonai | [`../../templates/`](../../templates/) |
| QARS skaičiuoklė (CLI) | [`../../scripts/qars_calc.py`](../../scripts/qars_calc.py) |

Pavyzdys:

```bash
./scripts/qars_calc.py score \
  --shelf-life 10 --migration 2 \
  --sensitivity 0.5 --exposure 0.5 --compliance 0.2
```

## Nuorodos

- Lietuviškas terminų žodynėlis: [`zodynelis.md`](zodynelis.md)
- Angliškas vadovas (šaknies README): [`../../README.md`](../../README.md)
- Portalas ir interaktyvūs įrankiai: [https://www.pqc.lt/](https://www.pqc.lt/)
