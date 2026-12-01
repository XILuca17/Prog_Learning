# PixelCode — Piano di progetto

App per imparare a programmare in modo giocoso, grafica 8 bit, tutto in italiano.
Questo documento raccoglie le domande iniziali (con le risposte scelte in autonomia,
come richiesto), l'architettura, la tabella di fattibilità per linguaggio e il piano a fasi.

## 1. Domande e decisioni prese in autonomia

| Domanda | Decisione |
|---|---|
| Nome dell'app? | **PixelCode** (modificabile in `src/config.js` e `public/manifest.webmanifest`). |
| A chi si rivolge? | Principianti assoluti e chi vuole provare nuovi linguaggi: livelli brevi, spiegazioni semplici. |
| Mac Intel o Apple Silicon? | Entrambi: l'app è web, il runner locale è Node.js puro. |
| Va pubblicata online? | No. Gira in locale (`npm start`). Il telefono la usa dalla rete di casa (vedi §4) oppure da un hosting statico gratuito se un giorno lo vorrai. |
| Quanto spazio disco va bene? | ~350 MB per tutti i runtime WebAssembly, scaricati solo quando apri un linguaggio (o in blocco da Impostazioni per l'uso offline). |
| Servizi online di esecuzione? | Nessuno. Niente account, niente costi, il codice non lascia il dispositivo. |
| Vite / punti / punizioni? | 100 PV. Ogni consegna sbagliata toglie 25 PV (le esecuzioni di prova no). Nei boss, a 0 PV la fight ricomincia; ogni risposta giusta toglie PV al boss. I punti dei livelli si spendono nel negozio. Valori in `src/game/config.js`. |
| Casse e pet | Prima vittoria su ogni boss: una cassa di cosmetici (oggetto o boost di XP) e una di pet. Rarità Comune/Raro/Epico/Leggendario, probabilità per difficoltà del boss, garanzia Epico dopo 5 casse, doppioni → frammenti. 11 pet con abilità, uno attivo alla volta (pagina Pet). |

## 2. Stack: PWA o Tauri?

| Criterio | PWA (scelta) | Tauri |
|---|---|---|
| Mac | Sì, installabile dal browser ("Aggiungi al Dock") | Sì, app nativa |
| Telefono | Sì, stessa app responsive | No (Tauri mobile richiede Xcode/Android SDK e firma) |
| Compilatori locali | Tramite un piccolo **runner locale** Node.js opzionale | Integrati nel processo Rust |
| Complessità | Bassa: HTML/JS + Vite, nessuna firma, nessun Rust | Toolchain Rust, firma/notarizzazione Apple o avvisi Gatekeeper |
| Offline | Service worker + cache dei runtime | Sì |

**Scelta: PWA (Vite + JavaScript, nessun framework) + runner locale opzionale in Node.js**
per i linguaggi che nel browser non si possono eseguire davvero. Un solo codice per Mac e telefono.

## 3. Architettura

```
content/                    ← LEZIONI (separate dal codice)
  index.json                ← elenco dei mondi
  <linguaggio>/world.json   ← metadati del mondo + elenco livelli
  <linguaggio>/NN-*.md      ← un file Markdown per livello
src/
  engine/                   ← motore comune: parser lezioni, verifica, spiegazione errori
  runtimes/                 ← un modulo per linguaggio, registrati in registry.js
  game/                     ← XP, PV, punti, casse, pet, badge, serie, ripasso, salvataggi (config.js = bilanciamento)
  ui/                       ← schermate (mondi, mappa, livello, ripasso, profilo, negozio…)
  art/  audio/              ← pixel art e suoni 8 bit generati da codice (originali)
runner/                     ← runner locale (Node.js, zero dipendenze) + sandbox
scripts/                    ← copia runtime, validazione automatica di tutte le lezioni
```

- **Aggiungere un linguaggio** = una cartella in `content/` + (se serve) un modulo in
  `src/runtimes/`. Il motore non cambia.
- **Verifica**: ogni esercizio ha test scritti *nel linguaggio stesso* (o un output atteso,
  o righe attese per SQL). Il codice dell'utente viene **eseguito davvero** insieme ai test,
  che stampano marcatori `##TEST` letti dal motore. Mai confronto testuale con la soluzione.
- **Tipi di esercizio**: scrivi codice, completa gli spazi, trova il bug, riordina le righe,
  prevedi l'output (l'output reale viene calcolato eseguendo il programma). Boss = mini progetto.
- **Isolamento nel browser**: ogni linguaggio gira in un Web Worker (o iframe `sandbox` per
  HTML/CSS) senza rete, senza storage, terminato allo scadere del tempo. Il browser non può
  leggere i file personali.
- **Isolamento nel runner locale**: macOS `sandbox-exec` (niente rete, niente lettura di
  `/Users` e `/Volumes` tranne la cartella di lavoro e le toolchain), Linux namespace
  (`unshare`: niente rete, `/home` e `/root` nascosti). Limiti di tempo, memoria (RSS) e output.
  Se la sandbox non è disponibile, il runner **rifiuta** di eseguire.
- **Validazione dei contenuti**: `npm run validate` apre l'app in Chromium (Playwright) ed
  esegue, per ogni livello, la soluzione (deve passare) e il codice iniziale (deve fallire).

## 4. Tabella di fattibilità per linguaggio

| Linguaggio | Esecuzione | Offline sul Mac | Telefono | Note |
|---|---|---|---|---|
| Python | Pyodide (CPython in WebAssembly) | ✅ | ✅ | ~12 MB |
| JavaScript | Web Worker isolato | ✅ | ✅ | |
| TypeScript | Compilatore TypeScript ufficiale nel Worker, poi esecuzione JS | ✅ | ✅ | errori di tipo reali |
| HTML/CSS | iframe `sandbox` con CSP restrittiva | ✅ | ✅ | test sul DOM |
| SQL | SQLite in WebAssembly (sql.js) | ✅ | ✅ | |
| PHP | PHP 8.3 in WebAssembly (@php-wasm) | ✅ | ✅ | ~20 MB |
| Ruby | CRuby 3.4 in WebAssembly (ruby.wasm) | ✅ | ✅ | ~30 MB |
| Go | Interprete Go *yaegi* compilato in WebAssembly | ✅ | ✅ | ~40 MB; interprete completo, non il compilatore `go` |
| C | Clang/LLVM 22 in WebAssembly → programma WASI | ✅ | ⚠️ | ~100 MB, ~450 MB RAM: su telefoni datati può essere lento |
| C++ | come C (`-fno-exceptions`) | ✅ | ⚠️ | come C |
| Java | Runner locale: `java` (JDK 17+) | ✅ | 🔶 | nessun JDK libero in WebAssembly utilizzabile offline |
| C# | Runner locale: .NET SDK (`csc`) | ✅ | 🔶 | |
| Kotlin | Runner locale: `kotlinc` + `java` | ✅ | 🔶 | compilazione lenta (~5 s) |
| Swift | Runner locale: `swiftc` (Xcode Command Line Tools) | ✅ | 🔶 | non esiste un compilatore Swift che giri nel browser |
| Rust | Runner locale: `rustc` (rustup) | ✅ | 🔶 | rustc in WebAssembly pesa centinaia di MB e non è stabile |
| Bash | Runner locale: `bash` | ✅ | 🔶 | le shell in WebAssembly sono simulazioni o non hanno processi |

Legenda: ✅ funziona · ⚠️ funziona ma pesante · 🔶 **sul telefono non funziona da solo**.

**Alternativa per 🔶 (gratuita e privata)**: "Modalità Mac come server". Avvii sul Mac
`npm run start:lan`; il runner mostra un indirizzo e un codice di abbinamento. Il telefono,
sulla stessa rete Wi‑Fi, apre quell'indirizzo e usa le toolchain del Mac (sempre in sandbox).
Fuori casa, sul telefono questi mondi mostrano le lezioni ma l'esecuzione è disattivata con
un messaggio chiaro: **nessuna esecuzione simulata**.

## 5. Piano a fasi

1. **Motore comune** — formato lezioni, parser, mappa, livello, editor CodeMirror, verifica a
   test, errori spiegati, suggerimenti progressivi, XP/PV/punti/casse/pet/badge/serie/ripasso,
   personaggio, suoni, salvataggio/esportazione/importazione, PWA offline.
2. **Collaudo con Python** — mondo completo (7 livelli + boss) + validazione automatica.
3. **Gruppo web**: JavaScript, TypeScript, HTML/CSS, SQL.
4. **Gruppo WebAssembly**: PHP, Ruby, Go, C, C++.
5. **Runner locale + sandbox**: Java, C#, Kotlin, Swift, Rust, Bash.
6. **Rifinitura**: validazione di tutti i mondi, accessibilità, prestazioni, documentazione.

La prima versione è completa quando tutti i 16 mondi hanno almeno 5 livelli + boss ed
esecuzione reale funzionante (nel browser o tramite runner locale).

## 6. Stato della prima versione

Tutte le fasi sono completate. **16 mondi, 98 livelli** (5–7 livelli + boss per mondo),
tutti validati automaticamente con `npm run validate` eseguendo davvero il codice:
la soluzione supera i test e il codice iniziale no (98/98 OK).

Collaudo dei linguaggi locali: Java 21, .NET 8, Kotlin 2.1, Swift 6.0, Rust 1.97 e Bash 5.2
sono stati provati sotto Linux con la sandbox `unshare`. La sandbox macOS (`sandbox-exec`)
è implementata ma non è stata provata su un Mac reale: al primo avvio `npm start` mostra
quali toolchain e quale sandbox sono attive.

Differenze rispetto alle toolchain ufficiali, da conoscere:
- **Go** usa l'interprete yaegi: è più permissivo con variabili/import non usati.
- **C++** nel browser non supporta le eccezioni (`-fno-exceptions`).
- **Limite di memoria** nel browser: imposto davvero per C/C++ (128 MB); per gli altri
  runtime il worker viene terminato allo scadere del tempo e vale il limite del browser.
