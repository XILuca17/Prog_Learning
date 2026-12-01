# Report: PixelCode come prodotto finito

## Verifiche automatiche (tutte superate)
| Suite | Comando | Esito |
|---|---|---|
| Logica di gioco, salvataggi, casse, tabelle, dati | `npm test` | 43/43 |
| Tutti i livelli (soluzione passa, codice iniziale no) | `npm run validate` | 314/314 |
| Affidabilità (doppio clic, bozze, salvataggio corrotto, offline, ciclo infinito) | `npm run test:e2e:affidabilita` | 10/10 |
| Editor su telefono (iPhone emulato) | `npm run test:e2e:editor` | 12/12 |
| Schermate 320→2560 px, verticale e orizzontale: overflow, aree 44px, console, axe | `npm run test:e2e:schermate` | 84 schermate, 0 problemi |
| Service worker: offline, aggiornamento, cache (build di produzione) | `npm run test:e2e:sw` | 9/9 |
| Prestazioni (CPU ×4, 4G lenta) | `npm run test:e2e:prestazioni` | home 1,6 s · livello 0,5 s · 37 KB di JS all'avvio |

I test e2e richiedono `npx vite` (o `npx vite preview` per sw/prestazioni) e Playwright installato nel sistema.

## Ancora aperto
- **WebKit/Safari non testato automaticamente**: il browser WebKit non si scarica in questo ambiente. Le prove su Safari sono nella checklist.
- Tastiera virtuale, installazione, gesti e notch non si possono simulare fedelmente: vanno provati su dispositivi veri.
- I 6 linguaggi Java, C#, Kotlin, Swift, Rust e Bash richiedono il runner locale sul Mac.
- Il contrasto è stato verificato con axe sulle schermate principali, non su ogni stato animato.

## Checklist per i test umani
### iPhone (Safari e app installata)
1. Installa da Safari: Condividi → Aggiungi alla schermata Home. L'icona è nitida e all'apertura compare la schermata di avvio scura.
2. L'app si apre a schermo intero, senza barre di Safari, e niente finisce sotto il notch o la barra Home.
3. Doppio tocco e pinch sull'arena e sui pulsanti non zoomano; trascinando in basso la pagina non si ricarica né rimbalza.
4. In un livello: scheda Codice → tocca l'editor. La barra dei simboli e i pulsanti Prova/Attacca restano **sopra la tastiera**; niente maiuscole automatiche né correzioni.
5. Tocca `()` sulla barra: la tastiera resta aperta e il cursore finisce tra le parentesi. Annulla/Ripeti funzionano.
6. Ruota il telefono in orizzontale: l'editor resta usabile e l'arena si nasconde nella scheda Codice.
7. Scrivi codice e chiudi subito l'app dalla lista delle app aperte: riaprendola la bozza c'è.
8. In modalità aereo l'app si apre e le lezioni si leggono; Python funziona se era già stato scaricato.
9. Tocca due volte di fila "Attacca" con la risposta giusta: il boss perde una sola parte di PV.
10. Opzioni → Dimensione del testo e Volume funzionano; Rivedi il tutorial lo mostra di nuovo.
11. Dopo una nuova pubblicazione, riapri l'app: compare "Aggiorna"; premendolo si ricarica senza perdere i progressi.
### Android (Chrome)
1. Installa con "Installa adesso" (pagina Installa) o dal menu ⋮ → Installa app.
2. Ripeti i punti 2–11 dell'iPhone. Il tasto Indietro non deve uscire dall'app in modo inatteso.
### Tablet e computer
1. iPad in verticale e orizzontale: layout a due colonne in orizzontale, schede in verticale.
2. Computer: tutto usabile da tastiera (Tab, Invio, Ctrl/⌘+Invio per eseguire, Ctrl/⌘+Shift+Invio per verificare), con il bordo giallo visibile sull'elemento selezionato.
