# Zadání pro Claude Code: zapojit finále „PŘÍPAD 719“ do aplikace Máme rádi Kapitol

## Kontext

V repozitáři je naše soutěžní aplikace **Máme rádi Kapitol – Vánoční speciál 2026**. Má týmy, body a mapu území a promítá se na projektor. Přidej do ní poslední disciplínu: detektivní finále **PŘÍPAD 719**.

**Nevytvářej novou hlavní hru.** Finále je jen další disciplína v té stávající. Používá její týmy, její body a její území a vypadá jako její ostatní obrazovky.

Hotový funkční prototyp je ve složce `pripad719/` (z balíčku zkopíruj `06_tv_finale/`). Prototyp běží samostatně ve dvou oknech prohlížeče:
- `obrazovka.html`: veřejná obrazovka pro projektor.
- `rezie.html`: ovládání pro moderátora a režii.
- `case719-core.js`: veřejná data, model stavu, synchronizace a zvuky.
- `img/`: portréty (SVG).
- `fonts/`: písma (SIL OFL).

Prototyp ber jako **referenci chování a obsahu**. Nekopíruj ho naslepo jako cizí stránku, převeď ho do architektury aplikace. Tištěné materiály (spis, formuláře, řešení) se do aplikace nezapojují, jsou jen na papíře.

## Krok 1: Nejdřív prozkoumej aplikaci, teprve pak piš kód

Zjisti a stručně mi shrň:
1. Jak jsou uložené týmy, body a území a kde se mění. Hledám jedno místo nebo funkci pro „přičti body“ a „přiřaď území“, ideálně s možností vrátit zpět.
2. Jak jsou zapsané disciplíny a kola: seznam, router, stavový automat.
3. Jak se synchronizuje veřejná obrazovka s ovládáním: server/WebSocket, BroadcastChannel, localStorage nebo něco jiného.
4. Kde je designový systém (barvy, písma, komponenty, časomíra, zvuky) a jestli už existuje komponenta pro odpočet nebo vyhlášení vítěze.
5. Jestli existuje území **OZ 719**, nebo ho je potřeba doplnit do mapy.

Pak navrhni plán integrace: které soubory přidáš a které změníš. Po schválení implementuj.

## Krok 2: Co má disciplína umět

### Pravidla
- Dva týmy, hlavní kolo **10:00**. Jediná otázka: **„Kdo je vrah?“**. Volí se mezi podezřelými A–D.
- Výhra: **3 000 bodů a území OZ 719**. Dostane je **přesně jeden** tým.
- Vyhodnocení podle `evaluate()` v `rezie.html`:
  - Správně odpoví jen jeden tým: vyhrává ten.
  - Správně odpoví oba: vyhrává ten, kdo **odevzdal dřív**. Rozhoduje pořadí stisku „odevzdal“, ne čas na hodinách.
  - Oba se mýlí: **rozstřel**, vrah se zatím **neodhaluje**.
    - **2. kolo, 3:00:** na obrazovce indicie D09. Jméno zvolené týmem v 1. kole je pro něj neplatné.
    - **3. kolo, 1:00:** indicie D10. Rozhoduje první správná odpověď. Neplatná jsou jména zvolená týmem v předchozích kolech.
    - Pokud se mýlí oba i ve 3. kole, moderátor položí otázku „V kolik otevřela karta ORG-02 dveře S1?“ (správně 22:39:12). Vítěze pak zadá ručně.
- Moderátor musí mít vždy možnost určit vítěze ručně (přepsat automatiku).

### Fáze veřejné obrazovky
1. Úvod: velké finále, výhra.
2. Případ: oběť, fakta a čtyři podezřelí.
3. Vyšetřování: velký odpočet a stav týmů (vyšetřuje / odevzdal + pořadí). V posledních 10 s tiká.
4. Uzavření: gong, „vyšetřování uzavřeno“. V rozstřelu je tu i dodatečná indicie.
5. Odhalení krok za krokem (šipka →):
   1. Vyřadit Klára Lánská.
   2. Vyřadit MUDr. Richard Holan.
   3. Vyřadit Ing. Daniel Kovář.
   4. ODHALIT VRAHA (+ 3 důkazy).
   5. Ukázat tipy týmů.

   Texty vyřazení a důkazů jsou v `SECRET` v `rezie.html`. Šipka ← jde o krok zpět.
6. Vítěz: tým, OZ 719, +3 000 bodů, fanfára.

### Ovládání pro moderátora / režii
- Přepínání fází a časomíra: start, pauza, stop, reset, ±30 s, nastavení délky.
- Tlačítka „odevzdal“ pro každý tým. Uloží pořadí a čas od startu a dají se vrátit.
- Zadání odpovědi týmu (A–D) z papírového formuláře. **Neukazuje se na veřejné obrazovce.**
- Přehled vyhodnocení, výběr kola 1/2/3, zobrazení a skrytí indicií D09/D10.
- Tlačítko „Vyhlásit vítěze“. Body a území **zapíše přes existující mechanismus aplikace**, ne mimo něj. Zápis musí být **jen jednou**: opakované stisknutí nesmí body přičíst znovu. Musí jít vrátit zpět.
- Varování před chybou:
  - odhalení vraha, když se oba týmy mýlí a zbývá rozstřel;
  - vyhlášení vítěze před odhalením.
- Náhled veřejné obrazovky v ovládání a protokol akcí s časem.
- Klávesy (pokud nekolidují s aplikací, jinak navrhni jiné):
  - `1`–`6`: fáze.
  - `Mezerník`: start / pauza.
  - `Q` / `P`: odevzdal tým 1 / 2.
  - `→` / `←`: krok odhalení.
- Stav musí přežít obnovení stránky v obou oknech (persistence).

### Utajení řešení (povinné)
- Správný pachatel (D, Lucie Marková), pořadí vyřazení, důkazy ani odpovědi týmů **nesmí být ve veřejném stavu ani v kódu veřejné obrazovky**, dokud moderátor nespustí krok „ODHALIT VRAHA“ (u odpovědí krok „Ukázat tipy týmů“).
- Pokud má aplikace server, drž tajná data jen na straně ovládání nebo serveru. Pokud běží jen v prohlížeči, drž je jen v modulu ovládání, ne ve sdíleném souboru.
- Přidej test: veřejný stav ve fázích 1–4 neobsahuje „Marková“, „D“ jako `culprit` ani odpovědi týmů.

### Vzhled
- Rám obrazovek (hlavička, skóre, tlačítka, časomíra) převezmi z designu aplikace, aby finále vypadalo jako zbytek pořadu.
- Obsah případu (karta oběti, podezřelí, indicie, razítka „NEVINNÁ/NEVINEN“, „VRAH“) dělej ve **vintage stylu spisu**:
  - barvy: papír `#efe6d1`, inkoust `#26211d`, razítková červená `#a3312c`, modrá ruční poznámka `#1f3b73`, desky `#d8b878`;
  - písma: Special Elite (nadpisy, razítka), Courier Prime (strojopis), Caveat (ruční poznámky);
  - portréty se sépiovým filtrem jako fotky ve spisu.

  Vzor je v `05_graficke_podklady/portrety_a_dukazy.pdf` a ve spisu `01_vysetrovaci_spis.pdf`.
- Obrazovka je 1920×1080 a škáluje se na projektor. Text čitelný z 10 m: časomíra aspoň 200 px, jména aspoň 48 px.
- Vše musí fungovat **offline**: písma a obrázky lokálně, žádné CDN.

### Obsah (neměnit, musí sedět s tištěným spisem)
- Oběť: Viktor Lánský, 61 let, zakladatel Lánský Capital a.s. Přípitek 22:46, kolaps 22:53, Grandhotel Aurelius, salonek „Zimní zahrada“, sobota 12. 12. 2026.
- Podezřelí:
  - A: Klára Lánská (manželka);
  - B: Ing. Daniel Kovář (obchodní ředitel);
  - C: MUDr. Richard Holan (lékař, přítel rodiny);
  - D: Lucie Marková (asistentka, organizátorka).
- Texty indicií D09 a D10, věta o vrahovi a tři důkazy: zkopíruj přesně z `rezie.html` (`SECRET`, `CLUES`).

## Krok 3: Ověření (hotovo = vše projde)
1. Celý průchod se správnou odpovědí obou týmů vede k vítězi = dřívější odevzdání. Body se přičtou jednou a území OZ 719 se přiřadí.
2. Správně jen tým 2 (odevzdal později): vyhraje tým 2.
3. Oba špatně: aplikace nedovolí bez potvrzení odhalit vraha a nabídne 2. kolo s D09. Jméno z 1. kola je pro tým zablokované.
4. Oba špatně i ve 2. kole: 3. kolo s D10. Pak ruční volba vítěze.
5. Obnovení obou oken uprostřed odpočtu: čas běží dál správně.
6. Test utajení z části „Utajení řešení“ projde.
7. Zpět u vyhlášení vítěze vrátí body i území.
8. Screenshoty všech 6 fází v 1920×1080 bez přetečení textu.
9. Ostatní disciplíny a stávající testy aplikace fungují beze změny.

Na konci mi dej krátký přehled: co jsi přidal, jak finále spustit na akci (krok za krokem pro režii) a co jsi nemohl ověřit.
