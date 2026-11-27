# Palla vs Palla

Gioco di battaglie tra palle per telefono, ispirato a *Ball VS Ball* di Roblox (progetto amatoriale, non affiliato). Scegli la tua palla, piazzala, mira: poi combattono da sole a colpi di abilità assurde.

**Gioca:** https://lionaardd.github.io/Palla/ (dopo aver attivato GitHub Pages, vedi sotto)

## Cosa c'è dentro

- **84 palle** con abilità diverse: dalla Supplex del Wrestler al Ferma tempo, dal Crafting alla Cellula che si moltiplica. Tutte nella sezione "Tutte le palle" in fondo alla pagina.
- **Modalità:** stesso telefono (2 giocatori), contro la CPU, online 1 contro 1 o 2 contro 2.
- **Draft:** 12 palle (14 nel 2v2), un veto a testa, poi scelte alternate fino a 5 palle a testa (6 per squadra).
- **Round:** scegli in segreto una palla della tua mano, piazzala nella tua metà dell'arena, mira e blocca. La palla che vince il round (nel 2v2 l'MVP) resta bloccata fino a fine partita. Tre cuori a testa.
- **Ruba una palla:** una volta per partita, dalla mano dell'avversario.
- **Fusione:** 5% di probabilità a round: ogni palla si fonde con un'altra della propria mano e prende entrambi i poteri.
- **Palla personalizzata:** nome, colore, simbolo disegnato col dito, fino a 2 poteri. Per salvarla la pagina simula 200 scontri: deve vincerne al massimo il 56%.
- **Timer:** a 1:00 l'arena si restringe, a 1:20 parte la morte improvvisa.
- **Spettacolo:** schermata VS, K.O. con replay al rallentatore, scritte sui colpi grossi, effetti sonori generati al volo.
- **Statistiche** salvate sul telefono: vittorie per palla e bilancio contro ogni amico.

## Giocare online

1. Chi ospita tocca **Online → Crea partita** e manda il codice di 4 caratteri agli amici.
2. Gli amici aprono lo stesso link, toccano **Online**, scrivono il codice ed entrano.
3. L'host sceglie **1 contro 1** o **2 contro 2** (servono 4 giocatori).

Il collegamento è diretto tra i telefoni (WebRTC tramite [PeerJS](https://peerjs.com/)): non serve nessun server né account. L'host fa da centro, quindi deve tenere la pagina aperta; se la chiude per sbaglio, nel menu compare **Rientra nella partita**.

Gli scontri sono simulati in modo deterministico su ogni telefono partendo dagli stessi dati (seed, palle, posizioni, mire), quindi tutti vedono la stessa partita; cuori e risultati li decide l'host.

## Pubblicare con GitHub Pages

1. Carica `index.html`, `README.md` e `.nojekyll` nella radice del repository.
2. Vai su **Settings → Pages**.
3. In **Build and deployment** scegli **Deploy from a branch**, branch `main`, cartella `/ (root)`, poi **Save**.
4. Dopo un minuto il gioco è online all'indirizzo `https://<tuo-utente>.github.io/<nome-repo>/`.

## Dettagli tecnici

- Un solo file `index.html`, niente build: HTML, CSS e JavaScript puri.
- Dipendenze esterne caricate dalla pagina: font Google (Lilita One, Nunito) e PeerJS 1.5.5 da jsDelivr, solo per l'online.
- Il motore di gioco evita funzioni trigonometriche nella simulazione, così i risultati coincidono su telefoni e browser diversi.
- Se la pagina viene aperta come artefatto di Claude usa il canale multiplayer di Claude invece di PeerJS.
