# Revisione 01: la lettrice principiante ("Margaret")

**Persona:** Margaret, 67 anni, insegnante di scuola media in pensione, Florida. Non ha mai giocato a nessun tipo di mahjong. Le sue amiche hanno appena formato un gruppo del martedì e lei vuole sedersi al tavolo senza fare brutte figure. Legge lentamente, con la matita in mano, e le dà fastidio sentirsi stupida.
**Materiale letto:** manoscritto completo (010–250), `design/card.py`, PDF interno (145 pp.). Ho guardato da vicino le pp. 1–68 e un campione delle pp. 70–139.

---

## Verdetto (3 righe)

1. La parte sulle regole (capp. 1–7) è chiara nell'insieme. Però la lettrice tipo non riesce a leggere le cose più importanti: i numeri negli angoli delle tessere, le note della Practice Card a 6,6 pt e le didascalie grigie in corsivo a 8,4 pt.
2. Ci sono buchi pratici proprio nei punti in cui Margaret sarà al tavolo vero: chi fa East nella prima partita, da dove e in che direzione si pesca, cosa fare con 3 o 5 giocatori. In più la "prima partita completa" salta dei turni e la confonde.
3. Diverse contraddizioni interne minano la fiducia: la regola dei Dragoni non funziona per W-2, W-3 e Q-2; la parola "dead" ha quattro significati; "Say Call! first" convive con "slow to call"; il piano di 30 giorni dice "senza set" ma serve un set. Il tono "strong players vs. beginners" la fa sentire giudicata.

---

## Problemi, in ordine di gravità

### CRITICA

**1. I numeri negli angoli delle tessere sono illeggibili, eppure il libro dice di usarli.**
- *Dove:* 030_ch01.md, "1. The Three Suits" / "Craks (Characters)" (PDF pp. 13–14). Il problema si ripete in tutte le figure e soprattutto nelle `{{itiles}}` dei drill (pp. 18, 37–38, 45, 75–76).
- *Problema:* il testo dice "Look for the small number in the top corner of each tile", "just use the number in the corner", "Only the 1 Bam (bird) and the Craks need the corner number". In `tiles.py` però l'indice d'angolo è `font-size="11"` su una tessera larga 60. Stampato a `tiles@36` misura circa 5 pt; nelle tessere inline dei drill circa 3,5–4 pt. Nel PDF si vede solo un puntino colorato.
- *Perché conta:* per i Craks il libro le toglie l'unico strumento che le dà, perché le dice di non leggere il carattere cinese. Nei drill 1.9, 3.9, 8.x e nella sezione A del cap. 15 non riesce a distinguere 6C da 8C, né 8B da 9B o 5D da 7D. Fallirà gli esercizi per colpa della stampa, non della sua comprensione.
- *Correzione:* portare l'indice d'angolo ad almeno 18–20 unità del viewBox, in grassetto e ad alto contrasto, per tutti i semi. Fissare una dimensione minima delle tessere inline (almeno `@30`). In alternativa aggiungere sotto ogni fila di un drill la trascrizione testuale ("2C 4C 6C 8C…").

**2. La Practice Card ha note e legenda a 6,6 pt grigio chiaro.**
- *Dove:* 050_ch03.md, "The Practice Card" (PDF p. 36). In `book.css` le righe 165–167 impostano `.pcard.full .cnote { font-size: 6.6pt }` e `.pcard-foot { font-size: 6.6pt }`, in colore `--mute`.
- *Problema:* il libro chiama la carta "the most important object at the table" e chiede di tenerla "close while you read". Proprio le note che decidono come si gioca la mano ("Dragons match the 3rd suit", "Any 2 Dragons", "Kongs of the other 2 Dragons") sono il testo più piccolo e pallido del libro. La legenda in fondo ("Jokers never in singles or pairs", "0 = Soap") è altrettanto minuscola.
- *Perché conta:* una lettrice di 67 anni non legge 6,6 pt grigio su crema. La carta serve a quasi ogni drill dal cap. 3 al cap. 16.
- *Correzione:* stampare la carta su due pagine affiancate, con note ad almeno 9 pt in nero. Ristamparla anche in fondo al libro come pagina da staccare o fotocopiare (vedi n. 19).

### ALTA

**3. Il corpo del testo e le didascalie sono piccoli per il pubblico del libro.**
- *Dove:* tutto il libro. In `book.css`: `body 10.2pt`, `.box 9.7pt`, `.tcap 8.4pt` corsivo grigio, `.qref 9pt`, tabelle 9.3pt.
- *Problema:* le didascalie spiegano le figure ("A sorted rack. Each Dragon sits beside its suit…"), ma sono in corsivo grigio a 8,4 pt, il formato più faticoso da leggere.
- *Perché conta:* il libro è venduto da Barnes & Noble a un pubblico in gran parte over 60. Margaret dovrà usare la lente.
- *Correzione:* corpo almeno 11,5–12 pt, box almeno 11 pt, didascalie almeno 10 pt in tondo con colore scuro. Il formato 6×9 ha spazio: molte pagine sono mezze vuote (vedi n. 33).

**4. Chi fa East nella prima partita? Il libro non lo dice mai.**
- *Dove:* 040_ch02.md, "Who Sits Where" (PDF p. 21).
- *Problema:* il libro spiega solo che "At the end of each game, the role of East moves one seat to the right". Non dice come si sceglie East all'inizio (di solito si tira il dado e il punteggio più alto fa East) né come si sceglie il posto.
- *Perché conta:* è la prima domanda che Margaret dovrà affrontare al tavolo del martedì, prima ancora di costruire il muro.
- *Correzione:* aggiungere un paragrafo "Choosing the first East": ognuno tira i dadi, il più alto è East, gli altri si siedono in ordine verso destra. Indicare che è un'usanza della casa da chiedere.

**5. Il muro, la rottura e la pesca restano astratti: mancano la direzione e una figura.**
- *Dove:* 040_ch02.md, "Step 3: Roll the Dice", "Step 4: Deal the Tiles", "Where the Game Draws From" (PDF pp. 23–26).
- *Problema:*
  - (a) La figura del muro (p. 23) mostra tessere in una sola fila, anche se il testo dice "2 high". Non mostra né da quale lato della rottura si prende né in che verso si procede intorno al quadrato.
  - (b) Non si dice cosa succede alle 7 o 9 pile a destra della rottura (sono la fine del muro).
  - (c) "takes the next tile from the wall, continuing from where the deal ended": il libro non dice in che direzione si prosegue, né che cosa fare quando finisce il muro di East e si passa al muro successivo, né quale sia.
  - (d) "The East 'jump'": "East takes the top tile from the first stack and the top tile from the third stack" senza nessuna figura. Per una principiante è incomprensibile.
- *Perché conta:* è il passaggio più manuale del gioco, e chi non ha mai visto una partita non riesce a ricostruirlo dalle sole parole. È proprio il momento in cui Margaret teme di fare brutta figura.
- *Correzione:* una figura in sequenza con muro a 2 piani visto dall'alto, frecce numerate (rottura → East prende 2 pile a sinistra → South…) e una freccia che indica il verso di pesca lungo il quadrato. Aggiungere una frase sul passaggio da un muro all'altro e una mini-figura per il "jump".

**6. La "prima partita completa" salta dei turni e la confonde sull'ordine di gioco.**
- *Dove:* 090_ch07.md, "Your First Complete Game", Turn 2–Turn 4 (PDF pp. 64–65).
- *Problema:* Margaret è South e chiama il 6 Dot scartato da Bea (West). Il testo dice: "Play continues with the player on your right, West." Ma West ha appena giocato. È corretto per la regola, ma il libro non spiega che North ed East perdono il turno e che West rigioca. Subito dopo, "Turn 3: Cleo (North) exposes a pung of North Winds" non dice quale scarto ha chiamato Cleo né di chi era. Poi "Turn 4: You draw" salta il turno di Ava (East). I "Turn 1–5" non sono veri turni.
- *Perché conta:* il capitolo promette "move by move", ma Margaret ripercorre l'ordine (East→South→West→North) e i conti non tornano. Penserà a un errore nel libro, oppure di non aver capito i turni (vedi "Not knowing whose turn it is").
- *Correzione:* rinominare in "Moment 1, 2…" oppure scrivere tutti i turni. Dopo la chiamata aggiungere una nota esplicita: "North and East lose their turns. Bea (West) plays next because she sits on your right." Per Cleo scrivere: "Bea discards a North; Cleo calls it…".

**7. La regola dei Dragoni insegnata nel cap. 3 non funziona per W-2, W-3 e Q-2.**
- *Dove:* 050_ch03.md, "Dragons on the Card" (PDF p. 32) rispetto alla Practice Card (p. 36) e a `card.py`.
- *Problema:* la regola dice: "If the D is in a color that no number group uses, use the Dragon that matches the suit you didn't use." In W-2 (`FF DDDD NEWS DDDD`) e W-3 (`EEE WWW DDDD DDDD`) non ci sono gruppi numerici: i semi non usati sono tutti e tre, e la nota dice "Any 2 Dragons". In Q-2 (`NNNNN DDDD 77777`) il DDDD verde non ha nessun gruppo numerico verde, e la nota dice "any Dragon". La regola appena imparata produce risposte impossibili o sbagliate.
- *Perché conta:* il libro presenta la regola come assoluta ("its color tells you which Dragon"). Al primo caso che non torna Margaret perde fiducia nella regola e in sé stessa.
- *Correzione:* aggiungere un terzo punto: "If the hand has no number groups (Winds–Dragons section), the note tells you which Dragons: 'Any 2 Dragons' means any two different Dragons." Spiegare Q-2 in un esempio. Valutare anche di cambiare il colore dei D in W-2 e W-3, oppure indicarlo nella legenda.

**8. La parola "dead" ha quattro significati diversi.**
- *Dove:* 040_ch02.md Habit #2 ("dead hand"); 080_ch06.md "Rule 4: Discarded Jokers Are Dead" (p. 56); 140_ch11.md "Dead Tiles: Count to Four" e Habit #11 "that hand is dead" (p. 92); 190_ch15/250_answers C4 "Your hand is dead".
- *Problema:* nel cap. 7 "dead hand" significa che si smette di giocare e si paga comunque ("You stop playing"). Nel cap. 11 "that hand is dead. Switch to your second-best hand right away" significa invece che la mano è irrealizzabile e si continua a giocare con un'altra. "Dead Joker" e "dead tile" sono altri due sensi ancora.
- *Perché conta:* Margaret ha imparato la regola del cap. 7 e, leggendo l'Habit #11, può credere di dover smettere di giocare o di doverlo dichiarare al tavolo. È fuorviante.
- *Correzione:* riservare "dead" alla sola dead hand ufficiale. Per le tessere usare "gone" o "all four out"; per la mano irrealizzabile "impossible hand" o "a hand that can't be finished"; per il Joker scartato "a discarded Joker can't be called". Aggiornare anche il glossario.

**9. Gli elenchi puntati appaiono rotti dentro due box "The Rule".**
- *Dove:* PDF p. 54 (080_ch06.md, "Where Jokers go") e p. 85 (130_ch10.md, "When to call for an exposure").
- *Problema:* nella stampa si legge "A Joker can **never** be used: - as a single tile (like the N in NEWS, or the 2 in 2026) - in a pair" e "Call when all of these are true: - You've committed… - The call… - The group…". Il Markdown dell'elenco non è stato convertito e i trattini restano in linea.
- *Perché conta:* sono i box delle regole, quelli che il libro presenta come più importanti. Hanno un aspetto trascurato e si leggono male.
- *Correzione:* aggiungere una riga vuota prima dell'elenco dentro il blocco `:::rule`, oppure correggere il parser. Poi controllare nel PDF tutti i box con elenchi.

**10. La figura dei rack contraddice le didascalie e l'Habit #1: il Joker va a capo a sinistra.**
- *Dove:* PDF p. 17 (Habit #1), p. 25 (Step 5), p. 73 (cap. 8), pp. 116 e seguenti (cap. 15).
- *Problema:* la didascalia dice "Jokers sit at the far right", ma nel PDF il rack di 13 tessere va a capo e il Joker finisce da solo su una seconda riga, **all'estrema sinistra**. Un rack vero è una sola fila.
- *Perché conta:* Margaret è un'insegnante e controlla che figura e testo corrispondano. Qui l'immagine smentisce la regola che sta imparando.
- *Correzione:* ridurre la scala delle tessere nei `{{rack}}` di 13 o 14 tessere perché stiano su una riga (alcune già ci stanno, pp. 44 e 57), oppure andare a capo a destra.

**11. Il piano di 30 giorni dice "non serve un set", ma gli esercizi richiedono un set.**
- *Dove:* 180_ch14.md, intro e "The solo game" (PDF p. 108); 010_how_to_use.md "What You Need".
- *Problema:* "You don't even need a set: every exercise works with this book and a pencil." Il gioco in solitario però chiede di "deal yourself 13 tiles (… or by picking tiles from this book's pictures)… then draw and discard from a shuffled pile". Senza set non esiste nessun mucchio mescolato. Il Day 2 dice "Build a wall", il Day 5 "four dealt hands", il Day 17 "place 12 random tiles face up". Non viene spiegato come fare tutto questo con le figure.
- *Perché conta:* Margaret non ha un set (lo deve ancora comprare) e si blocca già al giorno 2.
- *Correzione:* offrire un'alternativa concreta senza set: un foglio stampabile con 152 tessere da ritagliare, oppure carte da gioco con una tabella di conversione, oppure rack già "pescati" in appendice. In alternativa dire con onestà: "Days 2, 5, 10, 12, 17, 20, 23, 26 need a set."

**12. Il libro non dice cosa fare se al tavolo non si è in quattro.**
- *Dove:* 040_ch02.md "Who Sits Where" e 160_ch13.md "House Rules to Ask About".
- *Problema:* "American Mahjong is played by four players." I gruppi del martedì sono spesso di 3 o di 5 persone. Il libro non accenna né al giocatore che resta fuori a turno né alle varianti a 3 (Charleston, dove si mette chi manca).
- *Perché conta:* è una situazione molto probabile alla prima serata, e Margaret non sa se deve aspettarsela.
- *Correzione:* un box "Three or five at the table?" di 4–5 righe, e una voce nella tabella delle house rules.

### MEDIA

**13. Nel cap. 4 l'esempio guidato viola subito l'Habit #4.**
- *Dove:* 060_ch04.md, "Your First Charleston, Step by Step" (PDF p. 44).
- *Problema:* l'esempio trova **una** sola mano ("E-2 fits beautifully") e passa le tessere. Subito sotto l'Habit #4 dice: "Never make your first pass until you've found **at least two hands**." Inoltre nel cap. 4 non è ancora stato insegnato come confrontare due mani (il Fit Count arriva al cap. 8).
- *Perché conta:* Margaret non sa quale delle due istruzioni seguire, e si chiede quale sarebbe la seconda mano dell'esempio.
- *Correzione:* nell'esempio nominare anche la seconda mano (per esempio E-1 in Bams oppure E-4) e mostrare che 3C, 7C e N non servono a nessuna delle due. In alternativa spostare l'Habit #4 al cap. 8.

**14. "Say Call! first and think second" contraddice "slow to call".**
- *Dove:* 070_ch05.md, tip "Don't be shy" (PDF p. 50), rispetto alla box learn del cap. 5 ("Why strong players are slow to call"), alla trap "Calling everything" dello stesso capitolo e al cap. 10 "When to Expose".
- *Problema:* nello stesso capitolo il libro dà due consigli opposti.
- *Perché conta:* Margaret non sa quale comportamento adottare al tavolo.
- *Correzione:* scrivere "Decide **before** the tile lands: know which tiles you'd call. When one of them comes, say 'Call!' right away."

**15. Il cap. 10 dice di chiamare solo per kong o quint, ma nel cap. 7 il libro chiama per un pung.**
- *Dove:* 130_ch10.md, "When to call for an exposure" ("The group is **hard to complete on your own**, like a kong or a quint"; "Call when **all** of these are true") rispetto a 090_ch07.md Turn 2 (chiamata per un pung di 6 Dot, al primo giro).
- *Perché conta:* l'esempio "modello" del libro viola la regola che il libro stesso dà più avanti, e Margaret non sa più se chiamare per i pung.
- *Correzione:* attenuare la regola del cap. 10 ("especially kongs and quints") oppure aggiungere nel cap. 7 una nota del tipo: "Here you're sure of your hand, so calling is fine."

**16. Il nero sulla carta non viene mai spiegato.**
- *Dove:* 050_ch03.md, "What the Colors Really Mean" (PDF p. 31). Nella carta `FFFF`, `NEWS`, `000` e `NN EE` sono in nero (`"k"` in `card.py`).
- *Problema:* il libro spiega verde, rosso e blu ("same color = same suit"), ma non dice che il nero indica tessere senza seme. Con la regola appena imparata Margaret può pensare che il nero sia un "quarto seme", o che `000` nero in Y-2 debba essere di un seme diverso.
- *Correzione:* aggiungere un punto alla regola: "Black groups (Flowers, Winds, Soaps used as zero) have no suit."

**17. Non è detto che Soap come zero vale in qualsiasi seme.**
- *Dove:* 030_ch01.md, "2. The Dragons" (p. 15): l'unico esempio è "2026 in Dots". Nella stessa pagina la tabella dice "White Dragon (Soap) goes with Dots".
- *Problema:* nel Drill 8.3 e in A12 il 2026 va fatto in Bams o in Craks con un Soap. Margaret ha imparato "Soap = Dots" e pensa che non si possa fare.
- *Correzione:* nel cap. 1 aggiungere: "As a zero, Soap works with **any** suit: 2026 in Bams is 2 Bam, Soap, 2 Bam, 6 Bam." Aggiungere anche una seconda figura.

**18. "Spaces separate the groups" non vale per 2026, NEWS e 112233.**
- *Dove:* 050_ch03.md, "Reading a Line, Step by Step", punto 1 (p. 30).
- *Problema:* in `2026`, `NEWS` (Y-1, Y-3, W-2) e `112233` (R-4) lo spazio non separa i gruppi: sono singoli o coppie scritti attaccati. Il libro non lo segnala.
- *Correzione:* aggiungere al punto 1: "Some 'groups' are really several singles or pairs written together: 2026 = four singles, NEWS = four singles, 112233 = three pairs."

**19. La carta è stampata una sola volta e non si può tenere accanto mentre si legge. La Quick Reference non basta.**
- *Dove:* 010_how_to_use.md ("Keep the Practice Card close while you read"), PDF p. 36; 230_quickref.md (pp. 135–136, "Keep this page open beside your rack").
- *Problema:* per i drill dei capp. 4–16 bisogna tornare continuamente a p. 36. La Quick Reference occupa due pagine e non contiene le cose che servono al tavolo: la regola dei colori, l'abbinamento Dragone–seme, "Soap = 0", il numero di tessere (13 o 14).
- *Correzione:* stampare la Practice Card anche in un'ultima pagina da staccare o fotocopiare (con il permesso esplicito di fotocopiarla). Ridurre la Quick Reference a una facciata e aggiungere "Reading the card" e "Dragons ↔ suits".

**20. Nessuna indicazione pratica su come procurarsi la carta ufficiale.**
- *Dove:* 210_official.md, "Getting the Official Card".
- *Problema:* il libro dice solo "published once a year, usually in April, by the National Mah Jongg League". Non spiega come ordinarla, né che di solito la si compra prima della prima serata, né che esiste una versione a caratteri grandi. Non spiega nemmeno che la carta vera ha un aspetto diverso dalla Practice Card (nessuna figura, nessun esempio).
- *Perché conta:* Margaret deve averla già il primo martedì, e con la vista che ha l'edizione a caratteri grandi le interessa davvero.
- *Correzione:* un paragrafo "How to get your card" (ordine postale o online, tempi, formato standard o grande). Aggiungere una descrizione, o una figura stilizzata, della carta vera con le differenze principali.

**21. Il drill 2.8 chiede una procedura che il capitolo non insegna.**
- *Dove:* 040_ch02.md Drill 2, Q8 ("you have 12. You're South. What should you do?"); risposta in 250_answers.md: "usually by drawing the missing tile from the wall".
- *Problema:* nel capitolo non c'è nessuna frase su come si rimedia a un conteggio sbagliato. L'Habit #2 dice solo che la mano può diventare dead.
- *Correzione:* aggiungere al testo di Habit #2: "If your count is wrong, say so before the Charleston; the table will fix it (usually you take the missing tile from the wall or return the extra one)."

**22. Chi decide che una mano è "dead", e come?**
- *Dove:* 090_ch07.md, "Dead Hands" (PDF p. 63).
- *Problema:* il libro non dice chi può dichiarare dead una mano, quando può farlo (per esempio un avversario che vede esposizioni impossibili), cosa si fa con le esposizioni di una mano dead, né se si possono prendere i Joker da quelle esposizioni.
- *Perché conta:* è la parte che mette più ansia a una principiante, perché riguarda il rischio di essere "squalificata".
- *Correzione:* 3–4 righe: "Another player may call your hand dead if… You must agree before… Your exposures stay on the table; (house rule) Jokers in them may / may not be exchanged."

**23. L'immagine del "turno normale" non spiega niente.**
- *Dove:* 070_ch05.md, "A Normal Turn" (PDF p. 47).
- *Problema:* la figura `X* / 4B 4B 6B 6B / 2C*` mostra una tessera coperta evidenziata, quattro Bams e un 2 Crak evidenziato. La didascalia dice "Draw a tile, rack it, then discard". Non si capisce né quale tessera è stata pescata né perché si scarta il 2C.
- *Correzione:* una sequenza a tre riquadri numerati (1 pesca: il muro con la freccia; 2 rack: la tessera inserita nel rack ordinato; 3 scarto: la tessera al centro, con la scritta "Two Crak!").

**24. Nell'esempio del cap. 9 i conti non tornano.**
- *Dove:* 120_ch09.md, "A Charleston, Pass by Pass", paragrafo "The Second Charleston?" (PDF p. 80).
- *Problema:* "Your missing tiles (one 2, three 4s, one 6, one 8 Bam)" fa 6 tessere mancanti. Ma con un Fit Count di 9 ne mancano 5, perché il Joker ne copre una. Margaret, che conta con la matita, ottiene due numeri diversi.
- *Correzione:* "You're 5 tiles away: you're missing one 2, three 4s, one 6 and one 8 Bam, and your Joker will fill one of those gaps."

**25. "Hold it until your turn" è contraddittorio.**
- *Dove:* 130_ch10.md, "Don't Discard the Tile That Frees a Joker" (PDF p. 87).
- *Problema:* si scarta sempre durante il proprio turno, quindi se Margaret sta per scartare quella tessera è già il suo turno e può fare lo scambio subito. La frase la fa dubitare di aver capito quando si può scambiare il Joker.
- *Correzione:* "If you're about to discard the real tile a Joker stands for, stop: swap it for the Joker instead, right now."

**26. Il glossario manca di termini che il testo usa.**
- *Dove:* 220_glossary.md.
- *Problema:* mancano "year hand", "run"/"consecutive", "like numbers", "waiting"/"on call", "stealing" (sinonimo di blind pass), "draw pile", "shelf", "natural tile" (p. 55, figura del Joker swap, mai definito), "self-picked", "jump", "Strong Player Habit", "Fit Count after Charleston". La voce "Dead tile" amplifica la confusione del n. 8.
- *Correzione:* aggiungere le voci. Togliere "natural" dalla figura (scrivere "Your real tile").

**27. Il tono "Strong players… Beginners…" è ripetuto fino a umiliare.**
- *Dove:* tutto il libro. Esempi: "Strong players count. Beginners hope." (p. 17); "Every new player mistakes it for a Flower at least once" (p. 13); "Beginners love the hands worth 50" (p. 75); "'I just need two more tiles!' says the beginner, for the tenth turn in a row… They weren't listening." (cap. 11); "Most beginners know half of them" (cap. 6); intro: "most of them lose… over years of losing".
- *Perché conta:* il libro si intitola "for Beginners!" e Margaret *è* la principiante di cui si parla. Dopo la decima volta si sente presa in giro proprio nel punto in cui ha più bisogno di incoraggiamento.
- *Correzione:* sostituire metà delle occorrenze di "beginners" con "it's easy to…" o "many players…". Mantenere il contrasto solo nelle box Trap. Togliere "Beginners hope".

**28. L'introduzione promette "how to win" a chi vuole solo non sfigurare, e l'autovalutazione usa gergo non ancora spiegato.**
- *Dove:* 010_how_to_use.md (PDF pp. 5, 8).
- *Problema:* "Most beginner books teach you how to play. **This one teaches you how to win.**" Il test iniziale chiede di "concealed or exposed", "call a discard", "exposure", "play defense". Il punteggio 6–8 rimanda alla "Level 2 Checkpoint", che nel libro si chiama "Level 2 Test". La promessa "Every chapter uses the same colored boxes, always in the same order" non è vera (l'ordine varia), e la box "Key Idea" viene descritta come "The Lesson".
- *Correzione:* aggiungere una frase rassicurante ("If none of these words mean anything yet, perfect"). Correggere il nome in "Level 2 Test". Togliere "always in the same order" e descrivere la Key Idea per quello che è.

**29. Non è chiaro quando seguire il piano di 30 giorni.**
- *Dove:* 010_how_to_use.md ("Fifteen minutes a day. The 30-Day Training Plan in Chapter 14 tells you exactly what to do each day") rispetto a 180_ch14.md (si trova nel livello 5 e il Day 1 dice "Reread Chapter 1").
- *Problema:* Margaret non sa se deve seguire il piano *mentre* legge (come lascia intendere l'introduzione) o *dopo* (come dice il cap. 14). Se va subito al cap. 14 trova riferimenti a cose non ancora lette.
- *Correzione:* nell'introduzione scrivere "Once you've read the book through, the 30-Day Plan…", oppure dare un piano breve per la prima lettura (un capitolo ogni 2–3 giorni).

### BASSA

**30. Habit #1 si contraddice da sola.**
- *Dove:* 030_ch01.md (p. 17).
- *Problema:* la sequenza "Bams → Craks → Dots → **Dragons** → Winds…" mette i Dragoni dopo i Dots, ma la riga seguente dice "put each Dragon right next to its matching suit".
- *Correzione:* "Bams + Green Dragon → Craks + Red Dragon → Dots + Soap → Winds → Flowers → Jokers".

**31. Nel cap. 7 si cita un habit che non esiste.**
- *Dove:* 090_ch07.md Turn 2 (p. 64): "(Habit: keep your Joker hidden)".
- *Problema:* non esiste un habit con questo nome. È la trap "Exposing Jokers too early" del cap. 6.
- *Correzione:* "(remember the Chapter 6 trap: keep your Jokers hidden)".

**32. Il Level 2 Test e il Drill 7 dipendono da elementi esterni alla domanda.**
- *Dove:* 090_ch07.md.
- *Problema:* il test chiede "Take it without looking back at the chapters", ma la Q13 ("What is hand Q-1 worth?") richiede la carta. La Drill 7 Q8 ("Ava was East. Who is East…?") ha come risposta "You. You were South", un dato che la domanda non contiene.
- *Correzione:* "You may use the Practice Card" (come nel Final Exam). Nella Q8 aggiungere "You were South in that game".

**33. Molte pagine sono quasi vuote mentre il testo resta piccolo.**
- *Dove:* PDF pp. 9, 19, 27, 35, 59, 68, 76, 113, oltre alle aperture di capitolo occupate per due terzi da decorazioni.
- *Problema:* lo spazio c'è e potrebbe servire per aumentare il corpo del testo (vedi n. 3). A p. 35 la carta salta alla pagina dopo e lascia una pagina con 4 righe.
- *Correzione:* rivedere l'impaginazione dopo aver aumentato i corpi.

**34. Le intestazioni non corrispondono agli elenchi.**
- *Dove:* 110_ch08.md, "Fit First, Flexibility Second, Value Third" (p. 74): l'elenco ha 4 punti e "Value" è il quarto. 150_ch12.md, "The Warning Signs" (p. 96): "two or more exposures" e poi "three exposures" come punti separati.
- *Correzione:* titolo "Fit, Flexibility, X over C, Value". Unire i due punti sulle esposizioni ("two exposures: be careful; three: they may be one tile away").

**35. Habit #11 è formulato in modo confuso.**
- *Dove:* 140_ch11.md (p. 92).
- *Problema:* "(or three are visible and you need two)" non dice se le tre visibili comprendono quella in mano a Margaret.
- *Correzione:* "If you need two of a tile and only one is still unseen, you can't finish that pair."

**36. Il ruolo dei Joker in Y-3 non è chiaro.**
- *Dove:* 160 Final Exam Q13 e 250_answers ("Y-3, P-1, P-2 (all singles and pairs)") rispetto a 090_ch07.md ("isn't a Singles and Pairs hand") e 080_ch06.md ("section P").
- *Problema:* Y-3 conta come mano "Singles and Pairs" ai fini del bonus jokerless? Il libro non lo dice.
- *Correzione:* una riga: "Y-3 can't use Jokers either, so no jokerless bonus."

**37. La figura dei due Joker regalati esagera.**
- *Dove:* 130_ch10.md (p. 85).
- *Problema:* la didascalia "hands two free Jokers to anyone holding a 7 Crak" è sbagliata: con un solo 7 Crak si prende un solo Joker.
- *Correzione:* "…can hand a free Joker to anyone holding a 7 Crak, and a second to anyone holding another."

**38. Ci sono piccole incoerenze nel piano e nel certificato.**
- *Dove:* 180_ch14.md e 200_ch16.md.
- *Problema:* nella Week 3 la sezione D (Day 16) viene prima della C (Day 18). Il Day 28 dice "Repeat Days 8 and 11 using the official card", ma il Day 11 sono le Practice Hands, che con la carta ufficiale non hanno soluzioni. Il certificato si intitola "Certified Strong Player" ma è timbrato "★ SHARK ★", anche se "Strong Player" è il livello 4.
- *Correzione:* invertire C e D. Al Day 28 scrivere "Repeat Day 8". Titolo del certificato "Certified Shark" oppure "Mahj Ladder Graduate".

**39. "About 50 winning hands" e la Practice Card ne ha 25.**
- *Dove:* 050_ch03.md, "What the Card Is" (p. 29).
- *Problema:* Margaret conta 25 righe e si chiede dove siano le altre.
- *Correzione:* "The official card has about 50 hands; the Practice Card has 25."

---

## Le 10 osservazioni principali (riassunto)

1. **CRITICA:** i numeri negli angoli delle tessere stampati (circa 3,5–5 pt) non si leggono, ma il libro dice di usarli per i Craks.
2. **CRITICA:** le note e la legenda della Practice Card sono a 6,6 pt grigio.
3. **ALTA:** il corpo del testo (10,2 pt) e le didascalie (8,4 pt, corsivo grigio) sono piccoli per un pubblico over 60.
4. **ALTA:** il libro non dice come si sceglie East nella prima partita.
5. **ALTA:** muro, rottura e pesca non hanno direzione né figura; l'East "jump" è incomprensibile.
6. **ALTA:** la "prima partita completa" salta dei turni (dopo la chiamata, Cleo, Ava) e confonde l'ordine di gioco.
7. **ALTA:** la regola dei Dragoni del cap. 3 fallisce su W-2, W-3 e Q-2.
8. **ALTA:** "dead" ha quattro significati, e il cap. 11 contraddice la "dead hand" del cap. 7.
9. **ALTA:** gli elenchi puntati sono rotti in due box "The Rule" (pp. 54, 85), e nei rack il Joker va a capo a sinistra mentre la didascalia dice "far right".
10. **ALTA:** il piano di 30 giorni dice "non serve un set" ma lo richiede. Manca anche la gestione dei tavoli da 3 o 5 giocatori.
