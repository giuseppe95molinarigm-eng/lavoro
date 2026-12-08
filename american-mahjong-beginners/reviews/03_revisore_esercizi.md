# Revisione esercizi e chiave delle risposte — "American Mahjong for Beginners!"
Revisore: Dev (QA esercizi). Ho risolto ogni problema da solo, poi l'ho confrontato con la chiave in `manuscript/250_answers.md`. Fonte della carta: `design/card.py`. Non ho modificato nessun file del libro.

## Verdetto (3 righe)
1. NON va in stampa così: 1 risposta sbagliata (Cap. 15, D4) e 1 domanda d'esame che mostra tessere impossibili (Esame Q14: cinque 1 Bam e cinque 2 Crak reali).
2. Altre 5 voci tra ambigue e incomplete (Drill 11 Q2 e Q4, C2, A10, A5), per cui un lettore che risponde bene verrebbe segnato come sbagliato.
3. Il conteggio di 190 problemi è esatto, la numerazione della chiave corrisponde al 100% e tutti i Fit Count calcolati corrispondono tranne dove indicato.

## Conteggio problemi
| Blocco | Domande | Risposte in chiave |
|---|---|---|
| Drill 1 | 10 | 10 |
| Drill 2 | 8 | 8 |
| Drill 3 | 12 | 12 |
| Drill 4 | 10 | 10 |
| Drill 5 | 10 | 10 |
| Drill 6 | 10 | 10 |
| Drill 7 | 8 | 8 |
| Level 2 Test | 15 | 15 |
| Drill 8 | 8 | 8 |
| Drill 9 | 10 | 10 |
| Drill 10 | 8 | 8 |
| Drill 11 | 8 | 8 |
| Drill 12 | 8 | 8 |
| Drill 13 | 6 | 6 |
| Cap. 15 A/B/C/D | 12+5+6+6 = 29 | 29 |
| Cap. 16 Esame | 30 | 30 |
| **Totale** | **190** | **190** |

L'indicazione "190 practice problems" (`design/cover.py`, `cover2.py`, `cover_final.py`, `cover_wrap.py`, `PIANO_LIBRO.md`) è **corretta**, se si contano Level 2 Test ed Esame Finale come problemi. Ho escluso le checklist `:::check` e il riquadro dimostrativo `:::drill` in "How to Use" (0 domande). Nessuna risposta manca o è fuori posto.

Conteggio tessere: ogni rack del Cap. 15 sezione A/B è di 13 tessere. I rack di C1, C2, C4 e C6 sono di 14 tessere. Tutte le mani "Name this hand" sono di 14 tessere. Ho verificato in automatico ogni token `{{tiles/rack/itiles}}`: le sole violazioni del limite di 4 copie o di 8 Jolly/Fiori sono Esame Q14 e la figura del Cap. 6 (vedi sotto).

---

## CRITICA

### C-1. Cap. 15, Sezione D, D4 — risposta sbagliata
- Domanda: "You need a kong of 5 Dots. You hold one 5 Dot and one Joker. **Three 5 Dots are visible in the discards.** Can you still finish the kong?"
- Chiave: "Only just: one 5 Dot is left, and you need two more tiles. Consider switching."
- Soluzione: 1 (in mano) + 3 (scarti) = 4. **Non resta nessun 5 Dot reale.** Il kong (5D + J + ? + ?) si può chiudere solo con **altri due Jolly**. Il testo è stato copiato dal Drill 11 Q4, dove il giocatore non possedeva la tessera, e la risposta non è stata adattata. La domanda contraddice anche l'Habit #11 ("Count to four").
- Correzione (opzione A, cambio la domanda e tengo la risposta): "You need a kong of 5 Dots. You hold one 5 Dot and one Joker. **Two** 5 Dots are visible in the discards. Can you still finish the kong?" La chiave resta invariata.
- Correzione (opzione B, tengo la domanda e cambio la risposta): "**Barely, and only with Jokers.** Your 5 Dot plus three in the discards = all four. You need two more Jokers. Switch hands."

### C-2. Cap. 16 Esame, Q14 — tessere impossibili
- Domanda: "Name this hand: {{itiles: 1B 1B 1B 1B 1B / 2C 2C 2C 2C 2C / 3D 3D 3D 3D}}"
- Problema: mostra **cinque 1 Bam e cinque 2 Crak reali**. Il set ne contiene 4. Il libro stesso insegna (Cap. 3, key box): "a quint always needs at least one Joker". Nell'esame finale questo è un errore grave, che un lettore attento segnala subito.
- Soluzione: la risposta Q-1 è giusta, ma la figura no.
- Correzione: `{{itiles: 1B 1B 1B 1B J / 2C 2C 2C J J / 3D 3D 3D 3D}}` (14 tessere, 3 Jolly). La risposta "Q-1." resta invariata.

---

## ALTA (ambigue o chiave troppo restrittiva)

### A-1. Drill 11, Q4 — dato mancante
- Domanda: "You need a pung of 7 Dots and have one Joker. Three 7 Dots are visible on the table. Can you still finish the pung?"
- Chiave: "Only just. One real 7 Dot is left. You need two more tiles: that last 7 Dot or Jokers."
- Problema: la domanda non dice quanti 7 Dot hai in mano. La risposta presuppone zero. Se ne hai uno, i 7 Dot sono tutti visibili e la risposta cambia. "Only just" non risponde in modo verificabile a una domanda sì/no.
- Soluzione (con 0 in mano): 3 visibili, ne resta 1. Pung = J + 2 tessere tra l'ultimo 7D e i Jolly. Possibile ma difficile.
- Correzione della domanda: "You need a pung of 7 Dots. You hold **no 7 Dots** and one Joker. Three 7 Dots are visible on the table. Can you still finish the pung?" Correzione della chiave: "**Yes, but barely.** Only one real 7 Dot is left. You need two more tiles: that last 7 Dot and/or Jokers. Consider switching."

### A-2. Drill 11, Q2 — domanda al singolare, risposta doppia
- Domanda: "An opponent has exposed a quint of 1 Bams (with Jokers). Which hand are they probably playing?"
- Chiave: "Q-1 or Q-2."
- Soluzione: entrambe sono possibili (Q-1 con 1-2-3; Q-2 con il numero 1). Un quint di 1 non permette di distinguerle. "Which hand… probably" spinge a una sola risposta.
- Correzione della domanda: "Which **two** hands could they be playing? What should you watch for?" La chiave resta invariata.

### A-3. Cap. 15, C2 — chiave troppo restrittiva
- Domanda: T-1 in Bams. Rack 3B×3, 6B×2, 9B×3, GD×2, 7C, 1D, N, J. Esposizione avversaria 7C 7C J.
- Chiave: "…You're now 2 tiles away: two Green Dragons (or Jokers)."
- Soluzione: dopo lo scambio hai 2 Jolly. Dopo lo scarto (1D o N) i buchi sono quattro: 666 (1), 9999 (1), DDDD (2). I due Jolly ne coprono due qualsiasi. Ti servono **due tessere qualsiasi tra 6B, 9B, GD, GD** (oppure Jolly), non per forza due Draghi Verdi. Fit Count 12, 14-12 = 2: il numero è giusto, la composizione no.
- Correzione della chiave: "Swap your 7 Crak for the Joker in the exposure, then discard the 1 Dot (or the North). You're now 2 tiles away: your two Jokers cover two of your four gaps, so any two of 6 Bam, 9 Bam, Green Dragon, Green Dragon (or more Jokers) finish the hand."

### A-4. Cap. 15, A10 — elenco delle tessere mancanti incompleto
- Domanda: rack 5B×4, 5C 5C 8C, 5D×3, F F, J. "Which tiles are you still missing?" (la domanda è implicita dal formato; la chiave risponde).
- Chiave: "L-1 with 5s, Fit Count 12. You need two more Flowers (or Jokers)."
- Soluzione: buchi FFFF (2) + 5555 Dots (1) = 3. Il Jolly ne copre uno. Mancano **due tessere tra Fiore, Fiore e 5 Dot**. Se il Jolly va nei Fiori, ti servono un Fiore e un 5 Dot. Fit 12 corretto.
- Correzione della chiave: "L-1 with 5s, Fit Count 12. You have three gaps (two Flowers and a 5 Dot) and one Joker, so you need any two of: Flower, Flower, 5 Dot (or Jokers)."

### A-5. Cap. 15, A5 — seme arbitrario presentato come obbligato
- Chiave: "Y-2, Fit Count 11. You need a Soap, a 2 Crak, and a 6 Dot (any of them can be a Joker)."
- Soluzione: 6666 Dots (3), 000 (2), 2B×3 e 2C×3, uno come pung 222 e l'altro come kong 2222 = 11. Il kong si può mettere in Bams o in Craks, quindi il quarto 2 può essere **un 2 Bam o un 2 Crak**. Chi risponde "2 Bam" ha ragione.
- Correzione della chiave: "…You need a Soap, a 6 Dot, and a fourth 2 in whichever suit (Bam or Crak) you choose for the kong (any of them can be a Joker)."

---

## MEDIA

### M-1. Cap. 15, C4 — "dead hand" usato con due significati, e rack di 14 tessere non dichiarato
- Chiave: "Your hand is dead: only one 3 Crak is left and you need two. Switch to T-2…"
- Problema 1: nel Cap. 7 "dead hand" è una **penalità**: smetti di giocare e paghi comunque. Qui (e nel Cap. 11 e nell'Esame Q26) indica una mano impossibile da completare. Un principiante può pensare di dover smettere di giocare.
- Problema 2: il rack è di 14 tessere (3B×4, 3D×3, F×4, 6C, 9D, J) e la chiave dice "Discard a 3 Dot", ma la domanda non dice "You've just drawn your 14th tile", a differenza di C1, C2 e C6.
- Ho verificato la soluzione: T-2 (FFFF, 3333 Bams, 66 Craks, 9999 Dots) = 4+4+1+1+J = 11, il migliore. L-1 con il kong di 3 Crak richiederebbe tre Jolly. Risposta corretta nella sostanza.
- Correzione della domanda: aggiungere "You've just drawn your 14th tile." Correzione della chiave: "**Your L-1 can no longer be finished** (not a 'dead hand' in the penalty sense): only one 3 Crak is left and you need two…". Uniformare anche Drill 11 (habit) ed Esame Q26: "that hand can't be finished".

### M-2. Drill 4, Q9 — spiegazione fuorviante (dimentica la mano migliore)
- Domanda: rack 1D 3D 5D 7D 7D 9D / 2C 8C / GD / E / F F F. Chiave: "2 Crak, 8 Crak, and East. Your odd Dots and Flowers point to O-1 or O-2…"
- Soluzione: P-1 in Dots = 1D,3D,5D,7D,7D,9D + FF = **8** (serve una coppia di Soap). O-1 in Dots = 6. O-2 = 5 (FFF + un 1 o 9 + GD). La mano che "usa i Fiori" con il miglior fit è P-1, non O-2. I tre tiles da passare restano giusti.
- Correzione della chiave: "**2 Crak, 8 Crak, and East.** Your odd Dots and Flowers point to P-1 in Dots or O-1 in Dots; the Green Dragon could still be useful in O-2 or O-3."

### M-3. Drill 8, Q8 — "Green Dragons as the pair" senza averne
- Chiave: "O-2, Fit Count 8: 9s in Dots (9-9-9 + Joker), 1s in Craks, Green Dragons as the pair, three Flowers."
- Soluzione: FFF (3) + 9D×3 (3) + J (1) + 1C (1) = 8. Il rack **non contiene Draghi Verdi**: la coppia GD manca del tutto e il Soap del rack non entra. Il numero è giusto, ma la frase si legge come se i GD fossero in mano.
- Correzione della chiave: "O-2, Fit Count 8: three Flowers, 9s in Dots (9-9-9 + Joker), the 1 Crak. The pair must be Green Dragons (Bams is the third suit), and you hold none yet; your Soap and your 1 Dots can't be used, because the 1s and 9s must be in **different** suits."

### M-4. Figura Cap. 6 — 9 Jolly in un'immagine
- `{{tiles@32: 5C 5C J / 3D J J J / J J J J J :: All legal…}}` mostra **9 Jolly**: il set ne ha 8. La didascalia dice "All legal".
- Correzione: `{{tiles@32: 5C 5C J / 3D J J J / 6B J J J J :: All legal: a pung with one Joker, a kong with three, and a quint with four.}}` (8 Jolly). In alternativa, separare in due figure.

### M-5. Drill 2, Q8 — la risposta richiede una regola mai insegnata
- Chiave: "Say so right away… (usually by drawing the missing tile from the wall)."
- Problema: il Cap. 2 dice solo di contare le tessere. Non spiega come si corregge il conteggio prima del Charleston.
- Correzione: aggiungere nell'Habit #2 del Cap. 2: "If your count is wrong, say so before the Charleston: the table will fix it, usually by having you draw the missing tile (or return the extra one)."

### M-6. Fit Count incoerente nel testo del Cap. 9 (esempio guidato)
- Testo: "Your missing tiles (one 2, three 4s, one 6, one 8 Bam) are all gaps…" Sono 6 tessere, ma con Fit Count 9 ne mancano 14-9 = **5**: il Jolly copre un buco.
- Correzione: "Your six gaps (one 2, three 4s, one 6, one 8 Bam) are all in pungs and kongs; your Joker fills one, so you're 5 tiles away, and Jokers can fill any of the rest."

---

## BASSA

- **B-1. Cap. 15, D5:** "You hold **the last** 6 Bam." Esposizione 6B 6B J + il tuo = 3 reali: il quarto è ancora in giro. Correzione: "You hold a 6 Bam" oppure aggiungere "the fourth 6 Bam is in the discards".
- **B-2. Drill 12, Q8:** la chiave dice "four Flowers", ma la domanda non esclude che FFFF sia già esposto. Correzione della chiave: "**5 Craks and Flowers.** They still need the pair of 5s (Craks) and their Flowers (unless FFFF is already exposed)."
- **B-3. Cap. 15, A11:** la chiave dice "Pass 4 Crak, 6 Crak, North first", ma poi "The Green Dragon fits neither". Correzione: "Pass any three of 4 Crak, 6 Crak, North, Green Dragon." Verifica: P-1 in Dots 9, O-1 in Dots 8: corretti.
- **B-4. Cap. 15, B1:** la chiave esclude i Fiori senza dirlo (sono una coppia, e T-2 usa FFFF). Aggiungere: "Keep the Flowers: passing both would pass a pair, and T-2 (your backup) uses them."
- **B-5. Cap. 15, A6:** "E-1 and E-4 only reach 6." Anche Y-1 (2026 in Dots + FF) arriva a 6. Correzione: "E-1, E-4 and Y-1 only reach 6." P-2 = 8 confermato.
- **B-6. Drill 8, Q1** è identico al rack dell'esempio svolto nel Cap. 8 (stessa soluzione, R-1 Fit 9), quindi non verifica nulla. Sostituire con, per esempio, `{{itiles: 2C 3C 3C 4C 4C 5C 6C / 7D 9D / E / F F / J}}`. Soluzione: R-1 in Craks 2-6 = 2,3,3,4,4,5,6 + J = 8. Pass any three of 7 Dot, 9 Dot, East, Flower (o i due Fiori separatamente).
- **B-7. Esame Q24** riporta il rack e i Fit Count dell'esempio del Cap. 8 e dà già i numeri nel testo. Rimuovere "P-2 has a Fit Count of 10, E-4 has 11" e lasciare "Which do you choose, P-2 or E-4, and why?".
- **B-8. Self-assessment (How to Use):** "Take the **Level 2 Checkpoint** at the end of Chapter 7". Nel capitolo si chiama "Level 2 Test". Uniformare.
- **B-9. Cap. 14:** Day 16 = Section D, Day 18 = Section C. L'ordine è invertito rispetto al capitolo 15. Non è un errore di contenuto, ma confonde.

---

## Coerenza di Fit Count e punteggi del Mahj Ladder (verificata)
- Tutti i Fit Count della chiave sono stati ricalcolati: Drill 8 Q1–Q8, Cap. 15 A1–A12, B2, B3, C2, C4 e gli esempi dei Cap. 8–9. Corrispondono tutti. Le uniche imprecisioni sono nella descrizione delle tessere mancanti (A-3, A-4, A-5, M-3, M-6).
- Soglie Habit #9 (10+ stop / 8–9 a scelta / ≤7 continua) e soglie del courtesy pass (10+ → 0–1, 8–9 → 1–2, ≤7 → 3): coerenti con Drill 9 Q2–Q3, B3, B4 ed Esame Q19.
- Pagamenti (Drill 7 Q1–Q4, Esame Q9, C6): tutti corretti secondo la tabella del Cap. 7 (2× al discarder, 2× a tutti se self-drawn, valore raddoppiato prima se jokerless).
- "11 of the 25 hands use Flowers" (Cap. 9): verificato su `card.py` (Y-1, Y-3, E-2, L-1, L-2, R-3, O-2, W-2, T-2, P-1, P-2).
- Ladder: Shark = 85%+. L'esame dice "26 or more (85%+)": 26/30 = 86,7%, 25/30 = 83,3%, quindi coerente. Level 2 Test: 12/15 (80%) coerente con il testo del Cap. 7.

## Risposte verificate corrette (nessun rilievo)
Drill 1 (1–10), Drill 2 (1–7), Drill 3 (1–12), Drill 4 (1–8, 10), Drill 5 (1–10), Drill 6 (1–10), Drill 7 (1–8), Level 2 Test (1–15), Drill 8 (2–7), Drill 9 (1–10), Drill 10 (1–8), Drill 11 (1, 3, 5–8), Drill 12 (1–7), Drill 13 (1–6), Cap. 15 A1–A4, A7–A9, A12, B2–B5, C1, C3, C5, C6, D1–D3, D6, Esame 1–13, 15–30.
