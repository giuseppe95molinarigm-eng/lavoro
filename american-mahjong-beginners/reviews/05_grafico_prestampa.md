# Revisione 05: grafica e prestampa (Tomás, art director e operatore prestampa)

**Verdetto**
1. **Così non va in stampa.** L'interno non ha abbondanza su pagine colorate al vivo, è in RGB con trasparenze attive e font Type 3, ha 145 pagine (numero dispari) e la copertina ha un dorso calcolato per 142 pagine con una costante che non è quella di IngramSpark.
2. L'impaginato ha almeno 8 casi di titolo o domanda separati dal proprio contenuto, una pagina intera vuota (Glossario, p. 131) e una ventina di pagine riempite per meno di metà. Le mani da 14 tessere e i rack vanno sistematicamente a capo con 1–4 tessere orfane.
3. Gli indici delle tessere sono stampati a 3,4–4,4 pt, le note della Practice Card a 6,6 pt grigio, e le lettere oro X/C stanno a 2,65:1 di contrasto. In stampa inkjet su carta da 50# una parte delle informazioni non si leggerà.

---

## Metodo (controlli eseguiti)

- **Ispezione visiva:** tutte le 145 pagine dell'interno, più `cover_wrap_preview.png`.
- **Strumenti a riga di comando:**
  - `pdfinfo` / `pdfinfo -box` per formato e box;
  - `pdffonts` per l'incorporamento dei font;
  - `pdfimages -list` per le immagini;
  - `pdftotext -bbox` per riempimento pagina, posizione dei folio e margini;
  - `pdftohtml -xml` per corpi e colori del testo.
- **Script in scratchpad:**
  - `scan.py` (pypdf) cerca spazi colore, ExtGState con alpha e shading;
  - `ops.py` conta gli operatori colore nei content stream;
  - un calcolo dei contrasti WCAG;
  - una simulazione della paginazione con aperture sempre su recto.
- **Spec IngramSpark** (help center e spec sheet carta, via ricerca web; i domini ingramspark.com non sono raggiungibili da questa sessione, quindi il testo integrale della File Creation Guide non l'ho letto):
  - PDF/X-1a:2001 o X-3 preferiti;
  - abbondanza 0,125" sui tre lati di rifilo dell'interno;
  - area di sicurezza in copertina ≥ 0,25" dal rifilo;
  - copertura totale massima 240% (nero ricco 60/40/40/100);
  - spessore carta: 50# bianca 512 PPI, 70# bianca 377 PPI;
  - lo Standard Color è su 50#, il Premium Color su 70#.

---

## CRITICA (rifiuto del file in stampa o contenuto illeggibile)

### C1. Interno senza abbondanza, con colore al vivo
- **Pagine coinvolte:**
  - pagine di parte 10, 69, 106 (rosso pieno con radial gradient fino al bordo);
  - tutte le aperture di capitolo 11, 20, 28, 39, 46, 53, 60, 70, 77, 84, 90, 95, 101, 107, 114, 122 (i "blob" `.b1/.b2/.b3` escono dal rifilo).
- **Evidenza:** `pdfinfo -box` dà MediaBox = TrimBox = BleedBox = 432×648 pt, cioè 6×9" esatti, senza abbondanza. IngramSpark: senza 0,125" di abbondanza resta un filo bianco irregolare ai bordi.
- **Correzione:**
  - Generare l'interno a **6,125 × 9,25 in**: abbondanza in alto, in basso e sul lato esterno; nessuna abbondanza sul dorso.
  - In `book.css`:
    ```css
    @page { size: 6.125in 9.25in; margin: 0.745in 0.6in 0.845in 0.6in; }
    @page :right { margin-left: 0.75in;  margin-right: 0.675in; }  /* 0.55 + 0.125 bleed esterno */
    @page :left  { margin-left: 0.675in; margin-right: 0.75in; }
    .opener, .partpage, .title-page { height: 9.25in; }
    ```
    In più, sulle pagine `full` un `margin-left:-0.125in` sui verso, per spostare l'area utile.
  - Dopo il rendering, impostare via pypdf **TrimBox per pagina**:
    - recto: `[0, 9, 432, 657]`;
    - verso: `[9, 9, 441, 657]`;
    - BleedBox = MediaBox.

### C2. Numero di pagine dispari (145)
- **Pagine:** intero volume.
- **Evidenza:**
  - `pdfinfo` dà `Pages: 145`. L'ultima pagina (145, recto) contiene testo.
  - IngramSpark fattura e stampa in pagine pari e chiede un file con numero pari di pagine (da verificare sulla File Creation Guide corrente). `cover_wrap.py` fa già `PAGES += PAGES % 2`, quindi copertina e file interno non corrispondono.
- **Correzione:** chiudere il libro su un verso. Aggiungere in coda una pagina bianca senza folio (`<section class="frontpg" style="page:full"></section>`), oppure meglio ricompattare (vedi A1–A4) e arrivare a un numero pari.

### C3. Dorso della copertina sbagliato due volte
- **File:** copertina.
- **Evidenza:**
  - La copertina misura **905,026 × 666 pt = 12,5698 × 9,25 in**. Quindi dorso = 12,5698 − 12,25 = **0,3198"**, cioè 142 × 0,002252.
  - Il PDF copertina è del 7/12 alle 19:53, l'interno dell'8/12 alle 10:35: la copertina è stata generata su un interno di 141–142 pagine, non sulle 145 attuali.
  - La costante `PPI_PAPER = 0.002252` è il valore Amazon KDP per carta bianca in bianco e nero. **Non** è una costante IngramSpark.
- **Valori ricalcolati sul file attuale (146 pagine fatturate):**

  | Base di calcolo | Spessore per pagina | Dorso |
  |---|---|---|
  | Costante attuale dello script | 0,002252" | 0,3288" |
  | IngramSpark Standard Color 50# (512 PPI) | 1/512 | **≈ 0,285"** |
  | IngramSpark Premium Color 70# (377 PPI) | 1/377 | **≈ 0,387"** |

  Il file attuale (0,3198") non coincide con nessuno dei due casi IngramSpark; lo scarto è di +0,035" o −0,067".
- **Correzione:**
  - Decidere la carta. Raccomando Premium Color 70#: le pagine di parte a forte copertura sul 50# inkjet ondulano e trapassano.
  - Scaricare il **template di copertina IngramSpark** con l'ISBN reale e usarne la larghezza del dorso, non una formula.
  - In `cover_wrap.py`:
    - sostituire `SPINE = round(PAGES * PPI_PAPER, 4)` con `SPINE = <valore del template>`;
    - rigenerare la copertina **dopo** l'interno definitivo.

### C4. Font Type 3 in interno e copertina
- **Pagine:** tutto il libro (tutto il testo Inter, cioè il corpo del testo).
- **Evidenza:** `pdffonts` elenca Inter-Regular/Bold/SemiBold/ExtraBold/Black/Italic/Medium, InterDisplay-Black e DejaVuSans come **Type 3**. In copertina sono Type 3 anche Inter-ExtraBold/Black/Regular e AlfaSlabOne. I preflight PDF/X dei RIP POD segnalano o rifiutano i Type 3 (resa a bitmap e hinting perso).
- **Causa:** Inter non ha `@font-face` in `book.css`, quindi Chromium prende l'Inter **variabile** di sistema e Skia lo scrive come Type 3.
- **Correzione:**
  - Aggiungere `@font-face` con istanze **statiche** di Inter (TTF/woff2 400/500/600/700/800/900/italic) in `design/fonts`, come già fatto per Montserrat.
  - Lo stesso per DejaVu: usare per ☐ ✔ ★ → glifi di un font statico incorporabile, o SVG.
  - Ricontrollare con `pdffonts`: nessuna riga deve restare "Type 3".

### C5. File non PDF/X: RGB, trasparenze attive, nessun OutputIntent
- **Pagine:** interno e copertina.
- **Evidenza:**
  - PDF 1.3 Chromium/Skia, `OutputIntents` assente. I content stream usano solo `rg/RG` (DeviceRGB); `k/K` compare 0 volte.
  - ExtGState con alpha < 1 o SMask su **138 pagine**. Cause: i marker `§…§` trasparenti, i blob `rgba()`, `box-shadow`, `text-shadow`, l'`opacity` di `.partpage p`.
  - Shading su 37 pagine.
  - Copertina: 3 immagini con SMask (illustrazione e nuvole sfumate).
- **Correzione:**
  1. Togliere le trasparenze inutili alla fonte: `text-shadow` → secondo testo sfalsato pieno; `opacity:.92` → colore pieno; i blob `rgba(...)` delle pagine di parte → colori pieni pre-miscelati.
  2. Convertire con Acrobat Pro Preflight "Converti in PDF/X-1a:2001" (Coated GRACoL 2006 o il profilo indicato da IngramSpark, TAC 240%), con appiattimento ad alta risoluzione. In alternativa Ghostscript `-dPDFX -sColorConversionStrategy=CMYK` con ICC CMYK.
  3. Testo nero e grigio del corpo in **solo K** (vedi A10).

### C6. Segnaposto ISBN stampati
- **Pagine:** copertina, quarta (`.barcode`); interno p. 2.
- **Evidenza:**
  - In quarta, un riquadro bianco 2 × 1,2" con la scritta grigia "ISBN barcode" (`#bbb`, 7 pt), che verrebbe stampata.
  - A p. 2: "ISBN: [to be assigned]".
- **Correzione:**
  - Assegnare l'ISBN e inserire nel copyright l'ISBN-13 con trattini.
  - In copertina, oppure usare il barcode che IngramSpark mette nel template, togliendo il testo segnaposto dal `<div class="barcode">`; oppure inserire un EAN-13 + EAN-5 (prezzo) vettoriale **100% K su bianco**, ≥ 1,75 × 1".
  - Mantenere ≥ 0,25" da rifilo e dorso (attualmente 0,6" dal rifilo inferiore e 0,62" dal dorso: va bene).

### C7. Elenco risposte dell'esame finale illeggibile
- **Pagina:** 145.
- **Evidenza:** "**1152.** · 2. Red. · 3. 14. …": il marcatore di lista "1." si fonde con la risposta "152.". Le 30 risposte sono un unico blocco run-in con rientro sospeso sbagliato.
- **Stesso problema:** p. 141 ("Level 2 Test": 15 risposte run-in) e pp. 144–145 (Sezioni A–D separate da " - ").
- **Correzione:**
  - Nel manoscritto, una risposta per riga come elenco numerato vero (come Drill 1–13).
  - Nel frattempo, CSS minimo `.answers ol li { margin-bottom: 3pt; }` e niente " · ".
  - Le risposte di Practice Hands come `<ol>` per sezione, con etichetta in grassetto A1, A2…

---

## ALTA

### A1. Titoli e domande separati dal loro contenuto
Il commit "keep headings with their text" non basta: `break-after: avoid` non tiene uniti titolo + paragrafo + figura.

| Pagina | Cosa resta separato |
|---|---|
| 29 | "Each kind of group has a name:" a fondo pagina; tabella a p. 30 (≈ 30% di pagina vuota) |
| 35 | Titolo "The Practice Card" + 4 righe; poi l'**84%** della pagina vuoto; la carta va a p. 36 |
| 40 | Titolo H2 "The First Charleston…" + 1 riga; figura a p. 41 (≈ 35% vuoto) |
| 72 | "The best pairs of hands share tiles…:"; rack a p. 73 |
| 112 | Titolo "Track Your Progress" + intro a fondo pagina; tabella a p. 113 |
| 117 | Etichetta **"A11."** sola a fondo box; il suo rack è a p. 118 |
| 118 | Domanda **B2** a fondo pagina; il suo rack è a p. 119 |
| 131 | Titolo "Glossary" **da solo su una pagina intera** (riempimento 7%); tabella a p. 132 |
| 9 | 1 riga + firma su pagina altrimenti vuota (riempimento 7%) |

- **Correzione (CSS):**
  ```css
  h2, h3, .mh { break-after: avoid-page; }
  h2 + p, h3 + p, p:has(+ .fig), p:has(+ table) { break-after: avoid-page; }
  .fig, .rack, table, .pcard { break-before: avoid-page; break-inside: avoid; }
  .drill p:has(+ .fig), .drill b + .fig { break-after: avoid-page; }
  .matter > table:first-of-type { break-before: avoid; }   /* Glossary */
  ```
- **Correzione (build):**
  - In `build.py`, avvolgere ogni domanda + rack in un `<div class="q" style="break-inside:avoid">`.
  - Per il Glossario, rimuovere la regola che forza la tabella su pagina nuova. La tabella con `break-inside: avoid` globale salta tutta: sulla `.glossary table` mettere `break-inside: auto` e `tr { break-inside: avoid }`.
  - Per p. 9: accorciare il testo di 1 riga o ridurre lo spazio a p. 8.

### A2. Pagine quasi vuote
- **Evidenza** (riempimento misurato con `pdftotext -bbox`, aperture escluse; tra parentesi i casi stimati a vista):

  | Pagina | Riempimento | Contenuto |
  |---|---|---|
  | 4 | 11% | 3 righe di indice |
  | 9 | 7% | |
  | 19 | 18% | solo Checkpoint |
  | 35 | 16% | |
  | 68 | 30% | |
  | 83 | 21% | solo Checkpoint |
  | 97 | 41% | |
  | 105 | 27% | |
  | 126 | 31% | |
  | 131 | 7% | |
  | 134 | 30% | |
  | 136 | 34% | |
  | 27, 52, 59, 76, 89, 100, 109, 110, 111 | ≈ 45–60% | |

- Insieme ad A1 il libro ha ≈ 10–12 pagine di aria non progettata.
- **Correzione:**
  - Togliere i `break-before: page` non necessari: `.pb` sulle tabelle settimanali 109–111, sulla tabella punteggio 126, su `.kw.pb` / `.box.drill.pb`.
  - Lasciare scorrere Checkpoint e Drill dopo il testo.
  - Ridurre `breaks.json` alle sole interruzioni volute.
  - Indice su una pagina sola: `.toc-ch, .toc-m { padding: 1.6pt 0 1.6pt 6pt; }`, `.toc-part { margin: 6pt 0 2pt; }`.

### A3. Aperture di capitolo e parte su pagine pari
- **Evidenza:**
  - Capitoli 2 (20), 3 (28), 5 (46), 7 (60), 8 (70), 10 (84), 11 (90), 15 (114), 16 (122) aprono su **verso**.
  - Parte Uno (10) e Parte Tre (106) su verso; Parte Due (69) su recto ma con il capitolo 8 sul retro.
  - Answer Key (138) su verso.
  - Logica recto/verso assente.
- **Correzione:**
  ```css
  .opener, .partpage { break-before: right; }
  .partpage { break-after: page; }   /* + pagina bianca automatica: il capitolo segue su recto */
  @page :blank { @bottom-center { content: none; } }
  ```
- **Costo:** la mia simulazione dà +15 bianche (160 pagine) se non si recupera spazio. Con A1–A2 si rientra in circa 150–152 pagine. Una pagina bianca vale più di una pagina vuota al 20% con un folio sopra.

### A4. Mani da 14 tessere e rack sempre spezzati su due righe
- **Pagine:** 15, 17, 24, 25, 30–34, 37–38, 44, 57, 59, 65, 67, 73, 75–76, 79, 82, 98, 115–121, 124–125.
- **Evidenza:**
  - Larghezza utile 4,7" = 451 px CSS.
  - Mano con tessere a 34 px: 14×34 + 10×3 + 3×14 = **548 px > 451** → va a capo sempre.
  - Rack a 29 px con padding: 13–14 tessere non entrano, quindi Joker o Fiore finiscono soli sulla seconda riga.
  - Il rack "ordinato" di p. 17, l'esempio didattico chiave, mostra il Joker spezzato via.
  - A p. 24 il 4+4+4+2 diventa 4+4+4 / 2 e il raggruppamento che si sta insegnando sparisce.
- **Correzione:**
  - In `tiles.py`/`build.py`: `.trow { flex-wrap: nowrap }` per mani e rack, con dimensione calcolata `w = min(34, floor((avail − gaps) / n))`.
  - Valori pratici:
    - mani da 14 nel corpo: `w=27, gap=2, group_gap=8` → 438 px;
    - rack nel corpo: `w=26`;
    - rack/mani dentro `.drill ol`: `w=23, group_gap=6`.
  - In alternativa, rack su due file da 7 progettate (non a capo casuale).

### A5. Indici delle tessere a 3,4–4,4 pt
- **Pagine:** tutte le figure con tessere.
- **Evidenza** (`tiles.py`):
  - `_index`: `font-size="11"` su viewBox 64 unità.

    | Larghezza tessera | Uso | Corpo indice |
    |---|---|---|
    | 34 px | default | 4,4 pt |
    | 29 px | rack | 3,7 pt |
    | 26 px | `itiles` | **3,4 pt** |

  - "JOKER" (12,5 unità) va da 3,8 a 5 pt; il carattere cinese dei Venti (13 unità, grigio `#6a7280`) è a 4,4 pt.
  - `pdftohtml` conferma 701 occorrenze di Inter-ExtraBold a 4 pt.
  - Il testo dice "Look for the small number in the top corner" e "Train your eye to go straight to the small number": il libro insegna a leggere un elemento che in stampa è sotto soglia.
  - Stampate, le tessere sono larghe 6,9–9 mm, contro i ~20 mm di una tessera reale.
- **Correzione:**
  - In `_index`: `font-size="15"`, `font-weight="900"`, `x="6" y="17"`.
  - Dimensione minima tessera 26 px in tutto il libro, con mani su una riga sola (A4) invece di tessere più piccole.
  - Indici a 100% di un solo colore (vedi A10).
  - Obiettivo: indice ≥ 5,5 pt stampato.

### A6. Practice Card (p. 36): note a 6,6 pt grigio e gutter a 0,4"
- **Evidenza:**
  - `.pcard.full .cnote { font-size: 6.6pt }` e `.pcard-foot { 6.6pt }`, colore `#7A675C`; `.cid` 7,5 pt.
  - La pagina usa `@page cardpg` con margini simmetrici 0,38/0,4": testo da x = 38 a 394 pt, cioè 0,53" su entrambi i lati, e il filetto del box a ≈ 0,40" dal dorso.
  - È la pagina che il lettore consulterà di più, e sta nella curva della rilegatura.
  - Folio spostato di 6 pt più in basso e di 7,7 pt a sinistra rispetto alle pagine 35 e 37.
- **Correzione:**
  - `@page cardpg { margin: 0.45in 0.55in 0.72in 0.75in; }` con `:left`/`:right` speculari come il resto del libro.
  - `.pcard.full .cnote`, `.pcard-foot`: **7,5 pt**, colore `#5E4E45`.
  - Se non entra in una pagina, dividerla su **doppia pagina affiancata** (34–35 o 36–37, verso + recto) con le sezioni a metà.

### A7. Testo oro e ocra con contrasto insufficiente
- **Evidenza** (rapporti WCAG):

  | Elemento | Colori | Contrasto |
  |---|---|---|
  | `.cval b` (la **X/C**, informazione di gioco) | `#D4920B` su bianco | **2,65:1** |
  | `.learn .bt` ("IN THIS CHAPTER YOU'LL LEARN", 8,6 pt) | `#D4920B` su bianco | **2,65:1** |
  | `.drill .bt` | `#A87C00` su `#FFF8DC` | 3,55:1 |
  | `.tip .bt` | `#A86E00` su `#FFF6E0` | 3,99:1 |
  | Titoli delle pagine di parte | `#E8B21A` su `#B3121B` | 3,58:1 (accettabile solo per i display grandi) |

  Su inkjet 50# non patinata l'ocra scende ancora.
- **Correzione:**
  ```css
  .cval b { color: #8A5A00; }
  .learn .bt { color: #8A5A00; }
  .drill .bt { color: #7A5A00; }
  .tip .bt { color: #7A4F00; }
  ```
  Obiettivo ≥ 4,5:1 per tutto ciò che è sotto 14 pt.

### A8. Cornici decorative troppo vicine al rifilo (copertina e interno)
- **Evidenza:**
  - Copertina: la cornice a greca (`fret_border`, inset 21 px) ha il filetto esterno a **0,156"** dal rifilo, i moduli a 0,22" e il filetto interno a 0,45". La stessa cornice è a 0,156" dalle pieghe del dorso, su entrambe le facce.
  - Con la tolleranza di rifilo e piega POD (±1/16"–1/8"), la cornice uscirà storta e visibilmente asimmetrica, o finirà sul dorso.
  - Interno:
    - frontespizio (p. 1), cornice oro a 0,35";
    - pagine di parte, bande a meandro a 0,25" dal rifilo alto e basso.
- **Correzione:**
  - Oppure portare la greca **al vivo**: farla continuare nell'abbondanza, così lo scarto di rifilo non si vede.
  - Oppure arretrarla a **≥ 0,375"** dal rifilo e dalle pieghe: `fret_border(..., inset=40)`.
  - Interno: `.partpage::before{top:0.45in}`, `::after{bottom:0.45in}` (con abbondanza: +0,125); `.title-page .frame { inset: 0.5in; }`.

### A9. Copertura totale d'inchiostro oltre 240%
- **Evidenza** (valori **stimati**, da verificare nell'anteprima uscite di Acrobat dopo la conversione):
  - Copertina, fondo `#5E0200` e gradiente `#4A0100` del dorso: con GRACoL relativo, ≈ 40/100/100/55–60 = **≈ 295–300%**.
  - Pagine di parte (`#6E070C` ai bordi): ≈ **280%**.
  - Testo corpo `#2B1B16` in RGB: diventa un nero ricco in 4 colori ≈ **270–290%**, anche sul testo a 10 pt.
  - Limite IngramSpark: 240%.
- **Correzione:** conversione con limite TAC 240% (C5). I fondi scuri vanno ridefiniti in CMYK nativo, per esempio rosso scuro **0/100/90/45** (235%), come colore CMYK nel PDF/X e non come esadecimale RGB.

### A10. Testo piccolo e indici in quadricromia
- **Evidenza:** tutto il testo (corpo, indici delle tessere a 4 pt, note a 6,6 pt) è RGB, quindi stampato in 3–4 colori sovrapposti. Su inkjet POD un minimo fuori registro rende illeggibile il testo sotto i 7 pt.
- **Correzione:**
  - `--ink` → nero solo K (in RGB `#231F20`, mappato a 0/0/0/100 in conversione, opzione "preserva nero puro").
  - `--mute` → grigio K 70%.
  - Gli indici delle tessere in un solo canale dove possibile (Bam verde, Crak rosso 0/100/100/0, Dot blu 100/60/0/0).

### A11. Illustrazione di copertina a risoluzione insufficiente
- **Evidenza:**
  - Il ritaglio sorgente `front_user.webp` (1106 × 1422 px) è largo **950 px** e viene posato su 5,10" (490 px CSS): **186 ppi reali**.
  - `piece(scale=2)` + LANCZOS + UnsharpMask lo portano a 1900 px, quindi `pdfimages` dice 372 ppi, ma il dettaglio è quello di 186.
  - La sorgente è WebP con perdita; in più ci sono 2 nuvole raster con SMask sfumata.
- **Correzione:**
  - Ottenere la sorgente a ≥ 1530 px di larghezza per quell'area (300 ppi su 5,1"), oppure ridisegnare le tessere della copertina in vettoriale (`tiles.py` lo fa già per la quarta).
  - Togliere l'UnsharpMask: aggiunge aloni visibili in stampa.

### A12. Pagine di parte e copertina su carta 50# Standard Color
- **Evidenza:**
  - Pagine 10, 69, 106 con copertura piena di rosso scuro.
  - Le fonti sulla Standard Color 50# (inkjet) segnalano ondulazione e trasparenza con copertura alta.
- **Correzione:**
  - Scegliere **Premium Color 70#** (dorso ≈ 0,387" per 146 pp, da confermare sul template).
  - Oppure ridurre le pagine di parte a una fascia colorata su fondo bianco.

---

## MEDIA

1. **Marker invisibili nel livello testo (`§S0§`, `§H12§`… su 130+ pagine).**
   - **Evidenza:** `pdftotext` li estrae (pp. 5–145): `.marker { font-size:1px; color:transparent; position:absolute }`. Sporcano ricerca, copia e incolla e la futura conversione ebook, e generano un ExtGState trasparente su quasi ogni pagina (C5).
   - **Correzione:** dopo la misurazione delle interruzioni in `build.py`, fare un secondo render senza marker (`html.replace(marker, "")`), oppure usare `data-` attributi e `getBoundingClientRect` via Playwright.
2. **Box divisi tra due pagine con fondo vuoto.**
   - **Pagine:** 26/27, 37/38, 51/52, 58/59, 75/76, 88/89, 99/100, 117–121, 124/125.
   - **Evidenza:** il drill si spezza (`.drill { break-inside: auto }`) e lascia una coda gialla vuota fino a ~140 pt (p. 120: 1/4 di pagina gialla vuota, p. 37: ~100 pt).
   - **Correzione:** `.drill > ol > li, .drill .q { break-inside: avoid; }`, `.drill { box-decoration-break: clone; -webkit-box-decoration-break: clone; padding-bottom: 6pt; }` e nessun riempimento di altezza.
3. **Tabella del Glossario spezzata male (pp. 132–133).**
   - **Evidenza:** a fondo pagina la tabella resta aperta (bordo inferiore e laterali tagliati), con ~20 pt di cella vuota.
   - **Correzione:** `tr { break-inside: avoid; }`, `table { overflow: visible; border-radius: 0 }` sulle tabelle lunghe, intestazione ripetuta con `thead { display: table-header-group }` (già presente).
4. **Liste markdown non interpretate dentro "The Rule".**
   - **Pagine:** 54 ("A Joker can never be used: - as a single tile … - in a pair") e 85 ("Call when all of these are true: - You've committed… - The call…").
   - **Correzione:** nel parser di `build.py` lasciare una riga vuota prima della lista dentro i box, o interpretare il contenuto con il markdown a blocchi.
5. **Titoli dei Drill con doppi due punti.**
   - **Evidenza:** "DRILL: 1: TILE RECOGNITION" e così fino a "DRILL: 13". Anche "DRILL: A: FIND YOUR HAND" e "DRILL: PART 1: RULES".
   - **Correzione:** in `build.py` la label va composta come `f"✎ Drill {n}: {title}"`, senza il ":" dopo "Drill" quando segue un numero o una lettera.
6. **Indice incompleto e su due pagine.**
   - **Evidenza:** le pagine di parte (10, 69, 106) non hanno numero (`.toc-part .pg { display:none }`). L'indice sfora a p. 4 con 3 righe.
   - I numeri di capitolo e delle sezioni finali sono **corretti**: verificati tutti e 21 contro l'apertura reale.
   - **Correzione:** mostrare i numeri delle parti e comprimere l'indice in una pagina (A2). Dopo A3 rigenerare l'indice: i numeri cambiano.
7. **Titolo incoerente.**
   - **Evidenza:** copertina e dorso "AMERICAN MAHJONG / FOR BEGINNERS"; frontespizio e metadati PDF "American Mahjong for Beginners!". IngramSpark confronta il titolo in copertina con quello dei metadati.
   - **Correzione:** decidere una forma (consiglio senza "!") e allineare `<title>`, frontespizio, metadati e copertina.
8. **TrimBox della copertina uguale alla MediaBox.**
   - **Evidenza:** `pdfinfo -box` sulla copertina dà Trim = Bleed = Media = 905,03 × 666.
   - **Correzione:** in `cover_wrap.py`, `pg.trimbox = [9, 9, TOTAL_W*72-9, TOTAL_H*72-9]` e `bleedbox = mediabox`.
9. **Testo in negativo troppo piccolo in quarta.**
   - **Evidenza:** `.foot span` è a 6,2 pt Montserrat 600, bianco all'85% di opacità su rosso scuro (la riga di non affiliazione alla NMJL, che è una clausola legale).
   - **Correzione:** 7,5 pt, peso 700, opacità 1.
10. **Palette delle aperture non coerente con il tema "Imperial".**
    - **Evidenza:** i blob menta `#E3F0E6`, pesca e lilla delle aperture e il box "Key Idea" verde `#E3F6EC` vengono dal tema precedente. Accanto al rosso/oro di parti e copertina sembrano un altro libro.
    - **Correzione:** `--mint: #F6E7C8` (crema oro), `.key` in rosso chiaro o crema, `--peach` più caldo.
11. **Gerarchia dei box eccessiva.**
    - **Evidenza:** 9 stili (habit, trap, key, tip, rule, example, drill, check, qref) più pcard e pcard mini. Habit, trap e check usano tre rosa quasi indistinguibili (`#FBEDE8`, `#FFE9E4`, gradiente `#FBEDE8→#FFE9DE`).
    - **Correzione:** al massimo 3 famiglie cromatiche. Trap con fondo bianco e bordo rosso pieno; check su crema e bordo tratteggiato; habit resta rosa.
12. **Codice colore rosso/verde della Practice Card.**
    - **Evidenza:** l'appartenenza a un seme è affidata solo al colore (`#1E9E5A` / `#E0383E` / `#2C6FD6`). Per lettori con deuteranomalia, e su inkjet 50#, rosso e verde si avvicinano.
    - **Correzione:** aggiungere una seconda codifica: sottolineatura o corsivo per il 2° colore, oppure un piccolo indice ¹ ² ³ dopo ogni gruppo.

---

## BASSA

1. **Caselle di spunta senza spazio.** Pagine 8, 19, 27, 38, 45, 52, 59, 68, 76, 83, 89, 94, 100, 105: "☐I can…". `content: "☐  "` viene collassato. Correzione: `.check li::before { content: "☐"; margin-right: 5pt; }` con `padding-left` e rientro sospeso.
2. **Glifi di fallback DejaVu.** ☐ ✔ ★ → ▶ ✎ ♥ arrivano da DejaVuSans (vedi `pdffonts`): due disegni diversi accanto a Montserrat e Inter. Correzione: icone SVG inline coerenti.
3. **Etichetta "§ THE RULE".** Il simbolo § si legge come "paragrafo di legge". Correzione: sostituirlo con un'icona (sigillo o martelletto) o toglierlo.
4. **Capitalizzazione nell'indice.** "Part ONE · Foundations" mescola maiuscolo e misto. Correzione: "Part One · Foundations", oppure tutto maiuscolo con `letter-spacing`.
5. **Sbavatura nell'intestazione di tabella.** A p. 97, in alto a destra, il rosso dell'intestazione esce dall'angolo arrotondato (artefatto `overflow:hidden` + `border-radius` in stampa Chromium). Correzione: `th:last-child { border-top-right-radius: 12px; }` e `th:first-child { border-top-left-radius: 12px; }` invece di `overflow:hidden`.
6. **Folio fuori centro.** È centrato sul blocco testo, non sulla pagina: ±0,1" tra recto e verso, e su p. 36 ancora diverso. Accettabile, ma uniformarlo dopo A6.
7. **Pagina vuota prima della prima apertura.** p. 2 (copyright) ha il blocco testo spinto a 4,6" (`.copyright { padding-top: 4.6in }`). Va bene, ma con l'abbondanza (C1) ricalcolare: `padding-top: 4.725in`.
8. **Metà inferiore delle aperture.** In tutte le 16 aperture la metà inferiore è vuota con un blob tagliato: struttura sempre identica, che si legge come un template non finito. Correzione: spostare il riquadro "In this chapter" più in basso (`.learn { margin-top: 1.4in }`), oppure inserire una tessera grande o una citazione.

---

## Checklist di uscita (in ordine di lavorazione)

1. Mettere a posto i font: Inter statico, niente Type 3 (C4).
2. Togliere i marker dal render finale (M1) e le trasparenze (C5).
3. Sistemare la paginazione: A1, A2, A3, A4, M2, M3, M4, C7, poi rigenerare l'indice.
4. Rendere l'interno a 6,125 × 9,25 con TrimBox per pagina (C1), arrivando a un numero di pagine **pari** (C2).
5. Convertire in PDF/X-1a, TAC 240%, nero solo K (C5, A9, A10).
6. Scegliere la carta (A12), scaricare il template IngramSpark con l'ISBN e impostare il dorso dal template (C3).
7. Copertina: barcode reale (C6), cornici fuori dalla zona di tolleranza (A8), illustrazione a 300 ppi reali (A11), TrimBox (M8), titolo allineato (M7).
8. Preflight Acrobat "PDF/X-1a" su entrambi i file: zero errori prima del caricamento.
