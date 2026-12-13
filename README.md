# PŘÍPAD 719 – Velké finále

Detektivní finále soutěže **Máme rádi Kapitol – Vánoční speciál 2026**. Dva týmy, deset minut, jedna otázka: **Kdo je vrah?** Výhra: 3 000 bodů a poslední území OZ 719.

## Hotové výstupy (`vystupy/`)

| Soubor | Obsah | Tisk |
|---|---|---|
| `01_vysetrovaci_spis.pdf` | Spis pro týmy: obálka, úvodní zpráva, podezřelí, důkazy D01–D08 (9 stran A4, vintage styl) | **2×** (1 sada na tým) |
| `02_odpovedni_formular.pdf` | Formulář obvinění – Tým 1, Tým 2 | 1× (+1 záložní) |
| `03_tajne_reseni_MODERATOR.pdf` | Pachatel, motiv, časová osa, dedukce, matice důkazů, audit, scénář odhalení | jen moderátor |
| `04_moderatorsky_manual.pdf` | Příprava, tisk, obálky, zahájení, časomíra, odevzdání, vyhodnocení, rozstřel, minutáž | moderátor + režie |
| `05_graficke_podklady/` | Portréty (SVG + PNG 1200×1500), plánek (SVG + PNG), PDF s identitou a portréty | podle potřeby |
| `06_tv_finale/` | TV modul: `obrazovka.html` (projektor), `rezie.html` (ovládání), specifikace PDF, náhledy | – |
| `07_dodatecne_indicie_MODERATOR.pdf` | Rozstřel: indicie D09, D10 a formuláře 2. a 3. kola (stříhat) | 1×, jen moderátor |
| `PRIPAD_719_balicek.zip` | Vše pohromadě: tisk, TV modul, grafika, zadání pro Claude Code + checklist `00_CO_VYTISKNOUT_A_PRIPRAVIT.txt` | – |

Všechny tiskoviny jsou ve vintage stylu spisu. Tisk: A4, měřítko 100 %, jednostranně, zapnout tisk pozadí. Vše je čitelné i černobíle.

**Zapojení do aplikace:** `ZADANI_PRO_CLAUDE_CODE.md` – zadání pro Claude Code v repozitáři hlavní aplikace.

## TV modul – rychlý start
1. Projektor jako rozšířená plocha. Na notebooku otevřít `vystupy/06_tv_finale/rezie.html`.
2. „Otevřít veřejnou obrazovku“ → okno přetáhnout na projektor → klávesa **F** → jedno kliknutí (zvuk).
3. Ovládání: `1`–`6` fáze, `Mezerník` časomíra, `Q`/`P` odevzdal tým, `→` další krok odhalení.

Funguje offline, bez serveru. Správný pachatel je jen v `rezie.html`; veřejná obrazovka ho dostane až v kroku odhalení.

## Zdroje a sestavení
- `src/*.html` – zdroje tiskovin, `assets/` – styl, písma (SIL OFL), portréty, plánek, `tv/` – zdroj TV modulu.
- `node src/build.js` – vygeneruje všechna PDF (Playwright/Chromium), `sh src/build_tv.sh` – sestaví složku TV modulu.
- `python3 src/portraits.py` – přegeneruje portréty.

Všechny osoby, firmy a instituce jsou smyšlené.
