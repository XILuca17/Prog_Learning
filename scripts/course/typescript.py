# Corso di TypeScript: un concetto per livello. Vedi scripts/course/build.py
# Presuppone le basi di JavaScript. I test usano anche // @ts-expect-error: se il tipo scritto
# dall'utente è troppo largo, l'errore atteso non c'è e il compilatore lo segnala.
FENCE = 'typescript'
COMMENT = '// scrivi qui'
S = []


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start=None):
    d = dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol)
    if start:
        d['start'] = start
    return d


# ------------------------------------------------------------ 1
sec('Primi tipi', 'annotazioni, inferenza, tipi nelle funzioni, array, any e unknown', [
 L('01-annotazioni', 'Annotare una variabile',
   """TypeScript è JavaScript con i **tipi**. Dopo il nome di una variabile scrivi `: tipo`:

```typescript
let vite: number = 3;
const nome: string = "Ada";
let vivo: boolean = true;
```

Se poi provi a metterci un valore del tipo sbagliato (`vite = "tre"`), il compilatore ti ferma **prima** di eseguire il programma.""",
   'let oro: number = 50;\noro = oro + 10;\nconsole.log(oro);',
   'Dichiara `eroe` di tipo `string` con valore `"Ada"`, `livello` di tipo `number` con valore `5` e `attivo` di tipo `boolean` con valore `true`, scrivendo le annotazioni.',
   'let eroe: string = "Ada";\nlet livello: number = 5;\nlet attivo: boolean = true;',
   'eq("eroe", eroe, "Ada");\neq("livello", livello, 5);\neq("attivo", attivo, true);\n// @ts-expect-error: livello deve essere un number\nlivello = "cinque";',
   ['`let nome: tipo = valore;`', 'I tipi sono `string`, `number`, `boolean` (in minuscolo).']),
 L('02-inferenza', 'Inferenza: il tipo lo capisce da solo',
   """Spesso non serve scrivere il tipo: TypeScript lo **deduce** dal valore iniziale (*inferenza*).

```typescript
let punti = 10;      // number, dedotto
punti = "dieci";     // errore! è un number
```

Le annotazioni servono soprattutto dove il valore non c'è ancora o non basta a capire.""",
   'const saluto = "ciao";   // string\nconsole.log(saluto.toUpperCase());',
   'Il codice ha un errore di tipo: una variabile dedotta come `number` riceve una stringa. Correggilo cambiando **il valore assegnato** (non il tipo) perché il totale finale sia `15`.',
   'let totale = 10;\ntotale = 15;',
   'eq("totale", totale, 15);',
   ['`totale` è dedotto come `number` dal valore iniziale.', 'Assegna il numero `15`, senza virgolette.'],
   start='let totale = 10;\ntotale = "15";\n'),
 L('03-funzioni', 'Tipi nelle funzioni',
   """Nelle funzioni si annotano i **parametri** (obbligatorio in modalità `strict`) e, se vuoi, il **tipo di ritorno** dopo le parentesi:

```typescript
function area(base: number, altezza: number): number {
  return base * altezza;
}
```

Una funzione che non restituisce nulla ha tipo di ritorno `void`.""",
   'function saluta(nome: string): string {\n  return `Ciao ${nome}`;\n}\nconsole.log(saluta("Ada"));',
   'Scrivi `media(a: number, b: number): number` che restituisce la media dei due numeri.',
   'function media(a: number, b: number): number {\n  return (a + b) / 2;\n}',
   'eq("4 e 6", media(4, 6), 5);\n// @ts-expect-error: i parametri devono essere number\nmedia("4", 6);',
   ['Annota entrambi i parametri con `: number`.', 'Il tipo di ritorno va dopo le parentesi: `): number {`.']),
 L('04-array', 'Array tipizzati',
   """Un array di numeri si scrive `number[]` (oppure `Array<number>`):

```typescript
const voti: number[] = [7, 9, 6];
const nomi: string[] = ["Ada", "Bob"];
voti.push("dieci");   // errore!
```""",
   'const zaino: string[] = ["spada"];\nzaino.push("mappa");\nconsole.log(zaino.length);',
   'Scrivi `somma(numeri: number[]): number` che restituisce la somma degli elementi.',
   'function somma(numeri: number[]): number {\n  let s = 0;\n  for (const n of numeri) s += n;\n  return s;\n}',
   'eq("somma", somma([1, 2, 3]), 6);\neq("vuoto", somma([]), 0);\n// @ts-expect-error: solo numeri\nsomma(["1"]);',
   ['Il parametro è `numeri: number[]`.', 'Un ciclo `for...of` con un accumulatore.']),
 L('05-unknown', 'any e unknown',
   """- `any` **spegne** i controlli: tutto è permesso (da evitare!)
- `unknown` vuol dire "non so cos'è": **prima** di usarlo devi controllarne il tipo

```typescript
function lunghezza(x: unknown): number {
  if (typeof x === "string") return x.length;   // qui x è string
  return 0;
}
```""",
   'const dato: unknown = "ciao";\nif (typeof dato === "string") console.log(dato.toUpperCase());',
   'Scrivi `comeNumero(x: unknown): number`: se `x` è un number lo restituisce, se è una string restituisce la sua lunghezza, altrimenti 0.',
   'function comeNumero(x: unknown): number {\n  if (typeof x === "number") return x;\n  if (typeof x === "string") return x.length;\n  return 0;\n}',
   'eq("numero", comeNumero(7), 7);\neq("stringa", comeNumero("ciao"), 4);\neq("altro", comeNumero(true), 0);',
   ['Usa `typeof x === "number"` e `typeof x === "string"`.', 'Dopo il controllo, TypeScript sa che tipo ha `x`.']),
], B('Boss: il controllore di tipi', 'Il primo boss accetta solo codice ben tipizzato.', [
   ('Scrivi `prezzoTotale(prezzi: number[], sconto: number): number`: la somma dei prezzi meno la percentuale di sconto.', 'eq("totale", prezzoTotale([10, 30], 25), 30);\n// @ts-expect-error\nprezzoTotale([10], "25");', ['Somma con un ciclo, poi `* (100 - sconto) / 100`.', 'Annota tutti i parametri.']),
   ('Scrivi `etichetta(nome: string, quantita: number): string` che restituisce ad esempio `"3 x mela"`.', 'eq("etichetta", etichetta("mela", 3), "3 x mela");', ['Una template string.', '`return `${quantita} x ${nome}`;`']),
   ('Scrivi `leggiQuantita(x: unknown): number`: restituisce `x` se è un number intero positivo, altrimenti 1.', 'eq("valido", leggiQuantita(4), 4);\neq("stringa", leggiQuantita("4"), 1);\neq("negativo", leggiQuantita(-2), 1);\neq("decimale", leggiQuantita(1.5), 1);', ['Prima `typeof x === "number"`.', 'Poi `Number.isInteger(x) && x > 0`.']),
 ], 'function prezzoTotale(prezzi: number[], sconto: number): number {\n  let s = 0;\n  for (const p of prezzi) s += p;\n  return s * (100 - sconto) / 100;\n}\n\nfunction etichetta(nome: string, quantita: number): string {\n  return `${quantita} x ${nome}`;\n}\n\nfunction leggiQuantita(x: unknown): number {\n  if (typeof x === "number" && Number.isInteger(x) && x > 0) return x;\n  return 1;\n}'))

# ------------------------------------------------------------ 2
sec('Oggetti tipizzati', 'type, proprietà opzionali, interface, readonly, extends, Record', [
 L('01-type', 'Dare un nome a una forma: type',
   """Con `type` dai un nome alla **forma** di un oggetto e poi lo usi come tipo:

```typescript
type Punto = { x: number; y: number };

const p: Punto = { x: 3, y: 4 };
const q: Punto = { x: 1 };   // errore: manca y
```""",
   'type Moneta = { valore: number; metallo: string };\nconst m: Moneta = { valore: 2, metallo: "oro" };\nconsole.log(m.metallo);',
   'Definisci il tipo `Eroe` con `nome` (string) e `vita` (number), e la funzione `colpito(e: Eroe, danno: number): Eroe` che restituisce un **nuovo** eroe con la vita diminuita.',
   'type Eroe = { nome: string; vita: number };\n\nfunction colpito(e: Eroe, danno: number): Eroe {\n  return { ...e, vita: e.vita - danno };\n}',
   'const ada: Eroe = { nome: "Ada", vita: 100 };\neq("colpito", colpito(ada, 30), { nome: "Ada", vita: 70 });\neq("originale", ada.vita, 100);\n// @ts-expect-error: manca la vita\nconst rotto: Eroe = { nome: "X" };',
   ['`type Eroe = { nome: string; vita: number };`', 'Restituisci `{ ...e, vita: e.vita - danno }`.']),
 L('02-opzionali', 'Proprietà opzionali',
   """Un `?` dopo il nome rende la proprietà **opzionale**: può mancare, e allora vale `undefined`.

```typescript
type Profilo = { nome: string; motto?: string };
const a: Profilo = { nome: "Ada" };              // ok
const testo = a.motto ?? "nessun motto";        // ?? per il valore di riserva
```""",
   'type Arma = { nome: string; bonus?: number };\nconst a: Arma = { nome: "spada" };\nconsole.log(a.bonus ?? 0);',
   'Definisci il tipo `Oggetto` con `nome` (string), `prezzo` (number) e `sconto` **opzionale** (number), e `prezzoFinale(o: Oggetto): number` che applica la percentuale di sconto se c\'è.',
   'type Oggetto = { nome: string; prezzo: number; sconto?: number };\n\nfunction prezzoFinale(o: Oggetto): number {\n  return o.prezzo * (100 - (o.sconto ?? 0)) / 100;\n}',
   'eq("senza sconto", prezzoFinale({ nome: "mappa", prezzo: 20 }), 20);\neq("con sconto", prezzoFinale({ nome: "spada", prezzo: 50, sconto: 10 }), 45);',
   ['`sconto?: number` nella definizione.', 'Usa `o.sconto ?? 0`.']),
 L('03-interface', 'interface',
   """`interface` è un altro modo di descrivere la forma di un oggetto, molto usato per oggetti e classi:

```typescript
interface Animale {
  nome: string;
  zampe: number;
}
const gatto: Animale = { nome: "Micio", zampe: 4 };
```

`type` e `interface` per gli oggetti sono quasi equivalenti; `interface` si può estendere (prossimo livello).""",
   'interface Libro {\n  titolo: string;\n  pagine: number;\n}\nconst l: Libro = { titolo: "Dune", pagine: 600 };\nconsole.log(l.titolo);',
   'Definisci l\'interfaccia `Missione` con `titolo` (string), `ricompensa` (number) e `completata` (boolean), e `totaleRicompense(m: Missione[]): number` che somma le ricompense delle missioni completate.',
   'interface Missione {\n  titolo: string;\n  ricompensa: number;\n  completata: boolean;\n}\n\nfunction totaleRicompense(m: Missione[]): number {\n  return m.filter((x) => x.completata).reduce((s, x) => s + x.ricompensa, 0);\n}',
   'eq("totale", totaleRicompense([{ titolo: "a", ricompensa: 10, completata: true }, { titolo: "b", ricompensa: 99, completata: false }, { titolo: "c", ricompensa: 5, completata: true }]), 15);',
   ['`interface Missione { ... }` con tre proprietà.', '`filter` le completate, poi `reduce` le ricompense.']),
 L('04-readonly', 'Proprietà in sola lettura: readonly',
   """`readonly` impedisce di modificare una proprietà dopo la creazione:

```typescript
interface Carta {
  readonly id: number;
  nome: string;
}
const c: Carta = { id: 1, nome: "Drago" };
c.nome = "Fenice";   // ok
c.id = 2;            // errore!
```""",
   'type Coord = { readonly x: number; readonly y: number };\nconst origine: Coord = { x: 0, y: 0 };\nconsole.log(origine.x);',
   'Definisci l\'interfaccia `Giocatore` con `id` **readonly** (number) e `punti` (number), e `premia(g: Giocatore, p: number): void` che aggiunge punti al giocatore.',
   'interface Giocatore {\n  readonly id: number;\n  punti: number;\n}\n\nfunction premia(g: Giocatore, p: number): void {\n  g.punti += p;\n}',
   'const g: Giocatore = { id: 7, punti: 10 };\npremia(g, 5);\neq("punti", g.punti, 15);\n// @ts-expect-error: id è readonly\ng.id = 8;',
   ['`readonly id: number;`', 'In `premia`: `g.punti += p;`.']),
 L('05-extends', 'Estendere un\'interfaccia',
   """Un'interfaccia può **estendere** un'altra e aggiungere proprietà:

```typescript
interface Entita { nome: string }
interface Mostro extends Entita { livello: number }

const m: Mostro = { nome: "Slime", livello: 2 };
```""",
   'interface Base { id: number }\ninterface Utente extends Base { email: string }\nconst u: Utente = { id: 1, email: "a@b.it" };\nconsole.log(u.id);',
   'Definisci `Personaggio` con `nome` (string) e `Mago extends Personaggio` con `mana` (number). Poi `descrivi(m: Mago): string` che restituisce ad esempio `"Merlino (50 mana)"`.',
   'interface Personaggio {\n  nome: string;\n}\n\ninterface Mago extends Personaggio {\n  mana: number;\n}\n\nfunction descrivi(m: Mago): string {\n  return `${m.nome} (${m.mana} mana)`;\n}',
   'eq("descrizione", descrivi({ nome: "Merlino", mana: 50 }), "Merlino (50 mana)");\nconst p: Personaggio = { nome: "Ada" };\n// @ts-expect-error: a un Personaggio manca il mana\ndescrivi(p);',
   ['`interface Mago extends Personaggio { mana: number }`', 'Template string con `m.nome` e `m.mana`.']),
 L('06-record', 'Dizionari tipizzati: Record',
   """Per un oggetto usato come dizionario (chiavi qualsiasi, valori dello stesso tipo) si usa `Record<Chiave, Valore>`:

```typescript
const prezzi: Record<string, number> = { mela: 1, pera: 2 };
prezzi["kiwi"] = 3;
```""",
   'const voti: Record<string, number> = { Ada: 9 };\nvoti["Bob"] = 7;\nconsole.log(Object.keys(voti).length);',
   'Scrivi `contaParole(frase: string): Record<string, number>` che conta quante volte compare ogni parola.',
   'function contaParole(frase: string): Record<string, number> {\n  const c: Record<string, number> = {};\n  for (const p of frase.split(" ")) c[p] = (c[p] ?? 0) + 1;\n  return c;\n}',
   'eq("conteggi", contaParole("il gatto e il topo"), { il: 2, gatto: 1, e: 1, topo: 1 });',
   ['Crea `const c: Record<string, number> = {};`.', '`c[p] = (c[p] ?? 0) + 1;`']),
], B('Boss: l\'archivista delle schede', 'L\'archivista vuole schede perfettamente descritte.', [
   ('Definisci l\'interfaccia `Scheda` con `readonly id` (number), `nome` (string), `tag` (array di string) e `note` opzionale (string).', 'const s: Scheda = { id: 1, nome: "Ada", tag: ["maga"] };\neq("nome", s.nome, "Ada");\n// @ts-expect-error: id è readonly\ns.id = 2;\n// @ts-expect-error: tag è un array di stringhe\nconst x: Scheda = { id: 2, nome: "B", tag: [1] };', ['`readonly id: number;` e `note?: string;`', '`tag: string[];`']),
   ('Scrivi `conNota(s: Scheda, nota: string): Scheda`: una nuova scheda con la nota impostata.', 'const base: Scheda = { id: 3, nome: "Bob", tag: [] };\neq("nota", conNota(base, "ok").note, "ok");\neq("originale", base.note, undefined);', ['Spread: `{ ...s, note: nota }`.', 'Non modificare `s`.']),
   ('Scrivi `perTag(schede: Scheda[]): Record<string, string[]>`: per ogni tag, i nomi delle schede che lo hanno.', 'const elenco: Scheda[] = [{ id: 1, nome: "Ada", tag: ["maga", "elfa"] }, { id: 2, nome: "Bob", tag: ["maga"] }];\neq("per tag", perTag(elenco), { maga: ["Ada", "Bob"], elfa: ["Ada"] });', ['Parti da `const r: Record<string, string[]> = {};`.', 'Per ogni tag: `(r[t] ??= []).push(s.nome)`.']),
 ], 'interface Scheda {\n  readonly id: number;\n  nome: string;\n  tag: string[];\n  note?: string;\n}\n\nfunction conNota(s: Scheda, nota: string): Scheda {\n  return { ...s, note: nota };\n}\n\nfunction perTag(schede: Scheda[]): Record<string, string[]> {\n  const r: Record<string, string[]> = {};\n  for (const s of schede) {\n    for (const t of s.tag) (r[t] ??= []).push(s.nome);\n  }\n  return r;\n}'))

# ------------------------------------------------------------ 3
sec('Unioni e restringimento', 'union, tipi letterali, narrowing, null e undefined, unioni discriminate', [
 L('01-union', 'Più tipi possibili: union',
   """Il simbolo `|` crea un'**unione**: il valore può essere di uno qualsiasi dei tipi.

```typescript
let id: number | string;
id = 42;      // ok
id = "A42";   // ok
id = true;    // errore
```""",
   'function stampaId(id: number | string): void {\n  console.log(`ID: ${id}`);\n}\nstampaId(7);\nstampaId("X7");',
   'Scrivi `formatta(id: number | string): string`: restituisce `"#"` seguito dall\'id (es. `"#7"` o `"#A7"`).',
   'function formatta(id: number | string): string {\n  return `#${id}`;\n}',
   'eq("numero", formatta(7), "#7");\neq("stringa", formatta("A7"), "#A7");\n// @ts-expect-error: boolean non è ammesso\nformatta(true);',
   ['Il parametro è `id: number | string`.', 'Una template string va bene per entrambi i tipi.']),
 L('02-letterali', 'Tipi letterali',
   """Un tipo può essere un **valore preciso**. Unendo più valori ottieni un elenco di scelte ammesse:

```typescript
type Direzione = "nord" | "sud" | "est" | "ovest";
let d: Direzione = "nord";
d = "su";   // errore: non è tra le scelte
```""",
   'type Taglia = "S" | "M" | "L";\nconst t: Taglia = "M";\nconsole.log(t);',
   'Definisci il tipo `Rarita` con i valori `"comune"`, `"raro"`, `"epico"` e la funzione `valore(r: Rarita): number` che restituisce 1, 5 o 20.',
   'type Rarita = "comune" | "raro" | "epico";\n\nfunction valore(r: Rarita): number {\n  if (r === "comune") return 1;\n  if (r === "raro") return 5;\n  return 20;\n}',
   'eq("comune", valore("comune"), 1);\neq("raro", valore("raro"), 5);\neq("epico", valore("epico"), 20);\n// @ts-expect-error: leggendario non esiste\nvalore("leggendario");',
   ['`type Rarita = "comune" | "raro" | "epico";`', 'Confronta con `===`.']),
 L('03-narrowing', 'Restringere il tipo: typeof',
   """Con un'unione puoi usare solo ciò che vale per **tutti** i tipi. Un controllo con `typeof` **restringe** il tipo dentro il blocco (*narrowing*):

```typescript
function lung(x: string | number): number {
  if (typeof x === "string") {
    return x.length;          // qui x è string
  }
  return x.toString().length; // qui x è number
}
```""",
   'function doppio(x: number | string): number | string {\n  return typeof x === "number" ? x * 2 : x + x;\n}\nconsole.log(doppio(4), doppio("ab"));',
   'Scrivi `normalizza(x: number | string | string[]): string[]`: un numero diventa `[String(x)]`, una stringa `[x]`, un array resta com\'è.',
   'function normalizza(x: number | string | string[]): string[] {\n  if (typeof x === "number") return [String(x)];\n  if (typeof x === "string") return [x];\n  return x;\n}',
   'eq("numero", normalizza(3), ["3"]);\neq("stringa", normalizza("a"), ["a"]);\neq("array", normalizza(["a", "b"]), ["a", "b"]);',
   ['Due controlli con `typeof`.', 'Per l\'array non serve controllo: è l\'unico caso rimasto.']),
 L('04-null', 'null e undefined',
   """In modalità `strict` un valore che può mancare va dichiarato: `string | null` o `string | undefined`. Prima di usarlo bisogna controllarlo:

```typescript
function iniziale(nome: string | null): string {
  if (nome === null) return "?";
  return nome[0];
}
```

Scorciatoie: `x?.prop` (se `x` manca dà `undefined`) e `x ?? riserva`.""",
   'const utente: { nome: string } | null = null;\nconsole.log(utente?.nome ?? "ospite");',
   'Scrivi `trovaPrezzo(listino: Record<string, number>, cosa: string): number | null`: il prezzo, oppure `null` se manca. Poi `prezzoOZero(listino, cosa)` che usa la prima e restituisce 0 al posto di `null`.',
   'function trovaPrezzo(listino: Record<string, number>, cosa: string): number | null {\n  return cosa in listino ? listino[cosa] : null;\n}\n\nfunction prezzoOZero(listino: Record<string, number>, cosa: string): number {\n  return trovaPrezzo(listino, cosa) ?? 0;\n}',
   'eq("trovato", trovaPrezzo({ mela: 2 }, "mela"), 2);\neq("mancante", trovaPrezzo({ mela: 2 }, "pera"), null);\neq("zero", prezzoOZero({}, "x"), 0);',
   ['Tipo di ritorno `number | null`.', 'Nella seconda funzione usa `??`.']),
 L('05-discriminate', 'Unioni discriminate',
   """Quando gli oggetti di un'unione hanno una proprietà comune con valori letterali diversi (il **discriminante**), un `switch` su di essa restringe tutto l'oggetto:

```typescript
type Forma =
  | { tipo: "cerchio"; raggio: number }
  | { tipo: "quadrato"; lato: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "cerchio": return Math.PI * f.raggio ** 2;
    case "quadrato": return f.lato ** 2;
  }
}
```""",
   'type Esito = { ok: true; valore: number } | { ok: false; errore: string };\nconst e: Esito = { ok: false, errore: "rotto" };\nif (!e.ok) console.log(e.errore);',
   'Definisci il tipo `Azione` = `{ tipo: "cura"; punti: number }` oppure `{ tipo: "danno"; punti: number; critico: boolean }`, e `applica(vita: number, a: Azione): number` (il danno critico vale doppio).',
   'type Azione = { tipo: "cura"; punti: number } | { tipo: "danno"; punti: number; critico: boolean };\n\nfunction applica(vita: number, a: Azione): number {\n  switch (a.tipo) {\n    case "cura":\n      return vita + a.punti;\n    case "danno":\n      return vita - (a.critico ? a.punti * 2 : a.punti);\n  }\n}',
   'eq("cura", applica(50, { tipo: "cura", punti: 10 }), 60);\neq("danno", applica(50, { tipo: "danno", punti: 10, critico: false }), 40);\neq("critico", applica(50, { tipo: "danno", punti: 10, critico: true }), 30);\n// @ts-expect-error: alla cura non serve critico, ma al danno sì\napplica(1, { tipo: "danno", punti: 1 });',
   ['Due oggetti nel tipo, uniti da `|`.', 'Uno `switch (a.tipo)`: nel caso `"danno"` puoi usare `a.critico`.']),
], B('Boss: la macchina a stati', 'Il boss cambia forma: descrivila con le unioni.', [
   ('Definisci `Stato` = `{ fase: "fermo" }` | `{ fase: "corre"; velocita: number }` | `{ fase: "salta"; altezza: number }` e `descrivi(s: Stato): string` → `"fermo"`, `"corre a 5"`, `"salta di 2"`.', 'eq("fermo", descrivi({ fase: "fermo" }), "fermo");\neq("corre", descrivi({ fase: "corre", velocita: 5 }), "corre a 5");\neq("salta", descrivi({ fase: "salta", altezza: 2 }), "salta di 2");', ['Unione di tre oggetti con il discriminante `fase`.', 'Uno `switch (s.fase)`.']),
   ('Definisci `Comando = "avanti" | "salta" | "stop"` e `prossimo(s: Stato, c: Comando): Stato`: `"stop"` → fermo; `"avanti"` → corre con velocità +1 (da fermo parte da 1); `"salta"` → salta di altezza 2.', 'eq("parte", prossimo({ fase: "fermo" }, "avanti"), { fase: "corre", velocita: 1 });\neq("accelera", prossimo({ fase: "corre", velocita: 3 }, "avanti"), { fase: "corre", velocita: 4 });\neq("salta", prossimo({ fase: "fermo" }, "salta"), { fase: "salta", altezza: 2 });\neq("stop", prossimo({ fase: "corre", velocita: 3 }, "stop"), { fase: "fermo" });\n// @ts-expect-error\nprossimo({ fase: "fermo" }, "vola");', ['Per "avanti": `s.fase === "corre" ? s.velocita + 1 : 1`.', 'Restituisci oggetti letterali del tipo giusto.']),
   ('Scrivi `velocitaMassima(storia: Stato[]): number | null`: la velocità più alta tra gli stati `"corre"`, oppure `null` se non ce ne sono.', 'eq("massima", velocitaMassima([{ fase: "corre", velocita: 2 }, { fase: "fermo" }, { fase: "corre", velocita: 7 }]), 7);\neq("nessuna", velocitaMassima([{ fase: "fermo" }]), null);', ['Parti da `let max: number | null = null;`.', 'Nel ciclo controlla `s.fase === "corre"`.']),
 ], 'type Stato = { fase: "fermo" } | { fase: "corre"; velocita: number } | { fase: "salta"; altezza: number };\n\nfunction descrivi(s: Stato): string {\n  switch (s.fase) {\n    case "fermo":\n      return "fermo";\n    case "corre":\n      return `corre a ${s.velocita}`;\n    case "salta":\n      return `salta di ${s.altezza}`;\n  }\n}\n\ntype Comando = "avanti" | "salta" | "stop";\n\nfunction prossimo(s: Stato, c: Comando): Stato {\n  if (c === "stop") return { fase: "fermo" };\n  if (c === "salta") return { fase: "salta", altezza: 2 };\n  return { fase: "corre", velocita: s.fase === "corre" ? s.velocita + 1 : 1 };\n}\n\nfunction velocitaMassima(storia: Stato[]): number | null {\n  let max: number | null = null;\n  for (const s of storia) {\n    if (s.fase === "corre" && (max === null || s.velocita > max)) max = s.velocita;\n  }\n  return max;\n}'))

# ------------------------------------------------------------ 4
sec('Funzioni tipizzate', 'parametri opzionali, tipi funzione, callback, tuple, void e never', [
 L('01-opzionali', 'Parametri opzionali e predefiniti',
   """Un parametro con `?` può mancare (vale `undefined`); uno con `= valore` ha un valore predefinito:

```typescript
function saluta(nome: string, titolo?: string): string {
  return titolo ? `${titolo} ${nome}` : nome;
}
function potenza(b: number, e = 2): number { return b ** e; }
```""",
   'function ripeti(s: string, volte = 2): string {\n  return s.repeat(volte);\n}\nconsole.log(ripeti("ah"), ripeti("eh", 3));',
   'Scrivi `firma(nome: string, ruolo?: string): string` → `"Ada"` oppure `"Ada, maga"` se il ruolo c\'è.',
   'function firma(nome: string, ruolo?: string): string {\n  return ruolo ? `${nome}, ${ruolo}` : nome;\n}',
   'eq("senza ruolo", firma("Ada"), "Ada");\neq("con ruolo", firma("Ada", "maga"), "Ada, maga");',
   ['`ruolo?: string`', 'Un ternario sul ruolo.']),
 L('02-tipo-funzione', 'Il tipo di una funzione',
   """Anche le funzioni hanno un tipo: `(parametri) => ritorno`.

```typescript
type Operazione = (a: number, b: number) => number;
const somma: Operazione = (a, b) => a + b;   // a e b sono già number
```""",
   'type Saluto = (nome: string) => string;\nconst ciao: Saluto = (n) => `ciao ${n}`;\nconsole.log(ciao("Ada"));',
   'Definisci il tipo `Trasforma = (n: number) => number` e la costante `triplo: Trasforma`.',
   'type Trasforma = (n: number) => number;\n\nconst triplo: Trasforma = (n) => n * 3;',
   'eq("triplo", triplo(4), 12);\nconst f: Trasforma = triplo;\n// @ts-expect-error: deve restituire un number\nconst g: Trasforma = (n) => "x";',
   ['`type Trasforma = (n: number) => number;`', '`const triplo: Trasforma = (n) => n * 3;`']),
 L('03-callback', 'Callback tipizzate',
   """Quando una funzione riceve un'altra funzione, se ne scrive il tipo nel parametro:

```typescript
function applica(n: number, f: (x: number) => number): number {
  return f(n);
}
```""",
   'function dueVolte(f: () => void): void {\n  f();\n  f();\n}\ndueVolte(() => console.log("eco"));',
   'Scrivi `filtra(numeri: number[], tieni: (n: number) => boolean): number[]` con un ciclo (senza usare `filter`).',
   'function filtra(numeri: number[], tieni: (n: number) => boolean): number[] {\n  const r: number[] = [];\n  for (const n of numeri) if (tieni(n)) r.push(n);\n  return r;\n}',
   'eq("pari", filtra([1, 2, 3, 4], (n) => n % 2 === 0), [2, 4]);\n// @ts-expect-error: la callback deve restituire boolean\nfiltra([1], (n) => "si");',
   ['Il tipo del parametro è `(n: number) => boolean`.', 'Ricorda di tipizzare l\'array risultato: `const r: number[] = [];`.']),
 L('04-tuple', 'Tuple',
   """Una **tupla** è un array con un numero fisso di elementi, ognuno con il suo tipo:

```typescript
const punto: [number, number] = [3, 4];
const voce: [string, number] = ["Ada", 9];
const [nome, voto] = voce;
```

Utile per restituire più valori da una funzione.""",
   'function divisione(a: number, b: number): [number, number] {\n  return [Math.floor(a / b), a % b];\n}\nconst [q, r] = divisione(17, 5);\nconsole.log(q, r);',
   'Scrivi `minMax(numeri: number[]): [number, number]` che restituisce la tupla `[minimo, massimo]`.',
   'function minMax(numeri: number[]): [number, number] {\n  return [Math.min(...numeri), Math.max(...numeri)];\n}',
   'eq("estremi", minMax([4, 9, 1]), [1, 9]);\nconst [a, b]: [number, number] = minMax([2]);\neq("uno solo", a + b, 4);',
   ['Il tipo di ritorno è `[number, number]`.', '`Math.min(...numeri)` e `Math.max(...numeri)`.']),
 L('05-never', 'void e never',
   """- `void`: la funzione non restituisce niente di utile
- `never`: la funzione **non termina mai normalmente** (lancia sempre un errore)

`never` serve anche per controllare di aver gestito **tutti** i casi di un'unione: se ne dimentichi uno, l'assegnazione a `never` non compila.

```typescript
function errore(msg: string): never {
  throw new Error(msg);
}
```""",
   'function log(msg: string): void {\n  console.log(`[log] ${msg}`);\n}\nlog("avvio");',
   'Scrivi `fallisci(msg: string): never` che lancia un `Error`, e `colore(s: "rosso" | "verde"): string` che restituisce `"#f00"` o `"#0f0"` e, nel caso impossibile, chiama `fallisci`.',
   'function fallisci(msg: string): never {\n  throw new Error(msg);\n}\n\nfunction colore(s: "rosso" | "verde"): string {\n  if (s === "rosso") return "#f00";\n  if (s === "verde") return "#0f0";\n  return fallisci(`colore sconosciuto: ${s}`);\n}',
   'eq("rosso", colore("rosso"), "#f00");\neq("verde", colore("verde"), "#0f0");\nlet preso = false;\ntry { fallisci("x"); } catch (e) { preso = true; }\ncheck("fallisci lancia", preso);',
   ['`function fallisci(msg: string): never { throw new Error(msg); }`', 'Nell\'ultimo caso `return fallisci(...)`.']),
], B('Boss: il fabbro delle funzioni', 'Il fabbro forgia funzioni a partire da altre funzioni.', [
   ('Definisci `type Regola = (n: number) => boolean` e `tutte(regole: Regola[]): Regola`: una regola che è vera solo se lo sono tutte.', 'const pari: Regola = (n) => n % 2 === 0;\nconst grande: Regola = (n) => n > 10;\neq("pari e grande", tutte([pari, grande])(12), true);\neq("non grande", tutte([pari, grande])(4), false);\neq("nessuna regola", tutte([])(1), true);', ['Restituisci `(n) => regole.every((r) => r(n))`.', 'Il tipo di ritorno è `Regola`.']),
   ('Scrivi `conta(numeri: number[], r: Regola): [number, number]`: quanti numeri rispettano la regola e quanti no.', 'eq("conta", conta([1, 2, 3, 4], (n) => n > 2), [2, 2]);', ['Due contatori.', 'Restituisci la tupla `[si, no]`.']),
   ('Scrivi `componi(...fs: ((n: number) => number)[]): (n: number) => number`: applica le funzioni in ordine.', 'eq("componi", componi((n) => n + 1, (n) => n * 10)(2), 30);\neq("nessuna", componi()(5), 5);', ['Restituisci `(n) => fs.reduce((acc, f) => f(acc), n)`.', 'Il parametro rest è un array di funzioni.']),
 ], 'type Regola = (n: number) => boolean;\n\nfunction tutte(regole: Regola[]): Regola {\n  return (n) => regole.every((r) => r(n));\n}\n\nfunction conta(numeri: number[], r: Regola): [number, number] {\n  let si = 0;\n  let no = 0;\n  for (const n of numeri) {\n    if (r(n)) si++;\n    else no++;\n  }\n  return [si, no];\n}\n\nfunction componi(...fs: ((n: number) => number)[]): (n: number) => number {\n  return (n) => fs.reduce((acc, f) => f(acc), n);\n}'))

# ------------------------------------------------------------ 5
sec('Generici', 'funzioni generiche, vincoli, keyof, interfacce e classi generiche', [
 L('01-generici', 'Funzioni generiche',
   """Un **generico** è un tipo "segnaposto", scritto tra `< >`, che viene deciso a ogni uso. Così una funzione funziona con qualsiasi tipo **senza perdere** l'informazione:

```typescript
function primo<T>(lista: T[]): T | undefined {
  return lista[0];
}
const n = primo([1, 2]);      // number | undefined
const s = primo(["a", "b"]);  // string | undefined
```""",
   'function identita<T>(x: T): T {\n  return x;\n}\nconsole.log(identita("ciao").length);',
   'Scrivi la funzione generica `ultimo<T>(lista: T[]): T | undefined` che restituisce l\'ultimo elemento.',
   'function ultimo<T>(lista: T[]): T | undefined {\n  return lista[lista.length - 1];\n}',
   'eq("numeri", ultimo([1, 2, 3]), 3);\neq("vuota", ultimo([]), undefined);\nconst s: string | undefined = ultimo(["a", "b"]);\neq("stringhe", s, "b");\n// @ts-expect-error: da una lista di numeri esce un number, non una string\nconst x: string | undefined = ultimo([1]);',
   ['`function ultimo<T>(lista: T[]): T | undefined`', 'L\'ultimo è `lista[lista.length - 1]`.']),
 L('02-piu-generici', 'Più parametri di tipo',
   """Si possono usare più generici insieme:

```typescript
function coppia<A, B>(a: A, b: B): [A, B] {
  return [a, b];
}
coppia("Ada", 9);   // [string, number]
```""",
   'function scambia<A, B>(c: [A, B]): [B, A] {\n  return [c[1], c[0]];\n}\nconsole.log(scambia(["x", 1])[0]);',
   'Scrivi `mappa<T, U>(lista: T[], f: (x: T) => U): U[]` con un ciclo (senza usare `map`).',
   'function mappa<T, U>(lista: T[], f: (x: T) => U): U[] {\n  const r: U[] = [];\n  for (const x of lista) r.push(f(x));\n  return r;\n}',
   'eq("lunghezze", mappa(["re", "drago"], (s) => s.length), [2, 5]);\nconst n: number[] = mappa(["a"], (s) => s.length);\n// @ts-expect-error: qui escono stringhe, non numeri\nconst m: number[] = mappa([1], (x) => String(x));',
   ['Due generici: `<T, U>`.', 'Il risultato è `U[]`.']),
 L('03-vincoli', 'Vincoli: extends',
   """Con `T extends Qualcosa` il generico deve avere **almeno** quella forma, così puoi usarne le proprietà:

```typescript
function piuLungo<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
piuLungo("ciao", "hey");    // ok
piuLungo(3, 4);             // errore: i numeri non hanno length
```""",
   'function nome<T extends { nome: string }>(x: T): string {\n  return x.nome.toUpperCase();\n}\nconsole.log(nome({ nome: "ada", eta: 3 }));',
   'Scrivi `piuCaro<T extends { prezzo: number }>(lista: T[]): T` che restituisce l\'elemento con il prezzo più alto (la lista non è vuota).',
   'function piuCaro<T extends { prezzo: number }>(lista: T[]): T {\n  let migliore = lista[0];\n  for (const x of lista) if (x.prezzo > migliore.prezzo) migliore = x;\n  return migliore;\n}',
   'const top = piuCaro([{ nome: "spada", prezzo: 50 }, { nome: "arco", prezzo: 70 }]);\neq("più caro", top.nome, "arco");\n// @ts-expect-error: servono oggetti con prezzo\npiuCaro([1, 2]);',
   ['`<T extends { prezzo: number }>`', 'Il risultato è `T`, quindi `top.nome` resta accessibile.']),
 L('04-keyof', 'Le chiavi di un tipo: keyof',
   """`keyof T` è l'unione dei **nomi delle proprietà** di `T`. Insieme ai generici permette funzioni sicure sulle chiavi:

```typescript
type Eroe = { nome: string; vita: number };
type Chiave = keyof Eroe;   // "nome" | "vita"

function leggi<T, K extends keyof T>(o: T, k: K): T[K] {
  return o[k];
}
```

`T[K]` è il tipo della proprietà `K` di `T`.""",
   'const eroe = { nome: "Ada", vita: 3 };\nfunction leggi<T, K extends keyof T>(o: T, k: K): T[K] {\n  return o[k];\n}\nconsole.log(leggi(eroe, "vita") + 1);',
   'Scrivi `estrai<T, K extends keyof T>(lista: T[], k: K): T[K][]`: per ogni oggetto prende il valore della proprietà `k`.',
   'function estrai<T, K extends keyof T>(lista: T[], k: K): T[K][] {\n  return lista.map((o) => o[k]);\n}',
   'const eroi = [{ nome: "Ada", vita: 3 }, { nome: "Bob", vita: 5 }];\neq("nomi", estrai(eroi, "nome"), ["Ada", "Bob"]);\nconst vite: number[] = estrai(eroi, "vita");\neq("vite", vite, [3, 5]);\n// @ts-expect-error: forza non è una chiave\nestrai(eroi, "forza");',
   ['`K extends keyof T` limita le chiavi ammesse.', '`lista.map((o) => o[k])`']),
 L('05-interfacce-generiche', 'Interfacce generiche',
   """Anche `type` e `interface` possono avere generici:

```typescript
interface Scatola<T> {
  contenuto: T;
  etichetta: string;
}
const s: Scatola<number> = { contenuto: 42, etichetta: "risposta" };
```""",
   'type Coppia<T> = { a: T; b: T };\nconst c: Coppia<string> = { a: "x", b: "y" };\nconsole.log(c.a + c.b);',
   'Definisci `type Risultato<T> = { ok: true; valore: T } | { ok: false; errore: string }` e `dividi(a: number, b: number): Risultato<number>` (errore `"divisione per zero"` se b è 0).',
   'type Risultato<T> = { ok: true; valore: T } | { ok: false; errore: string };\n\nfunction dividi(a: number, b: number): Risultato<number> {\n  if (b === 0) return { ok: false, errore: "divisione per zero" };\n  return { ok: true, valore: a / b };\n}',
   'eq("ok", dividi(6, 3), { ok: true, valore: 2 });\neq("errore", dividi(1, 0), { ok: false, errore: "divisione per zero" });\nconst r: Risultato<string> = { ok: true, valore: "x" };\n// @ts-expect-error: il valore deve essere string\nconst r2: Risultato<string> = { ok: true, valore: 3 };',
   ['Il generico va dopo il nome del tipo: `Risultato<T>`.', 'Restituisci uno dei due oggetti.']),
 L('06-classi-generiche', 'Classi generiche',
   """Una classe può essere generica: il tipo viene fissato quando crei l'oggetto.

```typescript
class Pila<T> {
  private elementi: T[] = [];
  metti(x: T): void { this.elementi.push(x); }
  togli(): T | undefined { return this.elementi.pop(); }
}
const p = new Pila<number>();
```""",
   'class Cassetto<T> {\n  constructor(public oggetto: T) {}\n}\nconsole.log(new Cassetto("chiave").oggetto);',
   'Scrivi la classe `Coda<T>` con i metodi `entra(x: T): void`, `esce(): T | undefined` (il primo entrato) e il getter `lunghezza`.',
   'class Coda<T> {\n  private elementi: T[] = [];\n\n  entra(x: T): void {\n    this.elementi.push(x);\n  }\n\n  esce(): T | undefined {\n    return this.elementi.shift();\n  }\n\n  get lunghezza(): number {\n    return this.elementi.length;\n  }\n}',
   'const c = new Coda<string>();\nc.entra("Ada");\nc.entra("Bob");\neq("lunghezza", c.lunghezza, 2);\neq("esce il primo", c.esce(), "Ada");\n// @ts-expect-error: è una coda di stringhe\nc.entra(3);',
   ['`class Coda<T> { private elementi: T[] = []; ... }`', '`shift()` toglie il primo elemento.']),
], B('Boss: il magazzino generico', 'Il magazziniere conserva qualsiasi cosa, ma senza perdere i tipi.', [
   ('Scrivi `raggruppa<T, K extends keyof T>(lista: T[], k: K): Map<T[K], T[]>`: raggruppa gli oggetti per il valore della proprietà `k`.', 'const g = raggruppa([{ t: "a", n: 1 }, { t: "b", n: 2 }, { t: "a", n: 3 }], "t");\neq("gruppo a", g.get("a"), [{ t: "a", n: 1 }, { t: "a", n: 3 }]);\neq("gruppi", g.size, 2);', ['Parti da `new Map<T[K], T[]>()`.', 'Per ogni oggetto: se la chiave manca crea l\'array, poi `push`.']),
   ('Scrivi la classe `Magazzino<T extends { id: number }>` con `aggiungi(x: T): void`, `trova(id: number): T | undefined` e `tutti(): T[]`.', 'const m = new Magazzino<{ id: number; nome: string }>();\nm.aggiungi({ id: 1, nome: "spada" });\nm.aggiungi({ id: 2, nome: "arco" });\neq("trova", m.trova(2)?.nome, "arco");\neq("manca", m.trova(9), undefined);\neq("tutti", m.tutti().length, 2);', ['Un `private elementi: T[] = [];`.', '`trova` usa `this.elementi.find((x) => x.id === id)`.']),
   ('Aggiungi al `Magazzino` il metodo `aggiorna(id: number, modifiche: Partial<T>): boolean` che applica le modifiche all\'elemento (restituisce false se non esiste). `Partial<T>` è `T` con tutte le proprietà opzionali.', 'const m2 = new Magazzino<{ id: number; nome: string }>();\nm2.aggiungi({ id: 1, nome: "spada" });\neq("aggiornato", m2.aggiorna(1, { nome: "spadone" }), true);\neq("nome nuovo", m2.trova(1)?.nome, "spadone");\neq("inesistente", m2.aggiorna(5, {}), false);', ['Trova l\'indice con `findIndex`.', 'Sostituisci con `{ ...this.elementi[i], ...modifiche }`.']),
 ], 'function raggruppa<T, K extends keyof T>(lista: T[], k: K): Map<T[K], T[]> {\n  const m = new Map<T[K], T[]>();\n  for (const x of lista) {\n    const chiave = x[k];\n    if (!m.has(chiave)) m.set(chiave, []);\n    m.get(chiave)!.push(x);\n  }\n  return m;\n}\n\nclass Magazzino<T extends { id: number }> {\n  private elementi: T[] = [];\n\n  aggiungi(x: T): void {\n    this.elementi.push(x);\n  }\n\n  trova(id: number): T | undefined {\n    return this.elementi.find((x) => x.id === id);\n  }\n\n  tutti(): T[] {\n    return [...this.elementi];\n  }\n\n  aggiorna(id: number, modifiche: Partial<T>): boolean {\n    const i = this.elementi.findIndex((x) => x.id === id);\n    if (i === -1) return false;\n    this.elementi[i] = { ...this.elementi[i], ...modifiche };\n    return true;\n  }\n}'))

# ------------------------------------------------------------ 6
sec('Tipi di utilità', 'Partial, Pick e Omit, Readonly, ReturnType, tipi mappati, type guard', [
 L('01-partial', 'Partial e Required',
   """TypeScript ha tipi pronti che **trasformano** altri tipi:

- `Partial<T>`: tutte le proprietà diventano opzionali
- `Required<T>`: tutte diventano obbligatorie

```typescript
type Impostazioni = { volume: number; tema: string };
function aggiorna(i: Impostazioni, m: Partial<Impostazioni>): Impostazioni {
  return { ...i, ...m };
}
```""",
   'type Opz = { a: number; b: number };\nconst parziale: Partial<Opz> = { a: 1 };\nconsole.log(parziale.b ?? "manca");',
   'Dato il tipo `Config` (già scritto), scrivi `conDefault(c: Partial<Config>): Config` che completa i campi mancanti con `volume: 5` e `muto: false`.',
   'type Config = { volume: number; muto: boolean };\n\nfunction conDefault(c: Partial<Config>): Config {\n  return { volume: 5, muto: false, ...c };\n}',
   'eq("vuota", conDefault({}), { volume: 5, muto: false });\neq("parziale", conDefault({ muto: true }), { volume: 5, muto: true });',
   ['I valori predefiniti prima, poi `...c` li sovrascrive.', '`return { volume: 5, muto: false, ...c };`'],
   start='type Config = { volume: number; muto: boolean };\n\n// scrivi qui conDefault\n'),
 L('02-pick-omit', 'Pick e Omit',
   """- `Pick<T, "a" | "b">`: solo le proprietà scelte
- `Omit<T, "a">`: tutte tranne quelle indicate

```typescript
type Utente = { id: number; nome: string; password: string };
type Pubblico = Omit<Utente, "password">;   // { id; nome }
type Etichetta = Pick<Utente, "nome">;      // { nome }
```""",
   'type P = { x: number; y: number; z: number };\nconst piano: Omit<P, "z"> = { x: 1, y: 2 };\nconsole.log(piano.x + piano.y);',
   'Dato `Utente` (già scritto), definisci `type Pubblico = Omit<Utente, "password">` e `rendiPubblico(u: Utente): Pubblico` che restituisce l\'utente senza la password.',
   'type Utente = { id: number; nome: string; password: string };\n\ntype Pubblico = Omit<Utente, "password">;\n\nfunction rendiPubblico(u: Utente): Pubblico {\n  return { id: u.id, nome: u.nome };\n}',
   'eq("pubblico", rendiPubblico({ id: 1, nome: "Ada", password: "segreta" }), { id: 1, nome: "Ada" });\nconst p: Pubblico = { id: 2, nome: "Bob" };\n// @ts-expect-error: Pubblico non ha password\np.password;',
   ['`type Pubblico = Omit<Utente, "password">;`', 'Costruisci l\'oggetto con solo `id` e `nome`.'],
   start='type Utente = { id: number; nome: string; password: string };\n\n// scrivi qui\n'),
 L('03-readonly-array', 'Readonly',
   """`Readonly<T>` rende tutte le proprietà in sola lettura; `readonly T[]` (o `ReadonlyArray<T>`) è un array che non si può modificare: niente `push`, `sort`, assegnazioni…

```typescript
function somma(numeri: readonly number[]): number {
  numeri.push(1);   // errore!
  return numeri.reduce((s, n) => s + n, 0);
}
```

È un modo per **promettere** che la funzione non tocca i dati ricevuti.""",
   'const fisso: Readonly<{ x: number }> = { x: 1 };\nconsole.log(fisso.x);',
   'Scrivi `ordinati(numeri: readonly number[]): number[]`: restituisce una **copia** ordinata in modo crescente (su un `readonly` non puoi chiamare `sort` direttamente).',
   'function ordinati(numeri: readonly number[]): number[] {\n  return [...numeri].sort((a, b) => a - b);\n}',
   'const n: readonly number[] = [3, 1, 2];\neq("ordinati", ordinati(n), [1, 2, 3]);\neq("originale", n, [3, 1, 2]);',
   ['Copia con `[...numeri]`.', 'Poi `.sort((a, b) => a - b)`.']),
 L('04-returntype', 'Tipi ricavati: typeof e ReturnType',
   """Puoi ricavare un tipo da un valore già esistente:

- `typeof x` (in posizione di tipo): il tipo della variabile `x`
- `ReturnType<typeof f>`: il tipo restituito dalla funzione `f`

```typescript
const base = { vita: 100, forza: 5 };
type Statistiche = typeof base;   // { vita: number; forza: number }
```""",
   'function crea() {\n  return { nome: "Ada", livello: 1 };\n}\ntype Eroe = ReturnType<typeof crea>;\nconst e: Eroe = { nome: "Bob", livello: 2 };\nconsole.log(e.nome);',
   'Data la funzione `nuovoNemico` (già scritta), definisci `type Nemico = ReturnType<typeof nuovoNemico>` e `piuForte(a: Nemico, b: Nemico): Nemico` (a parità, `a`).',
   'function nuovoNemico(nome: string, forza: number) {\n  return { nome, forza, vivo: true };\n}\n\ntype Nemico = ReturnType<typeof nuovoNemico>;\n\nfunction piuForte(a: Nemico, b: Nemico): Nemico {\n  return b.forza > a.forza ? b : a;\n}',
   'const o = nuovoNemico("orco", 5);\nconst t = nuovoNemico("troll", 9);\neq("più forte", piuForte(o, t).nome, "troll");\neq("parità", piuForte(o, nuovoNemico("x", 5)).nome, "orco");\n// @ts-expect-error: a un Nemico serve anche vivo\nconst n: Nemico = { nome: "a", forza: 1 };',
   ['`type Nemico = ReturnType<typeof nuovoNemico>;`', 'Confronta le forze.'],
   start='function nuovoNemico(nome: string, forza: number) {\n  return { nome, forza, vivo: true };\n}\n\n// scrivi qui\n'),
 L('05-mappati', 'Tipi mappati',
   """Un **tipo mappato** costruisce un nuovo tipo passando per ogni chiave di un altro:

```typescript
type Flag<T> = { [K in keyof T]: boolean };

type Eroe = { nome: string; vita: number };
type EroeFlag = Flag<Eroe>;   // { nome: boolean; vita: boolean }
```

È così che sono fatti `Partial`, `Readonly` e gli altri.""",
   'type Testi<T> = { [K in keyof T]: string };\nconst t: Testi<{ a: number }> = { a: "uno" };\nconsole.log(t.a);',
   'Definisci il tipo mappato `Errori<T>` che per ogni chiave di `T` ha un valore `string | null`, e `valida(u: { nome: string; eta: number }): Errori<{ nome: string; eta: number }>` (nome vuoto → `"obbligatorio"`, età negativa → `"non valida"`, altrimenti `null`).',
   'type Errori<T> = { [K in keyof T]: string | null };\n\nfunction valida(u: { nome: string; eta: number }): Errori<{ nome: string; eta: number }> {\n  return {\n    nome: u.nome === "" ? "obbligatorio" : null,\n    eta: u.eta < 0 ? "non valida" : null,\n  };\n}',
   'eq("valido", valida({ nome: "Ada", eta: 3 }), { nome: null, eta: null });\neq("non valido", valida({ nome: "", eta: -1 }), { nome: "obbligatorio", eta: "non valida" });\n// @ts-expect-error: manca la chiave eta\nconst e: Errori<{ nome: string; eta: number }> = { nome: null };',
   ['`type Errori<T> = { [K in keyof T]: string | null };`', 'Restituisci un oggetto con entrambe le chiavi.']),
 L('06-type-guard', 'Type guard personalizzate',
   """Una funzione che restituisce `x is Tipo` è una **type guard**: se restituisce `true`, TypeScript restringe il tipo dove la usi.

```typescript
type Gatto = { miagola: () => string };
type Cane = { abbaia: () => string };

function eGatto(a: Gatto | Cane): a is Gatto {
  return "miagola" in a;
}
```""",
   'function eStringa(x: unknown): x is string {\n  return typeof x === "string";\n}\nconst v: unknown = "ok";\nif (eStringa(v)) console.log(v.toUpperCase());',
   'Definisci `type Punto = { x: number; y: number }` e la type guard `ePunto(v: unknown): v is Punto` (oggetto non null con `x` e `y` numerici). Poi `sommaPunti(lista: unknown[]): number` che somma `x + y` dei soli elementi che sono punti.',
   'type Punto = { x: number; y: number };\n\nfunction ePunto(v: unknown): v is Punto {\n  return typeof v === "object" && v !== null && typeof (v as Punto).x === "number" && typeof (v as Punto).y === "number";\n}\n\nfunction sommaPunti(lista: unknown[]): number {\n  let s = 0;\n  for (const v of lista) if (ePunto(v)) s += v.x + v.y;\n  return s;\n}',
   'eq("punto", ePunto({ x: 1, y: 2 }), true);\neq("null", ePunto(null), false);\neq("incompleto", ePunto({ x: 1 }), false);\neq("somma", sommaPunti([{ x: 1, y: 2 }, "a", { x: 3, y: 4 }, { x: "5", y: 1 }]), 10);',
   ['Controlla `typeof v === "object" && v !== null` prima di leggere le proprietà.', 'Per leggere `x` su `unknown` puoi usare `(v as Punto).x`.']),
], B('Boss: l\'officina dei tipi', 'Il boss costruisce tipi a partire da altri tipi.', [
   ('Dato `type Prodotto = { id: number; nome: string; prezzo: number; scorte: number }` (già scritto), definisci `type Anteprima = Pick<Prodotto, "nome" | "prezzo">` e `anteprima(p: Prodotto): Anteprima`.', 'eq("anteprima", anteprima({ id: 1, nome: "mela", prezzo: 2, scorte: 9 }), { nome: "mela", prezzo: 2 });\nconst a: Anteprima = { nome: "x", prezzo: 1 };\n// @ts-expect-error\na.scorte;', ['`Pick<Prodotto, "nome" | "prezzo">`', 'Costruisci l\'oggetto con le due proprietà.']),
   ('Scrivi `modifica(p: Readonly<Prodotto>, m: Partial<Omit<Prodotto, "id">>): Prodotto`: nuovo prodotto con le modifiche (l\'id non si può cambiare).', 'const p: Prodotto = { id: 1, nome: "mela", prezzo: 2, scorte: 9 };\neq("modificato", modifica(p, { prezzo: 3 }), { id: 1, nome: "mela", prezzo: 3, scorte: 9 });\n// @ts-expect-error: l\'id non è modificabile\nmodifica(p, { id: 5 });', ['`{ ...p, ...m }`', 'Il tipo di `m` esclude già `id`.']),
   ('Definisci `type Filtri<T> = { [K in keyof T]?: (v: T[K]) => boolean }` e `filtra(lista: Prodotto[], f: Filtri<Prodotto>): Prodotto[]`: tiene i prodotti che rispettano **tutti** i filtri presenti.', 'const lista: Prodotto[] = [{ id: 1, nome: "mela", prezzo: 2, scorte: 0 }, { id: 2, nome: "pera", prezzo: 3, scorte: 5 }, { id: 3, nome: "kiwi", prezzo: 9, scorte: 5 }];\neq("filtrati", filtra(lista, { prezzo: (p) => p < 5, scorte: (s) => s > 0 }).map((p) => p.nome), ["pera"]);\neq("nessun filtro", filtra(lista, {}).length, 3);', ['Per ogni prodotto, per ogni chiave di `f`, il filtro deve restituire true.', 'Un modo semplice: `(Object.keys(f) as (keyof Prodotto)[]).every((k) => { const g = f[k] as ((v: unknown) => boolean) | undefined; return !g || g(p[k]); })`.']),
 ], 'type Prodotto = { id: number; nome: string; prezzo: number; scorte: number };\n\ntype Anteprima = Pick<Prodotto, "nome" | "prezzo">;\n\nfunction anteprima(p: Prodotto): Anteprima {\n  return { nome: p.nome, prezzo: p.prezzo };\n}\n\nfunction modifica(p: Readonly<Prodotto>, m: Partial<Omit<Prodotto, "id">>): Prodotto {\n  return { ...p, ...m };\n}\n\ntype Filtri<T> = { [K in keyof T]?: (v: T[K]) => boolean };\n\nfunction filtra(lista: Prodotto[], f: Filtri<Prodotto>): Prodotto[] {\n  const chiavi = Object.keys(f) as (keyof Prodotto)[];\n  return lista.filter((p) =>\n    chiavi.every((k) => {\n      const g = f[k] as ((v: unknown) => boolean) | undefined;\n      return !g || g(p[k]);\n    }),\n  );\n}',
  start='type Prodotto = { id: number; nome: string; prezzo: number; scorte: number };\n\n// scrivi qui\n'))

# ------------------------------------------------------------ 7
sec('Classi tipizzate', 'public e private, proprietà nel costruttore, implements, abstract, enum', [
 L('01-private', 'public e private',
   """In TypeScript le proprietà delle classi si dichiarano con il loro tipo. `private` le rende accessibili **solo dentro la classe**:

```typescript
class Conto {
  private saldo: number = 0;
  deposita(x: number): void { this.saldo += x; }
  get disponibile(): number { return this.saldo; }
}
new Conto().saldo;   // errore: è private
```""",
   'class Segreto {\n  private codice = 42;\n  rivela(): number { return this.codice; }\n}\nconsole.log(new Segreto().rivela());',
   'Scrivi la classe `Salvadanaio` con il campo `private monete: number` (parte da 0), il metodo `inserisci(n: number): void` (ignora i numeri non positivi) e il getter `totale`.',
   'class Salvadanaio {\n  private monete: number = 0;\n\n  inserisci(n: number): void {\n    if (n > 0) this.monete += n;\n  }\n\n  get totale(): number {\n    return this.monete;\n  }\n}',
   'const s = new Salvadanaio();\ns.inserisci(5);\ns.inserisci(-3);\neq("totale", s.totale, 5);\n// @ts-expect-error: monete è private\ns.monete;',
   ['`private monete: number = 0;`', 'Il getter: `get totale(): number { return this.monete; }`.']),
 L('02-parametri-proprieta', 'Proprietà nel costruttore',
   """Scorciatoia: scrivendo un modificatore (`public`, `private`, `readonly`) davanti a un parametro del costruttore, TypeScript crea e assegna la proprietà da solo.

```typescript
class Punto {
  constructor(public x: number, public y: number) {}
}
// equivale a dichiarare x e y e scrivere this.x = x; this.y = y;
```""",
   'class Carta {\n  constructor(public readonly seme: string, public valore: number) {}\n}\nconst c = new Carta("cuori", 7);\nconsole.log(c.seme, c.valore);',
   'Scrivi la classe `Eroe` con il costruttore `(public readonly nome: string, private vita: number = 100)` e i metodi `colpito(d: number): void` (minimo 0) e `vivo(): boolean`.',
   'class Eroe {\n  constructor(public readonly nome: string, private vita: number = 100) {}\n\n  colpito(d: number): void {\n    this.vita = Math.max(0, this.vita - d);\n  }\n\n  vivo(): boolean {\n    return this.vita > 0;\n  }\n}',
   'const e = new Eroe("Ada", 10);\ne.colpito(4);\neq("vivo", e.vivo(), true);\ne.colpito(50);\neq("sconfitto", e.vivo(), false);\neq("nome", new Eroe("Bob").nome, "Bob");\n// @ts-expect-error: nome è readonly\ne.nome = "X";',
   ['Il costruttore può avere il corpo vuoto `{}`.', 'Nei metodi usa `this.vita`.']),
 L('03-implements', 'Classi che rispettano un contratto: implements',
   """`implements` obbliga una classe ad avere tutto quello che chiede un'interfaccia. Classi diverse possono rispettare la stessa interfaccia ed essere usate allo stesso modo:

```typescript
interface Forma {
  area(): number;
}
class Quadrato implements Forma {
  constructor(private lato: number) {}
  area(): number { return this.lato ** 2; }
}
```""",
   'interface Suono { verso(): string }\nclass Gatto implements Suono {\n  verso(): string { return "miao"; }\n}\nconsole.log(new Gatto().verso());',
   'Data l\'interfaccia `Forma` (già scritta), crea `Rettangolo(base, altezza)` e `Cerchio(raggio)` che la implementano, e `areaTotale(forme: Forma[]): number`.',
   'interface Forma {\n  area(): number;\n}\n\nclass Rettangolo implements Forma {\n  constructor(private base: number, private altezza: number) {}\n  area(): number {\n    return this.base * this.altezza;\n  }\n}\n\nclass Cerchio implements Forma {\n  constructor(private raggio: number) {}\n  area(): number {\n    return Math.PI * this.raggio ** 2;\n  }\n}\n\nfunction areaTotale(forme: Forma[]): number {\n  return forme.reduce((s, f) => s + f.area(), 0);\n}',
   'eq("rettangolo", new Rettangolo(2, 3).area(), 6);\neq("totale", areaTotale([new Rettangolo(1, 1), new Cerchio(1)]), 1 + Math.PI);',
   ['`class Rettangolo implements Forma { ... }`', 'Ogni classe deve avere il metodo `area(): number`.'],
   start='interface Forma {\n  area(): number;\n}\n\n// scrivi qui\n'),
 L('04-abstract', 'Classi astratte',
   """Una classe `abstract` non si può creare con `new`: è una base comune. I metodi `abstract` non hanno corpo e **devono** essere scritti dalle sottoclassi.

```typescript
abstract class Nemico {
  constructor(public nome: string) {}
  abstract danno(): number;
  descrivi(): string { return `${this.nome} fa ${this.danno()} danni`; }
}
```""",
   'abstract class Veicolo {\n  abstract ruote(): number;\n}\nclass Auto extends Veicolo {\n  ruote(): number { return 4; }\n}\nconsole.log(new Auto().ruote());',
   'Data la classe astratta `Nemico` (già scritta), crea `Slime` (danno 2) e `Drago` (danno 30, ma 60 se il nome contiene `"Antico"`).',
   'abstract class Nemico {\n  constructor(public nome: string) {}\n  abstract danno(): number;\n  descrivi(): string {\n    return `${this.nome} fa ${this.danno()} danni`;\n  }\n}\n\nclass Slime extends Nemico {\n  danno(): number {\n    return 2;\n  }\n}\n\nclass Drago extends Nemico {\n  danno(): number {\n    return this.nome.includes("Antico") ? 60 : 30;\n  }\n}',
   'eq("slime", new Slime("Blob").descrivi(), "Blob fa 2 danni");\neq("drago", new Drago("Fumo").danno(), 30);\neq("antico", new Drago("Drago Antico").danno(), 60);\n// @ts-expect-error: una classe astratta non si crea\nnew Nemico("x");',
   ['`class Slime extends Nemico { danno(): number { return 2; } }`', 'Nel Drago usa `this.nome.includes("Antico")`.'],
   start='abstract class Nemico {\n  constructor(public nome: string) {}\n  abstract danno(): number;\n  descrivi(): string {\n    return `${this.nome} fa ${this.danno()} danni`;\n  }\n}\n\n// scrivi qui Slime e Drago\n'),
 L('05-enum', 'Enumerazioni: enum',
   """Un `enum` dà un nome a un insieme di costanti:

```typescript
enum Direzione {
  Nord = "N",
  Sud = "S",
}
let d: Direzione = Direzione.Nord;   // "N"
```

Spesso, al posto degli `enum`, si usa un'unione di letterali (`"N" | "S"`): fanno lo stesso lavoro senza codice in più.""",
   'enum Livello {\n  Facile = 1,\n  Medio = 2,\n  Difficile = 3,\n}\nconsole.log(Livello.Medio * 10);',
   'Definisci `enum Seme { Cuori = "C", Picche = "P" }` e `colore(s: Seme): string` che restituisce `"rosso"` per i cuori e `"nero"` per le picche.',
   'enum Seme {\n  Cuori = "C",\n  Picche = "P",\n}\n\nfunction colore(s: Seme): string {\n  return s === Seme.Cuori ? "rosso" : "nero";\n}',
   'eq("cuori", colore(Seme.Cuori), "rosso");\neq("picche", colore(Seme.Picche), "nero");\neq("valore", Seme.Cuori, "C");',
   ['`enum Seme { Cuori = "C", Picche = "P" }`', 'Confronta con `Seme.Cuori`.']),
], B('Boss: il Re Spettro dei tipi', 'L\'ultimo boss di TypeScript mette insieme classi, interfacce e generici.', [
   ('Definisci l\'interfaccia `Combattente` con `readonly nome: string`, `vita: number` e `attacca(altro: Combattente): void`; poi la classe astratta `Base implements Combattente` con il costruttore `(public readonly nome: string, public vita: number)`, il metodo astratto `forza(): number` e `attacca` che toglie `forza()` alla vita dell\'altro (minimo 0).', 'class Prova extends Base {\n  forza(): number { return 7; }\n}\nconst a = new Prova("A", 10);\nconst b = new Prova("B", 10);\na.attacca(b);\neq("colpo", b.vita, 3);\na.attacca(b);\neq("minimo 0", b.vita, 0);', ['`abstract class Base implements Combattente { ... }`', '`attacca(altro: Combattente): void { altro.vita = Math.max(0, altro.vita - this.forza()); }`']),
   ('Crea `Guerriero extends Base` (forza 8) e `Mago extends Base` con `private mana = 20`: la sua forza è 15 finché ha almeno 10 mana (ogni attacco ne consuma 10), poi 2.', 'const m = new Mago("M", 50);\nconst bersaglio = new Guerriero("G", 100);\nm.attacca(bersaglio);\nm.attacca(bersaglio);\nm.attacca(bersaglio);\neq("danni del mago", bersaglio.vita, 100 - 15 - 15 - 2);', ['Nel Mago ridefinisci `attacca` oppure consuma mana in `forza()`.', 'Esempio: `forza(): number { if (this.mana >= 10) { this.mana -= 10; return 15; } return 2; }`.']),
   ('Scrivi `torneo<T extends Combattente>(squadra: T[]): T | undefined`: il combattente con più vita (a parità il primo), `undefined` se la squadra è vuota.', 'const sq = [new Guerriero("G", 5), new Mago("M", 9), new Guerriero("H", 9)];\neq("vince", torneo(sq)?.nome, "M");\neq("vuota", torneo([]), undefined);', ['Un ciclo che tiene il migliore.', 'Aggiorna solo se la vita è strettamente maggiore.']),
 ], 'interface Combattente {\n  readonly nome: string;\n  vita: number;\n  attacca(altro: Combattente): void;\n}\n\nabstract class Base implements Combattente {\n  constructor(public readonly nome: string, public vita: number) {}\n  abstract forza(): number;\n  attacca(altro: Combattente): void {\n    altro.vita = Math.max(0, altro.vita - this.forza());\n  }\n}\n\nclass Guerriero extends Base {\n  forza(): number {\n    return 8;\n  }\n}\n\nclass Mago extends Base {\n  private mana = 20;\n  forza(): number {\n    if (this.mana >= 10) {\n      this.mana -= 10;\n      return 15;\n    }\n    return 2;\n  }\n}\n\nfunction torneo<T extends Combattente>(squadra: T[]): T | undefined {\n  let migliore: T | undefined;\n  for (const c of squadra) if (!migliore || c.vita > migliore.vita) migliore = c;\n  return migliore;\n}'))
