# PixelCode 👾

Impara a programmare giocando: **16 linguaggi**, grafica 8 bit, tutto in italiano.
Funziona in locale, senza account, gratis. I progressi restano sul tuo dispositivo.

![mondi](docs/screenshot.png)

## Avvio sul Mac (5 minuti)

1. Installa **Node.js 20+** (gratis): `brew install node` oppure da nodejs.org.
2. Nella cartella del progetto:

```bash
npm install
```

```bash
npm start
```

3. Apri **http://127.0.0.1:5178/** nel browser. In Chrome/Edge puoi installarla come app
   (icona "Installa" nella barra degli indirizzi); in Safari: *File → Aggiungi al Dock*.

`npm start` compila l'app e avvia il **runner locale**, che serve l'app e, per Java, C#,
Kotlin, Swift, Rust e Bash, usa i compilatori installati sul Mac dentro una sandbox.

### Toolchain facoltative (solo per i mondi "MAC")

| Mondo | Installazione gratuita |
|---|---|
| Java | `brew install openjdk` |
| C# | `brew install --cask dotnet-sdk` |
| Kotlin | `brew install kotlin` (+ openjdk) |
| Swift | `xcode-select --install` |
| Rust | `brew install rust` oppure rustup.rs |
| Bash | già presente in macOS |

Gli altri 10 mondi (Python, JavaScript, TypeScript, HTML/CSS, SQL, PHP, Ruby, Go, C, C++)
girano **nel browser** in WebAssembly e non richiedono nulla. In *Impostazioni* puoi
scaricarli tutti per l'uso offline.

## Sul telefono

- **Dal Mac di casa:** avvia `npm run start:lan`, apri sul telefono l'indirizzo mostrato
  nel terminale e inserisci il codice di abbinamento in *Impostazioni → Runner locale*.
  Tutti i 16 mondi funzionano (i 6 "MAC" vengono eseguiti sul Mac, in sandbox).
- **Senza Mac:** l'app è una PWA statica (`dist/`) pubblicabile su qualsiasi hosting
  statico gratuito; in quel caso funzionano i 10 mondi WebAssembly. C e C++ sono pesanti
  (≈100 MB) su telefoni datati.

## Sicurezza dell'esecuzione

- **Browser:** ogni linguaggio gira in un Web Worker a cui vengono tolti rete e storage;
  la CSP blocca import esterni; HTML/CSS in iframe `sandbox` con CSP propria; il codice
  C/C++ è un modulo WASI che vede solo stdin/stdout, con memoria massima di 128 MB.
  Un timeout termina il worker.
- **Runner locale:** macOS `sandbox-exec` (niente rete, niente lettura di `/Users` e
  `/Volumes` tranne cartella di lavoro e toolchain, scrittura solo nei temporanei); su Linux
  namespace `unshare` (niente rete, home e /tmp nascoste). Limiti di tempo, memoria (RSS)
  e output; una esecuzione alla volta. Ascolta solo su 127.0.0.1 (in modalità `--lan` serve
  il codice di abbinamento). Se la sandbox non è disponibile, il runner non esegue codice.

## Sviluppo

```bash
npm run dev        # Vite su http://localhost:5173 (per i mondi MAC avvia anche: npm run runner)
npm test           # test unitari (motore, regole di gioco, struttura lezioni)
npm run validate   # esegue DAVVERO soluzione e codice iniziale di tutti i livelli (serve Playwright)
```

- Aggiungere lezioni o linguaggi: vedi [docs/FORMATO-LEZIONI.md](docs/FORMATO-LEZIONI.md).
- Architettura, scelte e fattibilità: [docs/PIANO.md](docs/PIANO.md).
- L'interprete Go per il browser si ricompila con `tools/go-wasm/build.sh`.

Licenze: codice MIT. Font Press Start 2P e JetBrains Mono (SIL OFL). Pixel art, suoni e
musica sono originali, generati da codice.
