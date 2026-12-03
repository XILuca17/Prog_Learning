# Corso di HTML e CSS: un concetto per livello. Vedi scripts/course/build.py
# I test sono JavaScript eseguito dentro la pagina: check, el(sel), all(sel), css(sel, proprietà), text(sel).
FENCE = 'html'
TEST_FENCE = 'javascript'
COMMENT = '<!-- scrivi qui -->'
S = []

# regole CSS della pagina (per media query e pseudo-classi, che non si vedono nello stile calcolato)
REGOLE = 'const regole = [...document.styleSheets].flatMap((s) => [...s.cssRules]);\n'


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start=None):
    d = dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol)
    if start:
        d['start'] = start
    return d


def C(html, rules=None):
    """Pagina con un blocco <style>: senza regole è il codice iniziale (da completare)."""
    body = rules if rules is not None else '/* scrivi qui */'
    body = '\n'.join('  ' + r for r in body.split('\n'))
    return f'<style>\n{body}\n</style>\n\n{html}\n'


# ------------------------------------------------------------ 1
sec('I primi tag', 'titoli, paragrafi, enfasi, liste, link, immagini', [
 L('01-titoli', 'Titoli: h1 e h2',
   """Una pagina HTML è fatta di **tag**: parole tra `< >` che racchiudono il contenuto, con un'apertura e una chiusura con la barra:

```html
<h1>Titolo principale</h1>
<h2>Sottotitolo</h2>
```

Ci sono sei livelli di titolo, da `<h1>` (il più importante) a `<h6>`. Di solito c'è **un solo** `<h1>` per pagina.""",
   '<h1>Il mio diario di gioco</h1>\n<h2>Livello 1</h2>',
   'Scrivi un titolo principale `PixelCode` e sotto un sottotitolo `Impara a programmare`.',
   '<h1>PixelCode</h1>\n<h2>Impara a programmare</h2>',
   'check("titolo h1", text("h1") === "PixelCode", "serve <h1>PixelCode</h1>");\ncheck("sottotitolo h2", text("h2") === "Impara a programmare", "serve <h2>Impara a programmare</h2>");',
   ['Il titolo: `<h1>PixelCode</h1>`.', 'Il sottotitolo usa `<h2>`.']),
 L('02-paragrafi', 'Paragrafi',
   """Il testo normale va nei **paragrafi** `<p>`. Il browser ignora gli a capo nel codice: ogni paragrafo è un blocco separato.

```html
<p>Questo è il primo paragrafo.</p>
<p>E questo è il secondo.</p>
```""",
   '<h1>Ricetta</h1>\n<p>Mescola gli ingredienti.</p>\n<p>Cuoci per 20 minuti.</p>',
   'Sotto il titolo `Il drago`, scrivi **due paragrafi**: `Vive in montagna.` e `Ama l\'oro.`',
   '<h1>Il drago</h1>\n<p>Vive in montagna.</p>\n<p>Ama l\'oro.</p>',
   'const p = all("p");\ncheck("due paragrafi", p.length === 2, "servono 2 tag <p>");\ncheck("primo", p[0] && p[0].textContent.trim() === "Vive in montagna.", "il primo paragrafo: Vive in montagna.");\ncheck("secondo", p[1] && p[1].textContent.trim() === "Ama l\'oro.", "il secondo paragrafo: Ama l\'oro.");\ncheck("titolo", text("h1") === "Il drago");',
   ['Un `<p>...</p>` per ogni paragrafo.', 'Il titolo resta in `<h1>`.'], start='<h1>Il drago</h1>\n<!-- scrivi qui -->\n'),
 L('03-enfasi', 'Grassetto e corsivo',
   """Dentro un testo puoi dare importanza ad alcune parole:

- `<strong>` = **importante** (di solito in grassetto)
- `<em>` = *enfasi* (di solito in corsivo)

```html
<p>Non toccare il <strong>pulsante rosso</strong>, <em>davvero</em>.</p>
```

I tag si possono mettere uno dentro l'altro, ma vanno chiusi nell'ordine giusto.""",
   '<p>La pozione è <strong>molto</strong> potente.</p>',
   'Scrivi il paragrafo `Attenzione: il ponte è fragile` con la parola `Attenzione` in `<strong>` e la parola `fragile` in `<em>`.',
   '<p><strong>Attenzione</strong>: il ponte è <em>fragile</em></p>',
   'check("strong", text("p strong") === "Attenzione", "Attenzione va dentro <strong>");\ncheck("em", text("p em") === "fragile", "fragile va dentro <em>");\ncheck("frase completa", text("p") === "Attenzione: il ponte è fragile", "il paragrafo deve dire: Attenzione: il ponte è fragile");',
   ['Tutto dentro un solo `<p>`.', '`<p><strong>Attenzione</strong>: il ponte è <em>fragile</em></p>`']),
 L('04-ul', 'Elenchi puntati',
   """Un **elenco puntato** è un `<ul>` (unordered list) che contiene un `<li>` (list item) per ogni voce:

```html
<ul>
  <li>Spada</li>
  <li>Scudo</li>
</ul>
```""",
   '<h2>Zaino</h2>\n<ul>\n  <li>Corda</li>\n  <li>Torcia</li>\n</ul>',
   'Crea un elenco puntato con tre voci: `Mela`, `Pane`, `Formaggio`.',
   '<ul>\n  <li>Mela</li>\n  <li>Pane</li>\n  <li>Formaggio</li>\n</ul>',
   'const voci = all("ul > li").map((li) => li.textContent.trim());\ncheck("tre voci", voci.length === 3, "servono 3 <li> dentro <ul>");\ncheck("voci giuste", voci.join(",") === "Mela,Pane,Formaggio", "le voci: Mela, Pane, Formaggio");',
   ['Un `<ul>` che contiene i `<li>`.', 'Una voce per `<li>`.']),
 L('05-ol', 'Elenchi numerati',
   """Se l'ordine conta (passi, classifiche) si usa `<ol>` (ordered list): il browser numera le voci da solo.

```html
<ol>
  <li>Accendi il forno</li>
  <li>Inforna</li>
</ol>
```""",
   '<ol>\n  <li>Oro</li>\n  <li>Argento</li>\n  <li>Bronzo</li>\n</ol>',
   'Scrivi i passi per salvare la partita in un elenco **numerato**: `Apri il menu`, `Scegli Salva`, `Conferma`.',
   '<ol>\n  <li>Apri il menu</li>\n  <li>Scegli Salva</li>\n  <li>Conferma</li>\n</ol>',
   'const voci = all("ol > li").map((li) => li.textContent.trim());\ncheck("elenco numerato", el("ol") !== null, "serve un <ol>");\ncheck("passi", voci.join("|") === "Apri il menu|Scegli Salva|Conferma", "tre <li> nell\'ordine giusto");\ncheck("niente ul", el("ul") === null, "qui l\'elenco deve essere numerato (ol), non puntato");',
   ['`<ol>` invece di `<ul>`.', 'Tre `<li>` nell\'ordine.']),
 L('06-link', 'Collegamenti: a e href',
   """Un **link** si crea con `<a>`. L'indirizzo va nell'**attributo** `href`, scritto dentro il tag di apertura:

```html
<a href="https://example.com">Visita il sito</a>
```

Gli attributi hanno la forma `nome="valore"`. Con `href="#fondo"` il link porta a un elemento della stessa pagina con `id="fondo"`.""",
   '<p>Leggi le <a href="regole.html">regole del gioco</a>.</p>',
   'Crea un link con testo `Documentazione` che porta a `https://developer.mozilla.org`.',
   '<a href="https://developer.mozilla.org">Documentazione</a>',
   'const a = el("a");\ncheck("link", a !== null, "serve un tag <a>");\ncheck("indirizzo", a && a.getAttribute("href") === "https://developer.mozilla.org", "href deve essere https://developer.mozilla.org");\ncheck("testo", text("a") === "Documentazione", "il testo del link: Documentazione");',
   ['`<a href="...">testo</a>`', 'L\'indirizzo va tra virgolette nell\'attributo `href`.']),
 L('07-img', 'Immagini: img e alt',
   """Un'immagine si inserisce con `<img>`, che **non ha chiusura**. Servono due attributi:

- `src`: dove si trova l'immagine
- `alt`: una descrizione del contenuto, letta da chi non vede l'immagine (e mostrata se non si carica)

```html
<img src="drago.png" alt="Un drago rosso che sputa fuoco">
```""",
   '<img src="mappa.png" alt="Mappa del regno con tre castelli">',
   'Inserisci un\'immagine con `src="eroe.png"` e una descrizione `alt` di almeno 10 caratteri.',
   '<img src="eroe.png" alt="Eroe con spada e mantello blu">',
   'const i = el("img");\ncheck("immagine", i !== null, "serve un tag <img>");\ncheck("src", i && i.getAttribute("src") === "eroe.png", "src deve essere eroe.png");\ncheck("alt descrittivo", i && (i.getAttribute("alt") || "").trim().length >= 10, "alt deve descrivere l\'immagine (almeno 10 caratteri)");',
   ['`<img src="eroe.png" alt="...">`', 'Descrivi cosa si vede, ad esempio "Eroe con spada e mantello".']),
], B('Boss: la pagina del cavaliere', 'Il primo boss vuole una pagina completa. Aggiungi un pezzo per fase, sotto quello che hai già scritto.', [
   ('Scrivi il titolo `Sir Pixel` (h1) e un paragrafo che contenga la parola `coraggioso` in `<strong>`.', 'check("titolo", text("h1") === "Sir Pixel", "serve <h1>Sir Pixel</h1>");\ncheck("strong", text("p strong") === "coraggioso", "serve <strong>coraggioso</strong> dentro un paragrafo");', ['`<h1>Sir Pixel</h1>`', '`<p>Un cavaliere <strong>coraggioso</strong>.</p>`']),
   ('Aggiungi un `<h2>Imprese</h2>` e un elenco **numerato** con almeno 3 imprese.', 'check("h2", text("h2") === "Imprese", "serve <h2>Imprese</h2>");\ncheck("imprese", all("ol > li").length >= 3, "servono almeno 3 <li> in un <ol>");', ['`<ol>` con tre `<li>`.', 'Il testo delle imprese è libero.']),
   ('Aggiungi un\'immagine `cavaliere.png` con un `alt` di almeno 10 caratteri e un link `Contatti` che porta a `#contatti`.', 'const i = el("img");\ncheck("immagine", i && i.getAttribute("src") === "cavaliere.png" && (i.getAttribute("alt") || "").length >= 10, "img con src cavaliere.png e alt descrittivo");\nconst a = [...document.querySelectorAll("a")].find((x) => x.textContent.trim() === "Contatti");\ncheck("link", a && a.getAttribute("href") === "#contatti", "un link Contatti con href=\\"#contatti\\"");', ['`<img src="cavaliere.png" alt="...">`', '`<a href="#contatti">Contatti</a>`']),
 ], '<h1>Sir Pixel</h1>\n<p>Un cavaliere <strong>coraggioso</strong> del regno di Bit.</p>\n\n<h2>Imprese</h2>\n<ol>\n  <li>Ha sconfitto il drago del bug</li>\n  <li>Ha attraversato il ponte fragile</li>\n  <li>Ha salvato il castello</li>\n</ol>\n\n<img src="cavaliere.png" alt="Il cavaliere Sir Pixel in armatura">\n<a href="#contatti">Contatti</a>'))

# ------------------------------------------------------------ 2
sec('Struttura della pagina', 'id e class, header/nav/main/footer, section e article, div e span, button', [
 L('01-attributi', 'id e class',
   """Due attributi servono a **dare un nome** agli elementi (li userai molto con il CSS):

- `id="..."`: un nome **unico** nella pagina
- `class="..."`: un'etichetta che **più elementi** possono condividere (anche più classi separate da spazio)

```html
<p id="intro">Benvenuto!</p>
<p class="nota">Ricorda di salvare.</p>
<p class="nota importante">Non spegnere!</p>
```""",
   '<h2 id="inizio">Inizio</h2>\n<p class="dialogo">Ciao, viaggiatore.</p>',
   'Scrivi un paragrafo con `id="saluto"` e testo `Benvenuto`, poi due paragrafi con la classe `consiglio`.',
   '<p id="saluto">Benvenuto</p>\n<p class="consiglio">Salva spesso.</p>\n<p class="consiglio">Esplora tutto.</p>',
   'check("id saluto", text("#saluto") === "Benvenuto", "serve un elemento con id=\\"saluto\\" e testo Benvenuto");\ncheck("due consigli", all(".consiglio").length === 2, "servono 2 elementi con class=\\"consiglio\\"");',
   ['`<p id="saluto">Benvenuto</p>`', '`<p class="consiglio">...</p>` due volte.']),
 L('02-semantica', 'header, main e footer',
   """L'HTML moderno ha tag che descrivono le **parti** di una pagina (tag *semantici*): aiutano i motori di ricerca e chi usa un lettore di schermo.

```html
<header>Logo e titolo</header>
<main>Il contenuto principale</main>
<footer>© 2026 PixelCode</footer>
```""",
   '<header>\n  <h1>Gazzetta del Regno</h1>\n</header>\n<main>\n  <p>Notizie del giorno.</p>\n</main>\n<footer>\n  <p>Redazione di Bit</p>\n</footer>',
   'Struttura la pagina con un `<header>` che contiene un `<h1>`, un `<main>` con almeno un paragrafo e un `<footer>`.',
   '<header>\n  <h1>Il mio sito</h1>\n</header>\n<main>\n  <p>Benvenuto nel mio sito.</p>\n</main>\n<footer>\n  <p>Fatto con PixelCode</p>\n</footer>',
   'check("header con h1", el("header h1") !== null, "serve un <h1> dentro <header>");\ncheck("main con paragrafo", el("main p") !== null, "serve un <p> dentro <main>");\ncheck("footer", el("footer") !== null, "serve un <footer>");\ncheck("un solo main", all("main").length === 1, "ci deve essere un solo <main>");',
   ['Tre blocchi: `<header>`, `<main>`, `<footer>`.', 'Il titolo va dentro l\'header.']),
 L('03-nav', 'Il menu: nav',
   """Il menu di navigazione va in `<nav>`, di solito come elenco di link:

```html
<nav>
  <ul>
    <li><a href="#home">Home</a></li>
    <li><a href="#gioca">Gioca</a></li>
  </ul>
</nav>
```""",
   '<nav>\n  <a href="#mappa">Mappa</a>\n  <a href="#zaino">Zaino</a>\n</nav>',
   'Crea un menu `<nav>` con un elenco di 3 link: `Home` (`#home`), `Livelli` (`#livelli`), `Negozio` (`#negozio`).',
   '<nav>\n  <ul>\n    <li><a href="#home">Home</a></li>\n    <li><a href="#livelli">Livelli</a></li>\n    <li><a href="#negozio">Negozio</a></li>\n  </ul>\n</nav>',
   'const link = all("nav li a");\ncheck("tre link nel menu", link.length === 3, "servono 3 link in <li> dentro <nav>");\ncheck("destinazioni", link.map((a) => a.getAttribute("href")).join(" ") === "#home #livelli #negozio", "gli href: #home, #livelli, #negozio");\ncheck("testi", link.map((a) => a.textContent.trim()).join(" ") === "Home Livelli Negozio", "i testi: Home, Livelli, Negozio");',
   ['`<nav>` → `<ul>` → `<li>` → `<a>`.', 'Ogni `<li>` contiene un link.']),
 L('04-section', 'section e article',
   """- `<section>`: una **sezione** tematica della pagina, di solito con un titolo
- `<article>`: un contenuto **indipendente** (un post, una scheda, una notizia)

```html
<section>
  <h2>Ultime notizie</h2>
  <article>
    <h3>Nuovo boss!</h3>
    <p>È arrivato il Kraken.</p>
  </article>
</section>
```""",
   '<section>\n  <h2>Recensioni</h2>\n  <article><p>Bellissimo!</p></article>\n</section>',
   'Crea una `<section>` con titolo `<h2>Eroi</h2>` che contiene **due** `<article>`, ciascuno con un `<h3>` (il nome) e un paragrafo.',
   '<section>\n  <h2>Eroi</h2>\n  <article>\n    <h3>Ada</h3>\n    <p>Maga dei numeri.</p>\n  </article>\n  <article>\n    <h3>Bob</h3>\n    <p>Guerriero dei bit.</p>\n  </article>\n</section>',
   'check("titolo sezione", text("section > h2") === "Eroi", "serve <h2>Eroi</h2> dentro la section");\nconst art = all("section article");\ncheck("due articoli", art.length === 2, "servono 2 <article> nella section");\ncheck("articoli completi", art.length === 2 && art.every((a) => a.querySelector("h3") && a.querySelector("p")), "ogni article ha un <h3> e un <p>");',
   ['Gli `<article>` vanno dentro la `<section>`.', 'Ogni article: `<h3>` + `<p>`.']),
 L('05-div-span', 'Contenitori generici: div e span',
   """Quando nessun tag semantico va bene si usano i contenitori generici, utili soprattutto per il CSS:

- `<div>`: un **blocco** (va a capo)
- `<span>`: un pezzo **dentro una riga** di testo

```html
<div class="scheda">
  <p>Vita: <span class="valore">80</span></p>
</div>
```""",
   '<div class="barra">\n  Oro: <span id="oro">120</span>\n</div>',
   'Crea un `<div>` con classe `statistiche` che contiene due paragrafi: `Forza: 7` e `Agilità: 9`, con i numeri dentro uno `<span class="num">`.',
   '<div class="statistiche">\n  <p>Forza: <span class="num">7</span></p>\n  <p>Agilità: <span class="num">9</span></p>\n</div>',
   'check("div", el("div.statistiche") !== null, "serve <div class=\\"statistiche\\">");\nconst n = all(".statistiche .num").map((s) => s.textContent.trim());\ncheck("numeri negli span", n.join(",") === "7,9", "i numeri 7 e 9 in <span class=\\"num\\">");\ncheck("span", all(".statistiche span.num").length === 2, "usa due <span>");\ncheck("testo", all(".statistiche p").map((p) => p.textContent.trim()).join("|") === "Forza: 7|Agilità: 9", "i paragrafi: Forza: 7 e Agilità: 9");',
   ['`<div class="statistiche">` contiene i due `<p>`.', '`<p>Forza: <span class="num">7</span></p>`']),
 L('06-button', 'Pulsanti',
   """Per un'azione si usa `<button>`, non un link. L'attributo `type="button"` dice che non invia nessun modulo; `disabled` lo rende non cliccabile.

```html
<button type="button">Attacca</button>
<button type="button" disabled>Fuga</button>
```""",
   '<button type="button">Gioca</button>',
   'Crea due pulsanti `type="button"`: `Salva` e `Carica`; il secondo deve essere **disabilitato**.',
   '<button type="button">Salva</button>\n<button type="button" disabled>Carica</button>',
   'const b = all("button");\ncheck("due pulsanti", b.length === 2, "servono 2 <button>");\ncheck("testi", b.map((x) => x.textContent.trim()).join(",") === "Salva,Carica", "i pulsanti: Salva e Carica");\ncheck("tipo button", b.every((x) => x.getAttribute("type") === "button"), "entrambi con type=\\"button\\"");\ncheck("Carica disabilitato", b[1] && b[1].disabled && !b[0].disabled, "solo Carica deve avere disabled");',
   ['`<button type="button">Salva</button>`', 'Al secondo aggiungi l\'attributo `disabled`.']),
], B('Boss: il portale del regno', 'Costruisci la struttura di un sito vero, fase dopo fase.', [
   ('Crea un `<header>` con un `<h1>` e un `<nav>` con almeno 3 link.', 'check("h1", el("header h1") !== null, "un <h1> nell\'header");\ncheck("menu", all("header nav a").length >= 3, "almeno 3 link in un <nav> dentro l\'header");', ['Il `<nav>` va dentro l\'`<header>`.', 'Puoi usare `<ul>` e `<li>` per i link.']),
   ('Aggiungi un `<main>` con una `<section id="notizie">` che contiene almeno 2 `<article>` con un `<h3>` ciascuno.', 'check("section", el("main section#notizie") !== null, "una <section id=\\"notizie\\"> dentro <main>");\ncheck("articoli", all("#notizie article h3").length >= 2, "almeno 2 article con <h3>");', ['`<main><section id="notizie">...</section></main>`', 'Ogni `<article>` con il suo `<h3>`.']),
   ('Aggiungi un `<footer>` con un `<button type="button">` di testo `Torna su` e un `<span class="anno">` con l\'anno.', 'check("pulsante", el("footer button[type=button]") && text("footer button") === "Torna su", "un button Torna su nel footer");\ncheck("anno", /^\\d{4}$/.test(text("footer span.anno") || ""), "uno <span class=\\"anno\\"> con un anno di 4 cifre");', ['`<footer><button type="button">Torna su</button></footer>`', '`<span class="anno">2026</span>`']),
 ], '<header>\n  <h1>Regno di Bit</h1>\n  <nav>\n    <ul>\n      <li><a href="#notizie">Notizie</a></li>\n      <li><a href="#eroi">Eroi</a></li>\n      <li><a href="#mappa">Mappa</a></li>\n    </ul>\n  </nav>\n</header>\n\n<main>\n  <section id="notizie">\n    <h2>Notizie</h2>\n    <article>\n      <h3>Nuovo ponte</h3>\n      <p>Costruito sul fiume dei dati.</p>\n    </article>\n    <article>\n      <h3>Festa al castello</h3>\n      <p>Sabato si balla.</p>\n    </article>\n  </section>\n</main>\n\n<footer>\n  <p>Regno di Bit, <span class="anno">2026</span></p>\n  <button type="button">Torna su</button>\n</footer>'))

# ------------------------------------------------------------ 3
sec('Moduli', 'form, input e label, tipi di input, required, select, checkbox e radio, textarea', [
 L('01-input', 'Campi di testo e label',
   """Un modulo (`<form>`) raccoglie dati. Ogni campo `<input>` deve avere una `<label>` collegata: il `for` della label è uguale all'`id` del campo. Così, toccando l'etichetta, si attiva il campo (e i lettori di schermo la leggono).

```html
<form>
  <label for="nome">Nome</label>
  <input id="nome" name="nome" type="text">
</form>
```""",
   '<label for="citta">Città</label>\n<input id="citta" type="text">',
   'Dentro il form, crea un campo di testo con `id="eroe"` e la sua label `Nome dell\'eroe`.',
   '<form>\n  <label for="eroe">Nome dell\'eroe</label>\n  <input id="eroe" name="eroe" type="text">\n</form>',
   'const i = el("form input#eroe");\ncheck("campo", i && i.type === "text", "serve un <input type=\\"text\\" id=\\"eroe\\"> nel form");\nconst l = el("label[for=eroe]");\ncheck("label collegata", l && l.textContent.trim() === "Nome dell\'eroe", "serve <label for=\\"eroe\\">Nome dell\'eroe</label>");',
   ['`for` della label = `id` dell\'input.', '`<input id="eroe" type="text">`'], start='<form>\n  <!-- scrivi qui -->\n</form>\n'),
 L('02-tipi', 'Tipi di input',
   """L'attributo `type` cambia il campo (e la tastiera sul telefono):

| type | per |
|---|---|
| `email` | indirizzi email |
| `number` | numeri (con `min`, `max`) |
| `password` | testo nascosto |
| `date` | date |""",
   '<label for="eta">Età</label>\n<input id="eta" type="number" min="0" max="120">',
   'Crea un campo `email` con `id="mail"` e un campo `number` con `id="livello"` che accetta valori da 1 a 99, entrambi con la loro label.',
   '<form>\n  <label for="mail">Email</label>\n  <input id="mail" type="email">\n\n  <label for="livello">Livello</label>\n  <input id="livello" type="number" min="1" max="99">\n</form>',
   'const m = el("#mail");\ncheck("email", m && m.type === "email", "serve <input type=\\"email\\" id=\\"mail\\">");\nconst n = el("#livello");\ncheck("number", n && n.type === "number", "serve <input type=\\"number\\" id=\\"livello\\">");\ncheck("limiti", n && n.min === "1" && n.max === "99", "min=\\"1\\" e max=\\"99\\"");\ncheck("label", el("label[for=mail]") && el("label[for=livello]"), "ogni campo ha la sua label");',
   ['`type="email"` e `type="number"`.', 'I limiti: `min="1" max="99"`.'], start='<form>\n  <!-- scrivi qui -->\n</form>\n'),
 L('03-required', 'Campi obbligatori',
   """Il browser può controllare i dati da solo, prima dell'invio:

- `required`: il campo non può restare vuoto
- `minlength` / `maxlength`: lunghezza minima / massima del testo
- `placeholder`: un esempio grigio dentro il campo (non sostituisce la label!)

```html
<input id="pw" type="password" required minlength="8">
```""",
   '<input id="codice" type="text" required maxlength="6" placeholder="ABC123">',
   'Crea un campo password `id="pw"` obbligatorio e di almeno 8 caratteri (con label), e un pulsante `<button type="submit">Entra</button>`.',
   '<form>\n  <label for="pw">Password</label>\n  <input id="pw" type="password" required minlength="8">\n  <button type="submit">Entra</button>\n</form>',
   'const p = el("#pw");\ncheck("password", p && p.type === "password", "serve un input password con id=\\"pw\\"");\ncheck("obbligatorio", p && p.required, "aggiungi required");\ncheck("minimo 8", p && p.minLength === 8, "aggiungi minlength=\\"8\\"");\ncheck("label", el("label[for=pw]") !== null, "serve la label");\ncheck("invio", el("form button[type=submit]") && text("form button") === "Entra", "serve il pulsante submit Entra");',
   ['`<input id="pw" type="password" required minlength="8">`', 'Il pulsante va dentro il form.'], start='<form>\n  <!-- scrivi qui -->\n</form>\n'),
 L('04-select', 'Menu a tendina: select',
   """`<select>` mostra un menu di scelte, ognuna in un `<option>`. Il `value` è il dato inviato, il testo è quello mostrato; `selected` sceglie quella iniziale.

```html
<label for="classe">Classe</label>
<select id="classe">
  <option value="mago">Mago</option>
  <option value="ladro" selected>Ladro</option>
</select>
```""",
   '<select id="mondo">\n  <option value="1">Foresta</option>\n  <option value="2">Deserto</option>\n</select>',
   'Crea un `<select id="difficolta">` (con label) con le opzioni `facile`, `normale`, `difficile` (value in minuscolo), con `normale` selezionata all\'inizio.',
   '<form>\n  <label for="difficolta">Difficoltà</label>\n  <select id="difficolta">\n    <option value="facile">Facile</option>\n    <option value="normale" selected>Normale</option>\n    <option value="difficile">Difficile</option>\n  </select>\n</form>',
   'const s = el("select#difficolta");\ncheck("select", s !== null, "serve <select id=\\"difficolta\\">");\ncheck("opzioni", s && [...s.options].map((o) => o.value).join(",") === "facile,normale,difficile", "tre option con value facile, normale, difficile");\ncheck("normale iniziale", s && s.value === "normale", "normale deve avere selected");\ncheck("label", el("label[for=difficolta]") !== null, "serve la label");',
   ['Tre `<option value="...">` dentro il select.', '`selected` sull\'opzione normale.'], start='<form>\n  <!-- scrivi qui -->\n</form>\n'),
 L('05-scelte', 'Caselle e scelte: checkbox e radio',
   """- `type="checkbox"`: una casella sì/no (`checked` = spuntata)
- `type="radio"`: una scelta tra più opzioni; i radio dello **stesso gruppo** hanno lo stesso `name`, così se ne può scegliere uno solo

```html
<input id="news" type="checkbox"> <label for="news">Newsletter</label>

<input id="m" type="radio" name="taglia" value="M"> <label for="m">M</label>
<input id="l" type="radio" name="taglia" value="L"> <label for="l">L</label>
```""",
   '<input id="audio" type="checkbox" checked>\n<label for="audio">Audio attivo</label>',
   'Crea una checkbox `id="regole"` (label `Accetto le regole`) e un gruppo di 2 radio con `name="squadra"` e value `rossi` e `blu`, ognuno con la sua label.',
   '<form>\n  <input id="regole" type="checkbox">\n  <label for="regole">Accetto le regole</label>\n\n  <input id="rossi" type="radio" name="squadra" value="rossi">\n  <label for="rossi">Rossi</label>\n  <input id="blu" type="radio" name="squadra" value="blu">\n  <label for="blu">Blu</label>\n</form>',
   'check("checkbox", el("#regole") && el("#regole").type === "checkbox", "serve una checkbox con id=\\"regole\\"");\ncheck("label checkbox", text("label[for=regole]") === "Accetto le regole", "label: Accetto le regole");\nconst r = all("input[type=radio][name=squadra]");\ncheck("due radio", r.length === 2, "servono 2 radio con name=\\"squadra\\"");\ncheck("valori", r.map((x) => x.value).sort().join(",") === "blu,rossi", "value rossi e blu");\ncheck("label radio", r.every((x) => x.id && el(`label[for=${x.id}]`)), "ogni radio ha un id e la sua label");',
   ['Stesso `name="squadra"` per i due radio.', 'Ogni input ha un `id` diverso e una label con `for`.'], start='<form>\n  <!-- scrivi qui -->\n</form>\n'),
 L('06-textarea', 'Testo lungo: textarea',
   """Per un testo su più righe si usa `<textarea>`, che **ha** il tag di chiusura. `rows` ne decide l'altezza in righe.

```html
<label for="msg">Messaggio</label>
<textarea id="msg" rows="4"></textarea>
```""",
   '<textarea id="diario" rows="3"></textarea>',
   'Crea una `<textarea id="storia">` con label `La tua storia`, `rows="5"` e `maxlength="500"`, più un pulsante di invio.',
   '<form>\n  <label for="storia">La tua storia</label>\n  <textarea id="storia" rows="5" maxlength="500"></textarea>\n  <button type="submit">Invia</button>\n</form>',
   'const t = el("textarea#storia");\ncheck("textarea", t !== null, "serve <textarea id=\\"storia\\">");\ncheck("righe", t && t.rows === 5, "rows=\\"5\\"");\ncheck("limite", t && t.maxLength === 500, "maxlength=\\"500\\"");\ncheck("label", text("label[for=storia]") === "La tua storia", "label: La tua storia");\ncheck("invio", el("form button[type=submit]") !== null, "serve un pulsante submit");',
   ['`<textarea id="storia" rows="5" maxlength="500"></textarea>`', 'Non dimenticare la chiusura `</textarea>`.'], start='<form>\n  <!-- scrivi qui -->\n</form>\n'),
], B('Boss: l\'ufficio iscrizioni', 'Per entrare nella gilda serve un modulo perfetto.', [
   ('Nel form crea i campi `nome` (testo, obbligatorio, almeno 2 caratteri) ed `email` (email, obbligatoria), con `id` uguali al nome e le label.', 'const n = el("form #nome");\ncheck("nome", n && n.type === "text" && n.required && n.minLength === 2, "nome: text, required, minlength 2");\nconst e = el("form #email");\ncheck("email", e && e.type === "email" && e.required, "email: type email e required");\ncheck("label", el("label[for=nome]") && el("label[for=email]"), "le due label");', ['`<input id="nome" type="text" required minlength="2">`', 'Una label per ciascuno.']),
   ('Aggiungi un `<select id="classe">` con almeno 3 classi e un gruppo di radio `name="livello"` con value `principiante` ed `esperto`.', 'check("classi", el("select#classe") && el("select#classe").options.length >= 3, "un select classe con almeno 3 option");\nconst r = all("input[type=radio][name=livello]").map((x) => x.value).sort().join(",");\ncheck("livello", r === "esperto,principiante", "due radio name=livello: principiante ed esperto");', ['Il select con le sue `<option>`.', 'Stesso `name` per i radio.']),
   ('Aggiungi una checkbox **obbligatoria** `id="privacy"` con label e il pulsante `<button type="submit">Iscriviti</button>`.', 'const p = el("#privacy");\ncheck("privacy", p && p.type === "checkbox" && p.required, "checkbox privacy con required");\ncheck("label", el("label[for=privacy]") !== null, "la label della privacy");\ncheck("invio", el("form button[type=submit]") && /Iscriviti/.test(text("form button[type=submit]")), "pulsante submit Iscriviti");', ['`<input id="privacy" type="checkbox" required>`', 'Il pulsante alla fine del form.']),
 ], '<form>\n  <label for="nome">Nome</label>\n  <input id="nome" type="text" required minlength="2">\n\n  <label for="email">Email</label>\n  <input id="email" type="email" required>\n\n  <label for="classe">Classe</label>\n  <select id="classe">\n    <option value="mago">Mago</option>\n    <option value="guerriero">Guerriero</option>\n    <option value="ladro">Ladro</option>\n  </select>\n\n  <input id="princ" type="radio" name="livello" value="principiante">\n  <label for="princ">Principiante</label>\n  <input id="esp" type="radio" name="livello" value="esperto">\n  <label for="esp">Esperto</label>\n\n  <input id="privacy" type="checkbox" required>\n  <label for="privacy">Accetto la privacy</label>\n\n  <button type="submit">Iscriviti</button>\n</form>',
  start='<form>\n  <!-- scrivi qui -->\n</form>\n'))

# ------------------------------------------------------------ 4
sec('Tabelle e accessibilità', 'tabelle, intestazioni, figure, testo alternativo, aria-label, head', [
 L('01-table', 'Tabelle',
   """Una tabella è fatta di righe `<tr>` (table row), ognuna con le sue celle `<td>` (table data):

```html
<table>
  <tr><td>Ada</td><td>9</td></tr>
  <tr><td>Bob</td><td>7</td></tr>
</table>
```""",
   '<table>\n  <tr><td>Spada</td><td>50</td></tr>\n</table>',
   'Crea una tabella con **3 righe** e **2 celle** per riga: in ogni riga un oggetto e il suo prezzo (`Pozione 5`, `Mappa 12`, `Scudo 30`).',
   '<table>\n  <tr><td>Pozione</td><td>5</td></tr>\n  <tr><td>Mappa</td><td>12</td></tr>\n  <tr><td>Scudo</td><td>30</td></tr>\n</table>',
   'const righe = all("table tr");\ncheck("tre righe", righe.length === 3, "servono 3 <tr>");\ncheck("due celle per riga", righe.every((r) => r.querySelectorAll("td").length === 2), "ogni riga ha 2 <td>");\ncheck("dati", righe.map((r) => [...r.querySelectorAll("td")].map((c) => c.textContent.trim()).join(" ")).join("|") === "Pozione 5|Mappa 12|Scudo 30", "le righe: Pozione 5, Mappa 12, Scudo 30");',
   ['`<table>` contiene i `<tr>`, che contengono i `<td>`.', 'Una riga: `<tr><td>Pozione</td><td>5</td></tr>`.']),
 L('02-th', 'Intestazioni: thead, tbody, th',
   """Le celle di **intestazione** usano `<th>` invece di `<td>`. Per chiarezza la tabella si divide in `<thead>` (intestazione) e `<tbody>` (dati); `<caption>` le dà un titolo.

```html
<table>
  <caption>Classifica</caption>
  <thead><tr><th>Nome</th><th>Punti</th></tr></thead>
  <tbody><tr><td>Ada</td><td>90</td></tr></tbody>
</table>
```""",
   '<table>\n  <thead><tr><th>Mese</th><th>Oro</th></tr></thead>\n  <tbody><tr><td>Gennaio</td><td>40</td></tr></tbody>\n</table>',
   'Crea una tabella con `<caption>Eroi</caption>`, un\'intestazione con le colonne `Nome` e `Classe` (in `<th>`) e un corpo con almeno 2 righe.',
   '<table>\n  <caption>Eroi</caption>\n  <thead>\n    <tr><th>Nome</th><th>Classe</th></tr>\n  </thead>\n  <tbody>\n    <tr><td>Ada</td><td>Maga</td></tr>\n    <tr><td>Bob</td><td>Guerriero</td></tr>\n  </tbody>\n</table>',
   'check("caption", text("table caption") === "Eroi", "serve <caption>Eroi</caption>");\ncheck("intestazione", all("thead th").map((t) => t.textContent.trim()).join(",") === "Nome,Classe", "in thead due <th>: Nome e Classe");\ncheck("righe dati", all("tbody tr").length >= 2, "almeno 2 righe in <tbody>");\ncheck("celle dati", all("tbody td").length >= 4, "le righe del corpo usano <td>");',
   ['`<thead><tr><th>Nome</th><th>Classe</th></tr></thead>`', 'Poi `<tbody>` con le righe di dati.']),
 L('03-figure', 'Immagini con didascalia',
   """`<figure>` raggruppa un'immagine (o un grafico, un codice…) con la sua didascalia `<figcaption>`:

```html
<figure>
  <img src="castello.png" alt="Castello su una collina al tramonto">
  <figcaption>Il castello di Bit nel 1200.</figcaption>
</figure>
```""",
   '<figure>\n  <img src="drago.png" alt="Drago verde addormentato">\n  <figcaption>Il drago della valle.</figcaption>\n</figure>',
   'Crea una `<figure>` con un\'immagine `mappa.png` (con `alt` descrittivo di almeno 10 caratteri) e la didascalia `Mappa del regno`.',
   '<figure>\n  <img src="mappa.png" alt="Mappa del regno con fiumi e castelli">\n  <figcaption>Mappa del regno</figcaption>\n</figure>',
   'const i = el("figure img");\ncheck("immagine", i && i.getAttribute("src") === "mappa.png", "img mappa.png dentro <figure>");\ncheck("alt", i && (i.getAttribute("alt") || "").length >= 10, "alt descrittivo");\ncheck("didascalia", text("figure figcaption") === "Mappa del regno", "figcaption: Mappa del regno");',
   ['`<figure>` contiene `<img>` e `<figcaption>`.', 'L\'alt descrive l\'immagine, la didascalia la commenta.']),
 L('04-aria', 'Etichette invisibili: aria-label',
   """Un pulsante con solo un'icona o un simbolo non dice nulla a chi usa un lettore di schermo. `aria-label` gli dà un **nome** letto ad alta voce:

```html
<button type="button" aria-label="Chiudi">✕</button>
```

Le immagini solo decorative hanno `alt=""` (vuoto): così vengono ignorate.""",
   '<button type="button" aria-label="Aumenta volume">🔊</button>',
   'Crea tre pulsanti con le icone `◀`, `▶` e `⏸` con `aria-label` rispettivamente `Indietro`, `Avanti` e `Pausa`, e un\'immagine decorativa `bordo.png` con `alt` vuoto.',
   '<button type="button" aria-label="Indietro">◀</button>\n<button type="button" aria-label="Avanti">▶</button>\n<button type="button" aria-label="Pausa">⏸</button>\n<img src="bordo.png" alt="">',
   'const b = all("button");\ncheck("tre pulsanti", b.length === 3, "servono 3 <button>");\ncheck("nomi", b.map((x) => x.getAttribute("aria-label")).join(",") === "Indietro,Avanti,Pausa", "aria-label: Indietro, Avanti, Pausa");\nconst i = el("img[src=\'bordo.png\']");\ncheck("decorativa", i && i.hasAttribute("alt") && i.getAttribute("alt") === "", "l\'immagine decorativa ha alt=\\"\\"");',
   ['`<button type="button" aria-label="Indietro">◀</button>`', '`alt=""` va scritto, vuoto.']),
 L('05-head', 'La pagina completa: head e lang',
   """Una pagina vera ha una struttura completa:

```html
<!doctype html>
<html lang="it">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Titolo nella scheda</title>
  </head>
  <body>
    ...contenuto visibile...
  </body>
</html>
```

`lang="it"` dice la lingua (per la pronuncia dei lettori di schermo), `viewport` fa funzionare bene la pagina sui telefoni.""",
   '<!doctype html>\n<html lang="it">\n  <head>\n    <meta charset="utf-8">\n    <title>Diario</title>\n  </head>\n  <body>\n    <h1>Diario</h1>\n  </body>\n</html>',
   'Scrivi una pagina completa in italiano con titolo (nella scheda) `Bottega di Bit`, il meta `viewport` e nel body un `<h1>Bottega di Bit</h1>`.',
   '<!doctype html>\n<html lang="it">\n  <head>\n    <meta charset="utf-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1">\n    <title>Bottega di Bit</title>\n  </head>\n  <body>\n    <h1>Bottega di Bit</h1>\n  </body>\n</html>',
   'check("lingua", document.documentElement.lang === "it", "<html lang=\\"it\\">");\ncheck("titolo scheda", document.title === "Bottega di Bit", "<title>Bottega di Bit</title>");\nconst v = el("meta[name=viewport]");\ncheck("viewport", v && /width=device-width/.test(v.getAttribute("content")), "meta viewport con width=device-width");\ncheck("h1", text("body h1") === "Bottega di Bit", "un <h1> nel body");',
   ['Parti da `<!doctype html>` e `<html lang="it">`.', 'Nel `<head>`: charset, viewport e title.']),
], B('Boss: la classifica accessibile', 'Il boss controlla che tutti possano leggere la tua classifica.', [
   ('Crea una tabella con `<caption>Classifica</caption>`, un `<thead>` con `Posizione`, `Nome`, `Punti` (in `<th>`) e un `<tbody>` con 3 righe.', 'check("caption", text("caption") === "Classifica", "caption Classifica");\ncheck("intestazioni", all("thead th").map((t) => t.textContent.trim()).join(",") === "Posizione,Nome,Punti", "tre th: Posizione, Nome, Punti");\ncheck("righe", all("tbody tr").length === 3 && all("tbody tr").every((r) => r.children.length === 3), "3 righe da 3 celle nel tbody");', ['`<thead><tr><th>Posizione</th>...</tr></thead>`', 'Ogni riga del corpo ha 3 celle.']),
   ('Sopra la tabella aggiungi una `<figure>` con un\'immagine `coppa.png` (alt descrittivo) e una `<figcaption>`.', 'const i = el("figure img[src=\'coppa.png\']");\ncheck("immagine", i && (i.getAttribute("alt") || "").length >= 10, "img coppa.png con alt descrittivo dentro figure");\ncheck("didascalia", (text("figure figcaption") || "").length > 0, "una figcaption non vuota");', ['`<figure><img ...><figcaption>...</figcaption></figure>`', 'L\'alt descrive la coppa.']),
   ('Aggiungi due pulsanti icona `▲` e `▼` con `aria-label` `Ordina crescente` e `Ordina decrescente`.', 'const b = all("button").map((x) => x.getAttribute("aria-label"));\ncheck("ordina", b.includes("Ordina crescente") && b.includes("Ordina decrescente"), "due pulsanti con gli aria-label richiesti");', ['`<button type="button" aria-label="Ordina crescente">▲</button>`', 'E l\'altro per il decrescente.']),
 ], '<figure>\n  <img src="coppa.png" alt="Coppa dorata con tre stelle">\n  <figcaption>Il trofeo della stagione</figcaption>\n</figure>\n\n<button type="button" aria-label="Ordina crescente">▲</button>\n<button type="button" aria-label="Ordina decrescente">▼</button>\n\n<table>\n  <caption>Classifica</caption>\n  <thead>\n    <tr><th>Posizione</th><th>Nome</th><th>Punti</th></tr>\n  </thead>\n  <tbody>\n    <tr><td>1</td><td>Ada</td><td>90</td></tr>\n    <tr><td>2</td><td>Bob</td><td>75</td></tr>\n    <tr><td>3</td><td>Cid</td><td>60</td></tr>\n  </tbody>\n</table>'))

# ------------------------------------------------------------ 5
sec('Primi passi con il CSS', 'regole e selettori, classi e id, colori, testo, cascata, discendenti', [
 L('01-regola', 'Una regola CSS',
   """Il **CSS** decide l'aspetto della pagina. Si scrive dentro `<style>` come **regole**: un **selettore** (a chi si applica) e tra graffe le **dichiarazioni** `proprietà: valore;`

```css
h1 {
  color: red;
}
```

Questa regola colora di rosso tutti gli `<h1>`.""",
   C('<h1>Titolo</h1>\n<p>Testo</p>', 'p {\n  color: blue;\n}'),
   'Nel blocco `<style>` scrivi una regola che colori di `green` tutti i paragrafi.',
   C('<h1>Foresta</h1>\n<p>Gli alberi sono alti.</p>\n<p>Il muschio è morbido.</p>', 'p {\n  color: green;\n}'),
   'check("paragrafi verdi", all("p").every((p) => getComputedStyle(p).color === "rgb(0, 128, 0)"), "tutti i <p> devono avere color: green");\ncheck("titolo non verde", css("h1", "color") !== "rgb(0, 128, 0)", "solo i paragrafi, non il titolo");',
   ['Il selettore è il nome del tag: `p`.', '`p { color: green; }`'], start=C('<h1>Foresta</h1>\n<p>Gli alberi sono alti.</p>\n<p>Il muschio è morbido.</p>')),
 L('02-classi', 'Selettore di classe',
   """Per colpire solo alcuni elementi si usa la loro **classe**, con un punto davanti:

```css
.avviso {
  color: orange;
}
```

Si applica a tutti gli elementi con `class="avviso"`, di qualsiasi tag.""",
   C('<p class="raro">Gemma</p>\n<p>Sasso</p>', '.raro {\n  color: purple;\n}'),
   'Colora di `red` solo gli elementi con classe `pericolo`.',
   C('<p class="pericolo">Lava!</p>\n<p>Erba</p>\n<li class="pericolo">Spine</li>', '.pericolo {\n  color: red;\n}'),
   'check("pericoli rossi", all(".pericolo").every((e) => getComputedStyle(e).color === "rgb(255, 0, 0)"), "gli elementi .pericolo devono essere rossi");\ncheck("erba non rossa", getComputedStyle(all("p")[1]).color !== "rgb(255, 0, 0)", "gli altri elementi non cambiano");',
   ['Il selettore di classe inizia con il punto: `.pericolo`.', '`.pericolo { color: red; }`'], start=C('<p class="pericolo">Lava!</p>\n<p>Erba</p>\n<li class="pericolo">Spine</li>')),
 L('03-id', 'Selettore di id',
   """Un elemento con un `id` si seleziona con il **cancelletto** `#`:

```css
#logo {
  color: gold;
}
```

Dato che l'id è unico, la regola colpisce un solo elemento.""",
   C('<h1 id="titolo">Bit</h1>', '#titolo {\n  color: navy;\n}'),
   'Colora di `blue` solo l\'elemento con `id="capitano"`.',
   C('<p id="capitano">Capitan Byte</p>\n<p>Mozzo</p>', '#capitano {\n  color: blue;\n}'),
   'check("capitano blu", css("#capitano", "color") === "rgb(0, 0, 255)", "#capitano deve avere color: blue");\ncheck("mozzo no", getComputedStyle(all("p")[1]).color !== "rgb(0, 0, 255)", "solo il capitano");',
   ['Il selettore è `#capitano`.', '`#capitano { color: blue; }`'], start=C('<p id="capitano">Capitan Byte</p>\n<p>Mozzo</p>')),
 L('04-colori', 'Colori e sfondi',
   """I colori si scrivono con un nome (`red`), in esadecimale (`#ff0000`) o con `rgb(255, 0, 0)`.

- `color`: colore del **testo**
- `background-color`: colore dello **sfondo**

```css
.carta {
  color: #ffffff;
  background-color: #222244;
}
```""",
   C('<div class="notte">Stelle</div>', '.notte {\n  color: #ffd35c;\n  background-color: #111133;\n}'),
   'Dai alla classe `.bottone` il testo bianco (`#ffffff`) e lo sfondo `#2e7d32`.',
   C('<button class="bottone" type="button">Gioca</button>', '.bottone {\n  color: #ffffff;\n  background-color: #2e7d32;\n}'),
   'check("testo bianco", css(".bottone", "color") === "rgb(255, 255, 255)", "color: #ffffff");\ncheck("sfondo verde", css(".bottone", "background-color") === "rgb(46, 125, 50)", "background-color: #2e7d32");',
   ['Due dichiarazioni nella stessa regola.', '`background-color: #2e7d32;`'], start=C('<button class="bottone" type="button">Gioca</button>')),
 L('05-testo', 'Il testo: dimensione, peso, allineamento',
   """Proprietà del testo:

| Proprietà | Esempio |
|---|---|
| `font-size` | `24px` |
| `font-weight` | `bold` (o `700`) |
| `text-align` | `center` |
| `font-family` | `monospace` |""",
   C('<h2 class="centro">Fine</h2>', '.centro {\n  text-align: center;\n  font-size: 32px;\n}'),
   'Stile del `.titolo`: dimensione `28px`, grassetto, centrato, carattere `monospace`.',
   C('<h1 class="titolo">PixelCode</h1>', '.titolo {\n  font-size: 28px;\n  font-weight: bold;\n  text-align: center;\n  font-family: monospace;\n}'),
   'check("dimensione", css(".titolo", "font-size") === "28px", "font-size: 28px");\ncheck("grassetto", Number(css(".titolo", "font-weight")) >= 700, "font-weight: bold");\ncheck("centrato", css(".titolo", "text-align") === "center", "text-align: center");\ncheck("monospace", /monospace/.test(css(".titolo", "font-family")), "font-family: monospace");',
   ['Quattro dichiarazioni nella regola `.titolo`.', '`font-weight: bold;`'], start=C('<h1 class="titolo">PixelCode</h1>')),
 L('06-cascata', 'Più regole: la cascata',
   """Se più regole colpiscono lo stesso elemento:

1. vince la più **specifica**: id > classe > tag
2. a parità, vince quella scritta **dopo**

```css
p { color: gray; }          /* tutti i paragrafi */
.nota { color: blue; }      /* più specifica: vince sui p con class="nota" */
```""",
   C('<p>Normale</p>\n<p class="nota">Nota</p>', 'p {\n  color: gray;\n}\n.nota {\n  color: blue;\n}'),
   'Fai in modo che tutti i paragrafi siano `gray`, ma quelli con classe `.speciale` siano `crimson`.',
   C('<p>Uno</p>\n<p class="speciale">Due</p>\n<p>Tre</p>', 'p {\n  color: gray;\n}\n\n.speciale {\n  color: crimson;\n}'),
   'const p = all("p").map((x) => getComputedStyle(x).color);\ncheck("normali grigi", p[0] === "rgb(128, 128, 128)" && p[2] === "rgb(128, 128, 128)", "i paragrafi normali sono gray");\ncheck("speciale", p[1] === "rgb(220, 20, 60)", "il .speciale è crimson");',
   ['Una regola per `p` e una per `.speciale`.', 'La classe è più specifica del tag: vince lei.'], start=C('<p>Uno</p>\n<p class="speciale">Due</p>\n<p>Tre</p>')),
 L('07-discendenti', 'Selettori discendenti e gruppi',
   """- `nav a` (con uno **spazio**): i link **dentro** un `nav`
- `h1, h2` (con la **virgola**): la stessa regola per più selettori

```css
footer p { font-size: 12px; }
h1, h2 { color: teal; }
```""",
   C('<nav><a href="#">Menu</a></nav>\n<a href="#">Altro</a>', 'nav a {\n  color: orange;\n}'),
   'Colora di `orange` solo i link dentro `.menu`, e dai `font-family: monospace` sia agli `h1` che agli `h2` con un\'unica regola.',
   C('<h1>Gioco</h1>\n<div class="menu"><a href="#a">Start</a> <a href="#b">Opzioni</a></div>\n<h2>Crediti</h2>\n<a href="#c">Esterno</a>', '.menu a {\n  color: orange;\n}\n\nh1, h2 {\n  font-family: monospace;\n}'),
   'check("link del menu", all(".menu a").every((a) => getComputedStyle(a).color === "rgb(255, 165, 0)"), "i link in .menu sono orange");\ncheck("link esterno", getComputedStyle(all("a")[2]).color !== "rgb(255, 165, 0)", "il link fuori dal menu non cambia");\ncheck("titoli", /monospace/.test(css("h1", "font-family")) && /monospace/.test(css("h2", "font-family")), "h1 e h2 in monospace");',
   ['`.menu a` (con lo spazio).', '`h1, h2 { ... }` (con la virgola).'], start=C('<h1>Gioco</h1>\n<div class="menu"><a href="#a">Start</a> <a href="#b">Opzioni</a></div>\n<h2>Crediti</h2>\n<a href="#c">Esterno</a>')),
], B('Boss: il pittore del castello', 'Il boss vuole un castello dipinto con cura.', [
   ('Rendi il corpo della pagina (`body`) con sfondo `#1a1a2e` e testo `#eeeeee`.', 'check("sfondo", css("body", "background-color") === "rgb(26, 26, 46)", "body: background-color #1a1a2e");\ncheck("testo", css("body", "color") === "rgb(238, 238, 238)", "body: color #eeeeee");', ['Selettore `body`.', 'Due dichiarazioni.']),
   ('Il titolo `#stemma` deve essere `gold`, `36px` e centrato.', 'check("oro", css("#stemma", "color") === "rgb(255, 215, 0)", "color: gold");\ncheck("36px", css("#stemma", "font-size") === "36px", "font-size: 36px");\ncheck("centro", css("#stemma", "text-align") === "center", "text-align: center");', ['`#stemma { ... }`', 'Tre dichiarazioni.']),
   ('I link dentro `.torri` devono essere `tomato` e in grassetto, mentre gli elementi `.segreto` (ovunque) devono avere lo sfondo `black`.', 'check("link torri", all(".torri a").every((a) => getComputedStyle(a).color === "rgb(255, 99, 71)" && Number(getComputedStyle(a).fontWeight) >= 700), "link in .torri: tomato e bold");\ncheck("segreto", all(".segreto").every((e) => getComputedStyle(e).backgroundColor === "rgb(0, 0, 0)"), ".segreto con sfondo black");', ['`.torri a { color: tomato; font-weight: bold; }`', '`.segreto { background-color: black; }`']),
 ], C('<h1 id="stemma">Castello di Bit</h1>\n<div class="torri"><a href="#nord">Torre nord</a> <a href="#sud">Torre sud</a></div>\n<p class="segreto">Passaggio nascosto</p>', 'body {\n  background-color: #1a1a2e;\n  color: #eeeeee;\n}\n\n#stemma {\n  color: gold;\n  font-size: 36px;\n  text-align: center;\n}\n\n.torri a {\n  color: tomato;\n  font-weight: bold;\n}\n\n.segreto {\n  background-color: black;\n}'),
  start=C('<h1 id="stemma">Castello di Bit</h1>\n<div class="torri"><a href="#nord">Torre nord</a> <a href="#sud">Torre sud</a></div>\n<p class="segreto">Passaggio nascosto</p>')))

# ------------------------------------------------------------ 6
sec('Il modello a scatola', 'larghezza e altezza, padding, bordi, margin, angoli arrotondati, box-sizing, display', [
 L('01-dimensioni', 'Larghezza e altezza',
   """Ogni elemento è una **scatola**. `width` e `height` ne fissano le dimensioni:

```css
.carta {
  width: 200px;
  height: 120px;
}
```

Si possono usare anche percentuali (`width: 50%` = metà del contenitore).""",
   C('<div class="quadro">Quadro</div>', '.quadro {\n  width: 150px;\n  height: 150px;\n  background-color: teal;\n}'),
   'Dai alla `.carta` una larghezza di `240px` e un\'altezza di `160px`.',
   C('<div class="carta">Carta da gioco</div>', '.carta {\n  width: 240px;\n  height: 160px;\n}'),
   'const c = el(".carta").getBoundingClientRect();\ncheck("larghezza", Math.round(c.width) === 240, "width: 240px");\ncheck("altezza", Math.round(c.height) === 160, "height: 160px");',
   ['Due dichiarazioni: `width` e `height`.', 'Le misure in `px`.'], start=C('<div class="carta">Carta da gioco</div>')),
 L('02-padding', 'Spazio interno: padding',
   """Il `padding` è lo spazio **tra il contenuto e il bordo**, dentro la scatola:

```css
.bottone {
  padding: 8px 16px;   /* 8px sopra e sotto, 16px a destra e sinistra */
}
```

Con un solo valore vale per tutti e quattro i lati; esistono anche `padding-top`, `padding-left`…""",
   C('<p class="fumetto">Ciao!</p>', '.fumetto {\n  padding: 12px;\n  background-color: lightyellow;\n}'),
   'Dai al `.pulsante` un padding di `10px` sopra e sotto e `20px` a destra e a sinistra.',
   C('<button class="pulsante" type="button">Attacca</button>', '.pulsante {\n  padding: 10px 20px;\n}'),
   'check("sopra e sotto", css(".pulsante", "padding-top") === "10px" && css(".pulsante", "padding-bottom") === "10px", "padding verticale 10px");\ncheck("lati", css(".pulsante", "padding-left") === "20px" && css(".pulsante", "padding-right") === "20px", "padding orizzontale 20px");',
   ['Con due valori: prima verticale, poi orizzontale.', '`padding: 10px 20px;`'], start=C('<button class="pulsante" type="button">Attacca</button>')),
 L('03-border', 'Bordi',
   """Il bordo ha tre parti: **spessore**, **stile** e **colore**, scritte di solito insieme:

```css
.cornice {
  border: 3px solid black;
}
```

Stili comuni: `solid`, `dashed` (tratteggiato), `dotted` (puntini).""",
   C('<div class="box">Box</div>', '.box {\n  border: 2px dashed purple;\n}'),
   'Dai alla `.pergamena` un bordo `4px`, continuo (`solid`) e di colore `#8b4513`.',
   C('<div class="pergamena">Antica mappa</div>', '.pergamena {\n  border: 4px solid #8b4513;\n}'),
   'check("spessore", css(".pergamena", "border-top-width") === "4px", "spessore 4px");\ncheck("stile", css(".pergamena", "border-left-style") === "solid", "stile solid");\ncheck("colore", css(".pergamena", "border-bottom-color") === "rgb(139, 69, 19)", "colore #8b4513");',
   ['`border: spessore stile colore;`', '`border: 4px solid #8b4513;`'], start=C('<div class="pergamena">Antica mappa</div>')),
 L('04-margin', 'Spazio esterno: margin',
   """Il `margin` è lo spazio **fuori** dal bordo, tra un elemento e gli altri. Funziona come il padding (1, 2 o 4 valori).

Un trucco: `margin: 0 auto` **centra** orizzontalmente una scatola che ha una larghezza fissa.

```css
.pagina {
  width: 600px;
  margin: 0 auto;
}
```""",
   C('<p class="stacco">Uno</p>\n<p class="stacco">Due</p>', '.stacco {\n  margin: 24px 0;\n}'),
   'Dai alla `.finestra` larghezza `300px`, margine sopra e sotto di `20px` e centrala orizzontalmente con `auto`.',
   C('<div class="finestra">Dialogo</div>', '.finestra {\n  width: 300px;\n  margin: 20px auto;\n}'),
   'check("margine verticale", css(".finestra", "margin-top") === "20px" && css(".finestra", "margin-bottom") === "20px", "margin 20px sopra e sotto");\nconst r = el(".finestra").getBoundingClientRect();\nconst largh = document.documentElement.clientWidth;\ncheck("centrata", Math.abs(r.left - (largh - r.right)) <= 2 && Math.round(r.width) === 300, "larga 300px e centrata (margin auto ai lati)");',
   ['`margin: 20px auto;`', 'Serve anche `width: 300px;`.'], start=C('<div class="finestra">Dialogo</div>')),
 L('05-radius', 'Angoli arrotondati',
   """`border-radius` arrotonda gli angoli. Con `50%` su un quadrato si ottiene un **cerchio**.

```css
.badge { border-radius: 8px; }
.avatar { width: 64px; height: 64px; border-radius: 50%; }
```""",
   C('<div class="tasto">OK</div>', '.tasto {\n  border-radius: 12px;\n  background-color: gold;\n}'),
   'Trasforma `.gemma` in un cerchio: `80px` per `80px`, sfondo `crimson`, `border-radius: 50%`.',
   C('<div class="gemma"></div>', '.gemma {\n  width: 80px;\n  height: 80px;\n  background-color: crimson;\n  border-radius: 50%;\n}'),
   'const g = el(".gemma").getBoundingClientRect();\ncheck("dimensioni", Math.round(g.width) === 80 && Math.round(g.height) === 80, "80px x 80px");\ncheck("cerchio", css(".gemma", "border-top-left-radius") === "50%", "border-radius: 50%");\ncheck("colore", css(".gemma", "background-color") === "rgb(220, 20, 60)", "sfondo crimson");',
   ['Larghezza e altezza uguali.', '`border-radius: 50%;`'], start=C('<div class="gemma"></div>')),
 L('06-box-sizing', 'box-sizing: border-box',
   """Normalmente `width` **non** comprende padding e bordo: una scatola `width: 200px` con `padding: 20px` è larga 240px! Con `box-sizing: border-box` la larghezza **comprende tutto**, ed è molto più facile ragionare.

```css
* { box-sizing: border-box; }   /* per tutti gli elementi */
```""",
   C('<div class="a">A</div>', '.a {\n  box-sizing: border-box;\n  width: 100px;\n  padding: 10px;\n}'),
   'La `.colonna` ha `width: 200px`, `padding: 20px` e un bordo di `5px`. Aggiungi la proprietà che la fa restare larga **esattamente 200px**.',
   C('<div class="colonna">Colonna</div>', '.colonna {\n  width: 200px;\n  padding: 20px;\n  border: 5px solid gray;\n  box-sizing: border-box;\n}'),
   'check("larga 200px", Math.round(el(".colonna").getBoundingClientRect().width) === 200, "con box-sizing: border-box la larghezza totale resta 200px");\ncheck("padding", css(".colonna", "padding-left") === "20px", "il padding resta 20px");',
   ['La proprietà è `box-sizing`.', '`box-sizing: border-box;`'], start=C('<div class="colonna">Colonna</div>', '.colonna {\n  width: 200px;\n  padding: 20px;\n  border: 5px solid gray;\n  /* scrivi qui */\n}')),
 L('07-display', 'Blocchi, in linea, nascosti: display',
   """`display` decide come si comporta la scatola:

- `block`: occupa tutta la riga (come `div`, `p`)
- `inline`: sta dentro la riga, ignora width/height (come `span`, `a`)
- `inline-block`: sta nella riga ma accetta width/height
- `none`: l'elemento **sparisce**""",
   C('<span class="etichetta">Nuovo</span>', '.etichetta {\n  display: inline-block;\n  width: 60px;\n}'),
   'Nascondi gli elementi `.spoiler` e rendi i link di `.schede` degli `inline-block` larghi `100px`.',
   C('<p class="spoiler">Il boss è il maggiordomo!</p>\n<div class="schede"><a href="#1">Uno</a><a href="#2">Due</a></div>', '.spoiler {\n  display: none;\n}\n\n.schede a {\n  display: inline-block;\n  width: 100px;\n}'),
   'check("spoiler nascosto", css(".spoiler", "display") === "none", ".spoiler con display: none");\ncheck("schede", all(".schede a").every((a) => getComputedStyle(a).display === "inline-block" && Math.round(a.getBoundingClientRect().width) === 100), "link in .schede: inline-block larghi 100px");',
   ['`.spoiler { display: none; }`', '`.schede a { display: inline-block; width: 100px; }`'], start=C('<p class="spoiler">Il boss è il maggiordomo!</p>\n<div class="schede"><a href="#1">Uno</a><a href="#2">Due</a></div>')),
], B('Boss: la carta collezionabile', 'Disegna una carta da collezione con il modello a scatola.', [
   ('La `.carta` deve essere larga **esattamente** `220px` in totale, con `padding: 16px`, bordo `3px solid gold` e angoli arrotondati di `12px`.', 'check("larghezza totale", Math.round(el(".carta").getBoundingClientRect().width) === 220, "220px compresi padding e bordo (border-box)");\ncheck("bordo", css(".carta", "border-top-width") === "3px" && css(".carta", "border-top-color") === "rgb(255, 215, 0)", "bordo 3px gold");\ncheck("angoli", css(".carta", "border-top-left-radius") === "12px", "border-radius 12px");', ['Serve `box-sizing: border-box`.', 'Poi width, padding, border e border-radius.']),
   ('La `.carta` è centrata nella pagina (`margin` con `auto`) e l\'immagine `.ritratto` è un cerchio di `96px`, mostrato come blocco centrato.', 'const r = el(".carta").getBoundingClientRect();\ncheck("carta centrata", Math.abs(r.left - (document.documentElement.clientWidth - r.right)) <= 2, "margin auto ai lati");\nconst i = el(".ritratto").getBoundingClientRect();\ncheck("cerchio", Math.round(i.width) === 96 && css(".ritratto", "border-top-left-radius") === "50%", "96px e border-radius 50%");\ncheck("blocco", css(".ritratto", "display") === "block", "display: block");', ['`.carta { margin: 0 auto; }`', '`.ritratto { display: block; width: 96px; height: 96px; border-radius: 50%; margin: 0 auto; }`']),
   ('Nascondi la `.descrizione-lunga` e dai al `.costo` (uno span) `display: inline-block`, `padding: 4px 8px` e sfondo `purple`.', 'check("nascosta", css(".descrizione-lunga", "display") === "none", "descrizione nascosta");\ncheck("costo", css(".costo", "display") === "inline-block" && css(".costo", "padding-left") === "8px" && css(".costo", "background-color") === "rgb(128, 0, 128)", "costo: inline-block, padding 4px 8px, sfondo purple");', ['`display: none;`', 'Il costo: tre dichiarazioni.']),
 ], C('<div class="carta">\n  <img class="ritratto" src="" alt="Ritratto del drago">\n  <h2>Drago di Bit</h2>\n  <span class="costo">7</span>\n  <p class="descrizione-lunga">Una lunga storia...</p>\n</div>', '.carta {\n  box-sizing: border-box;\n  width: 220px;\n  padding: 16px;\n  border: 3px solid gold;\n  border-radius: 12px;\n  margin: 0 auto;\n}\n\n.ritratto {\n  display: block;\n  width: 96px;\n  height: 96px;\n  border-radius: 50%;\n  margin: 0 auto;\n}\n\n.descrizione-lunga {\n  display: none;\n}\n\n.costo {\n  display: inline-block;\n  padding: 4px 8px;\n  background-color: purple;\n}'),
  start=C('<div class="carta">\n  <img class="ritratto" src="" alt="Ritratto del drago">\n  <h2>Drago di Bit</h2>\n  <span class="costo">7</span>\n  <p class="descrizione-lunga">Una lunga storia...</p>\n</div>')))

# ------------------------------------------------------------ 7
sec('Flexbox', 'display flex, justify-content, align-items, gap, direzione, flex-wrap e flex', [
 L('01-flex', 'Mettere in fila: display flex',
   """Con `display: flex` un contenitore mette i suoi **figli in fila**, uno accanto all'altro:

```css
.barra {
  display: flex;
}
```

Il contenitore si chiama *flex container*, i figli *flex item*.""",
   C('<div class="fila"><div>A</div><div>B</div></div>', '.fila {\n  display: flex;\n}'),
   'Metti in fila orizzontale le tre `.carta` dentro `.mano`.',
   C('<div class="mano">\n  <div class="carta">1</div>\n  <div class="carta">2</div>\n  <div class="carta">3</div>\n</div>', '.mano {\n  display: flex;\n}'),
   'check("flex", css(".mano", "display") === "flex", ".mano con display: flex");\nconst c = all(".carta").map((x) => x.getBoundingClientRect().top);\ncheck("in fila", c[0] === c[1] && c[1] === c[2], "le carte sono sulla stessa riga");',
   ['Il `display: flex` va sul **contenitore**.', '`.mano { display: flex; }`'], start=C('<div class="mano">\n  <div class="carta">1</div>\n  <div class="carta">2</div>\n  <div class="carta">3</div>\n</div>')),
 L('02-justify', 'Distribuire in orizzontale: justify-content',
   """`justify-content` distribuisce i figli lungo la fila:

| Valore | Effetto |
|---|---|
| `flex-start` | tutti all'inizio |
| `center` | al centro |
| `space-between` | primo e ultimo ai bordi, spazio uguale in mezzo |
| `space-around` | spazio uguale attorno a ciascuno |""",
   C('<nav class="menu"><a href="#">A</a><a href="#">B</a></nav>', '.menu {\n  display: flex;\n  justify-content: center;\n}'),
   'Nella `.barra`, metti il `.logo` tutto a sinistra e il `.profilo` tutto a destra usando flex e `justify-content`.',
   C('<header class="barra">\n  <span class="logo">Bit</span>\n  <span class="profilo">Ada</span>\n</header>', '.barra {\n  display: flex;\n  justify-content: space-between;\n}'),
   'check("flex", css(".barra", "display") === "flex", "display: flex");\ncheck("space-between", css(".barra", "justify-content") === "space-between", "justify-content: space-between");\nconst b = el(".barra").getBoundingClientRect();\ncheck("profilo a destra", Math.abs(el(".profilo").getBoundingClientRect().right - b.right) <= 1, "il profilo tocca il bordo destro");',
   ['Primo e ultimo ai bordi: `space-between`.', 'Serve anche `display: flex`.'], start=C('<header class="barra">\n  <span class="logo">Bit</span>\n  <span class="profilo">Ada</span>\n</header>')),
 L('03-align', 'Allineare in verticale: align-items',
   """`align-items` allinea i figli **nell'altra direzione** (in verticale, per una fila):

- `flex-start`, `center`, `flex-end`
- `stretch` (predefinito): li allunga per riempire l'altezza

Il classico **centro perfetto**: `justify-content: center` + `align-items: center`.""",
   C('<div class="scena"><p>Ciao</p></div>', '.scena {\n  display: flex;\n  align-items: center;\n  height: 100px;\n}'),
   'Centra perfettamente (in orizzontale e in verticale) il `.bottone` dentro lo `.schermo`, che è alto `200px`.',
   C('<div class="schermo">\n  <button class="bottone" type="button">Start</button>\n</div>', '.schermo {\n  height: 200px;\n  display: flex;\n  justify-content: center;\n  align-items: center;\n}'),
   'const s = el(".schermo").getBoundingClientRect();\nconst b = el(".bottone").getBoundingClientRect();\ncheck("alto 200px", Math.round(s.height) === 200, "lo schermo resta alto 200px");\ncheck("centro orizzontale", Math.abs((b.left + b.right) / 2 - (s.left + s.right) / 2) <= 1, "centrato in orizzontale");\ncheck("centro verticale", Math.abs((b.top + b.bottom) / 2 - (s.top + s.bottom) / 2) <= 1, "centrato in verticale");',
   ['Tre proprietà sul contenitore oltre all\'altezza.', '`justify-content: center; align-items: center;`'], start=C('<div class="schermo">\n  <button class="bottone" type="button">Start</button>\n</div>', '.schermo {\n  height: 200px;\n  /* scrivi qui */\n}')),
 L('04-gap', 'Spazio tra i figli: gap',
   """`gap` mette uno spazio **fisso tra** i figli (non ai bordi). È molto più comodo dei margini.

```css
.icone {
  display: flex;
  gap: 12px;
}
```""",
   C('<div class="riga"><span>A</span><span>B</span></div>', '.riga {\n  display: flex;\n  gap: 8px;\n}'),
   'Metti in fila gli `.slot` dell\'inventario con `16px` di spazio tra l\'uno e l\'altro.',
   C('<div class="inventario">\n  <div class="slot">🗡</div>\n  <div class="slot">🛡</div>\n  <div class="slot">🧪</div>\n</div>', '.inventario {\n  display: flex;\n  gap: 16px;\n}'),
   'const s = all(".slot").map((x) => x.getBoundingClientRect());\ncheck("in fila", s[0].top === s[2].top, "gli slot sono in fila");\ncheck("spazio 16px", Math.round(s[1].left - s[0].right) === 16 && Math.round(s[2].left - s[1].right) === 16, "16px tra uno slot e l\'altro");',
   ['`display: flex` e poi `gap`.', '`gap: 16px;`'], start=C('<div class="inventario">\n  <div class="slot">🗡</div>\n  <div class="slot">🛡</div>\n  <div class="slot">🧪</div>\n</div>')),
 L('05-direction', 'In colonna: flex-direction',
   """`flex-direction: column` mette i figli **in colonna** invece che in fila. Attenzione: ora `justify-content` lavora in verticale e `align-items` in orizzontale!

```css
.menu-laterale {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
```""",
   C('<div class="pila"><div>1</div><div>2</div></div>', '.pila {\n  display: flex;\n  flex-direction: column;\n}'),
   'Disponi i pulsanti di `.comandi` in **colonna**, con `10px` di spazio tra loro e allineati al **centro** in orizzontale.',
   C('<div class="comandi">\n  <button type="button">Nuova partita</button>\n  <button type="button">Carica</button>\n  <button type="button">Esci</button>\n</div>', '.comandi {\n  display: flex;\n  flex-direction: column;\n  gap: 10px;\n  align-items: center;\n}'),
   'const b = all(".comandi button").map((x) => x.getBoundingClientRect());\ncheck("colonna", b[0].bottom <= b[1].top && b[1].bottom <= b[2].top, "i pulsanti sono uno sotto l\'altro");\ncheck("spazio", Math.round(b[1].top - b[0].bottom) === 10, "10px tra i pulsanti");\nconst c = el(".comandi").getBoundingClientRect();\ncheck("centrati", Math.abs((b[1].left + b[1].right) / 2 - (c.left + c.right) / 2) <= 1, "centrati in orizzontale (align-items: center)");',
   ['`flex-direction: column;`', 'In colonna il centro orizzontale si fa con `align-items: center`.'], start=C('<div class="comandi">\n  <button type="button">Nuova partita</button>\n  <button type="button">Carica</button>\n  <button type="button">Esci</button>\n</div>')),
 L('06-flex-grow', 'Andare a capo e crescere: flex-wrap e flex',
   """- `flex-wrap: wrap` sul contenitore: se i figli non ci stanno, **vanno a capo**
- `flex: 1` su un figlio: **prende tutto lo spazio** rimasto (con più figli `flex: 1` lo dividono in parti uguali)

```css
.riga { display: flex; }
.ricerca { flex: 1; }     /* si allarga */
```""",
   C('<div class="r"><input class="campo"><button type="button">Vai</button></div>', '.r {\n  display: flex;\n}\n.campo {\n  flex: 1;\n}'),
   'Nella `.chat` (flex), fai in modo che il `.messaggio` occupi tutto lo spazio lasciato libero dal pulsante `.invia`.',
   C('<div class="chat">\n  <input class="messaggio" aria-label="Messaggio">\n  <button class="invia" type="button">Invia</button>\n</div>', '.chat {\n  display: flex;\n}\n\n.messaggio {\n  flex: 1;\n}'),
   'const c = el(".chat").getBoundingClientRect();\nconst m = el(".messaggio").getBoundingClientRect();\nconst b = el(".invia").getBoundingClientRect();\ncheck("in fila", Math.abs(m.top - b.top) < 5, "messaggio e pulsante sulla stessa riga");\ncheck("riempie", Math.round(m.width + b.width) >= Math.round(c.width) - 1, "il messaggio occupa tutto lo spazio libero (flex: 1)");',
   ['Il contenitore è flex.', 'Sul campo: `flex: 1;`'], start=C('<div class="chat">\n  <input class="messaggio" aria-label="Messaggio">\n  <button class="invia" type="button">Invia</button>\n</div>')),
], B('Boss: la barra dei comandi', 'Costruisci l\'interfaccia di gioco con flexbox.', [
   ('La `.hud` è una fila flex con il `.vita` a sinistra e il `.punti` a destra, centrati in verticale.', 'check("flex", css(".hud", "display") === "flex", "hud flex");\nconst h = el(".hud").getBoundingClientRect();\ncheck("punti a destra", Math.abs(el(".punti").getBoundingClientRect().right - h.right) <= 1, "i punti al bordo destro");\ncheck("centrati", css(".hud", "align-items") === "center", "align-items: center");', ['`justify-content: space-between`.', '`align-items: center`.']),
   ('La `.azioni` mette i pulsanti in fila con `8px` di spazio e, se non ci stanno, li manda a capo.', 'check("flex", css(".azioni", "display") === "flex", "azioni flex");\ncheck("gap", css(".azioni", "column-gap") === "8px", "gap 8px");\ncheck("a capo", css(".azioni", "flex-wrap") === "wrap", "flex-wrap: wrap");', ['`display: flex; gap: 8px; flex-wrap: wrap;`', 'Tutto sul contenitore `.azioni`.']),
   ('La `.schermata` è una colonna flex alta `300px`: la `.mappa` (in mezzo) deve occupare tutto lo spazio verticale lasciato libero da `.hud` e `.azioni`.', 'check("colonna", css(".schermata", "flex-direction") === "column", "flex-direction: column");\nconst s = el(".schermata").getBoundingClientRect();\ncheck("alta 300", Math.round(s.height) === 300, "height: 300px");\nconst tot = [".hud", ".mappa", ".azioni"].reduce((t, q) => t + el(q).getBoundingClientRect().height, 0);\ncheck("la mappa riempie", Math.round(tot) >= 299, "la mappa ha flex: 1");', ['`.schermata { display: flex; flex-direction: column; height: 300px; }`', '`.mappa { flex: 1; }`']),
 ], C('<div class="schermata">\n  <div class="hud">\n    <span class="vita">❤ 80</span>\n    <span class="punti">1200</span>\n  </div>\n  <div class="mappa">Mappa</div>\n  <div class="azioni">\n    <button type="button">Attacca</button>\n    <button type="button">Difendi</button>\n    <button type="button">Magia</button>\n  </div>\n</div>', '.schermata {\n  display: flex;\n  flex-direction: column;\n  height: 300px;\n}\n\n.hud {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n}\n\n.mappa {\n  flex: 1;\n}\n\n.azioni {\n  display: flex;\n  gap: 8px;\n  flex-wrap: wrap;\n}'),
  start=C('<div class="schermata">\n  <div class="hud">\n    <span class="vita">❤ 80</span>\n    <span class="punti">1200</span>\n  </div>\n  <div class="mappa">Mappa</div>\n  <div class="azioni">\n    <button type="button">Attacca</button>\n    <button type="button">Difendi</button>\n    <button type="button">Magia</button>\n  </div>\n</div>')))

# ------------------------------------------------------------ 8
sec('Grid, responsive e ritocchi', 'griglie, fr e repeat, span, media query, variabili, :hover, position, transizioni', [
 L('01-grid', 'Griglie: display grid',
   """`display: grid` dispone i figli in **righe e colonne**. `grid-template-columns` elenca la larghezza di ogni colonna:

```css
.galleria {
  display: grid;
  grid-template-columns: 100px 100px 100px;   /* 3 colonne */
}
```

I figli riempiono le celle in ordine, andando a capo da soli.""",
   C('<div class="g"><div>1</div><div>2</div><div>3</div><div>4</div></div>', '.g {\n  display: grid;\n  grid-template-columns: 50px 50px;\n}'),
   'Disponi le 6 `.cella` della `.scacchiera` in una griglia di **3 colonne** larghe `80px`.',
   C('<div class="scacchiera">\n  <div class="cella">1</div><div class="cella">2</div><div class="cella">3</div>\n  <div class="cella">4</div><div class="cella">5</div><div class="cella">6</div>\n</div>', '.scacchiera {\n  display: grid;\n  grid-template-columns: 80px 80px 80px;\n}'),
   'check("grid", css(".scacchiera", "display") === "grid", "display: grid");\nconst c = all(".cella").map((x) => x.getBoundingClientRect());\ncheck("tre per riga", c[0].top === c[2].top && c[3].top > c[2].top, "3 celle per riga, poi a capo");\ncheck("larghe 80", Math.round(c[0].width) === 80, "colonne di 80px");',
   ['`display: grid;` sul contenitore.', '`grid-template-columns: 80px 80px 80px;`'], start=C('<div class="scacchiera">\n  <div class="cella">1</div><div class="cella">2</div><div class="cella">3</div>\n  <div class="cella">4</div><div class="cella">5</div><div class="cella">6</div>\n</div>')),
 L('02-fr', 'Colonne flessibili: fr e repeat',
   """L'unità `fr` divide lo **spazio disponibile** in parti: `1fr 2fr` = la seconda colonna è larga il doppio della prima. `repeat(4, 1fr)` = 4 colonne uguali.

```css
.layout {
  display: grid;
  grid-template-columns: 200px 1fr;   /* barra laterale fissa + resto */
  gap: 16px;
}
```""",
   C('<div class="t"><div>A</div><div>B</div><div>C</div></div>', '.t {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n}'),
   'Crea nella `.galleria` una griglia di **4 colonne uguali** con `repeat` e `fr`, con `10px` di spazio tra le celle.',
   C('<div class="galleria">\n  <div>1</div><div>2</div><div>3</div><div>4</div>\n  <div>5</div><div>6</div><div>7</div><div>8</div>\n</div>', '.galleria {\n  display: grid;\n  grid-template-columns: repeat(4, 1fr);\n  gap: 10px;\n}'),
   'const c = all(".galleria > div").map((x) => x.getBoundingClientRect());\ncheck("quattro per riga", c[0].top === c[3].top && c[4].top > c[3].top, "4 colonne");\ncheck("uguali", Math.abs(c[0].width - c[3].width) < 1, "colonne uguali (1fr)");\ncheck("spazio", Math.round(c[1].left - c[0].right) === 10, "gap 10px");',
   ['`repeat(4, 1fr)`', 'Lo spazio con `gap: 10px;`.'], start=C('<div class="galleria">\n  <div>1</div><div>2</div><div>3</div><div>4</div>\n  <div>5</div><div>6</div><div>7</div><div>8</div>\n</div>')),
 L('03-span', 'Celle più grandi: grid-column',
   """Un figlio può occupare **più colonne** con `grid-column: span N`:

```css
.titolo {
  grid-column: span 3;   /* largo 3 colonne */
}
```

Con `grid-column: 1 / -1` occupa tutta la riga, qualunque sia il numero di colonne.""",
   C('<div class="g"><div class="largo">Lungo</div><div>a</div><div>b</div></div>', '.g {\n  display: grid;\n  grid-template-columns: 1fr 1fr;\n}\n.largo {\n  grid-column: span 2;\n}'),
   'La `.pagina` ha 3 colonne uguali: fai in modo che l\'`.intestazione` occupi **tutta la prima riga**.',
   C('<div class="pagina">\n  <div class="intestazione">Titolo</div>\n  <div>A</div><div>B</div><div>C</div>\n</div>', '.pagina {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n}\n\n.intestazione {\n  grid-column: 1 / -1;\n}'),
   'const p = el(".pagina").getBoundingClientRect();\nconst h = el(".intestazione").getBoundingClientRect();\ncheck("tutta la riga", Math.abs(h.width - p.width) <= 1, "l\'intestazione è larga quanto la griglia");\nconst c = all(".pagina > div:not(.intestazione)").map((x) => x.getBoundingClientRect());\ncheck("tre colonne sotto", c[0].top === c[2].top && c[0].top >= h.bottom, "A, B, C nella riga sotto");',
   ['Prima la griglia di 3 colonne sulla `.pagina`.', '`.intestazione { grid-column: 1 / -1; }` (oppure `span 3`).'], start=C('<div class="pagina">\n  <div class="intestazione">Titolo</div>\n  <div>A</div><div>B</div><div>C</div>\n</div>')),
 L('04-media', 'Responsive: media query',
   """Una **media query** applica delle regole **solo** in certe condizioni, ad esempio quando lo schermo è stretto:

```css
.colonne { display: flex; }

@media (max-width: 600px) {
  .colonne { flex-direction: column; }   /* sul telefono: in colonna */
}
```

Così la stessa pagina si adatta a telefono, tablet e computer.""",
   C('<p class="t">Ciao</p>', '.t {\n  font-size: 24px;\n}\n\n@media (max-width: 500px) {\n  .t {\n    font-size: 16px;\n  }\n}'),
   'Rendi la `.griglia` di 3 colonne uguali; poi, con una media query `max-width: 600px`, falla diventare di **1 sola colonna**.',
   C('<div class="griglia">\n  <div>1</div><div>2</div><div>3</div>\n</div>', '.griglia {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n}\n\n@media (max-width: 600px) {\n  .griglia {\n    grid-template-columns: 1fr;\n  }\n}'),
   REGOLE + 'const c = all(".griglia > div").map((x) => x.getBoundingClientRect());\ncheck("tre colonne su schermo largo", c[0].top === c[2].top, "a 800px di larghezza le celle sono in fila (3 colonne)");\nconst mq = regole.find((r) => r.media && /max-width:\\s*600px/.test(r.conditionText || r.media.mediaText));\ncheck("media query", !!mq, "serve @media (max-width: 600px)");\ncheck("una colonna", mq && [...mq.cssRules].some((r) => /\\.griglia/.test(r.selectorText) && /^1fr$|^100%$|^auto$/.test(r.style.gridTemplateColumns.trim())), "dentro la media query, .griglia con grid-template-columns: 1fr");',
   ['Prima la regola normale con `repeat(3, 1fr)`.', 'Poi `@media (max-width: 600px) { .griglia { grid-template-columns: 1fr; } }`.'], start=C('<div class="griglia">\n  <div>1</div><div>2</div><div>3</div>\n</div>')),
 L('05-variabili', 'Variabili CSS',
   """Le **variabili CSS** (custom properties) iniziano con `--` e si leggono con `var()`. Si definiscono di solito su `:root` (tutta la pagina): cambiandole una volta, cambia tutto il tema.

```css
:root {
  --primario: #3b8bff;
}
.bottone { background-color: var(--primario); }
```""",
   C('<h1 class="t">Tema</h1>', ':root {\n  --accento: tomato;\n}\n.t {\n  color: var(--accento);\n}'),
   'Definisci su `:root` le variabili `--sfondo: #10101a` e `--testo: #f4f1e8`, e usale per `background-color` e `color` del `.pannello`.',
   C('<div class="pannello">Statistiche</div>', ':root {\n  --sfondo: #10101a;\n  --testo: #f4f1e8;\n}\n\n.pannello {\n  background-color: var(--sfondo);\n  color: var(--testo);\n}'),
   'const root = getComputedStyle(document.documentElement);\ncheck("variabili", root.getPropertyValue("--sfondo").trim().toLowerCase() === "#10101a" && root.getPropertyValue("--testo").trim().toLowerCase() === "#f4f1e8", "su :root servono --sfondo e --testo");\ncheck("usate", css(".pannello", "background-color") === "rgb(16, 16, 26)" && css(".pannello", "color") === "rgb(244, 241, 232)", "il pannello usa le variabili");\ncheck("con var()", /var\\(--sfondo\\)/.test(document.querySelector("style").textContent), "usa var(--sfondo) invece di riscrivere il colore");',
   ['`:root { --sfondo: #10101a; --testo: #f4f1e8; }`', '`background-color: var(--sfondo);`'], start=C('<div class="pannello">Statistiche</div>')),
 L('06-hover', 'Stati: :hover e :focus',
   """Le **pseudo-classi** colpiscono un elemento in un certo **stato**:

- `:hover`: quando il mouse ci passa sopra
- `:focus-visible`: quando è selezionato con la tastiera (importante per l'accessibilità!)

```css
.bottone:hover { background-color: gold; }
.bottone:focus-visible { outline: 3px solid blue; }
```""",
   C('<a class="l" href="#">Link</a>', '.l:hover {\n  color: red;\n}'),
   'Al passaggio del mouse lo `.slot` deve avere lo sfondo `gold`; quando è selezionato da tastiera (`:focus-visible`) un `outline` di `3px solid white`.',
   C('<button class="slot" type="button">Spada</button>', '.slot:hover {\n  background-color: gold;\n}\n\n.slot:focus-visible {\n  outline: 3px solid white;\n}'),
   REGOLE + 'const h = regole.find((r) => /\\.slot:hover/.test(r.selectorText || ""));\ncheck("hover", h && h.style.backgroundColor === "gold", "serve .slot:hover con background-color: gold");\nconst f = regole.find((r) => /\\.slot:focus-visible/.test(r.selectorText || ""));\ncheck("focus", f && /3px/.test(f.style.outline) && /solid/.test(f.style.outline), "serve .slot:focus-visible con outline: 3px solid white");',
   ['Due regole: `.slot:hover` e `.slot:focus-visible`.', 'Niente spazio tra `.slot` e i due punti.'], start=C('<button class="slot" type="button">Spada</button>')),
 L('07-position', 'Posizionare: relative e absolute',
   """- `position: relative` sul contenitore lo rende il **riferimento**
- `position: absolute` su un figlio lo toglie dal flusso e lo piazza con `top`, `right`, `bottom`, `left` **rispetto a quel contenitore**

```css
.carta { position: relative; }
.badge { position: absolute; top: 0; right: 0; }   /* angolo in alto a destra */
```""",
   C('<div class="box"><span class="x">✕</span></div>', '.box {\n  position: relative;\n  height: 50px;\n}\n.x {\n  position: absolute;\n  top: 4px;\n  right: 4px;\n}'),
   'Metti il `.badge` nell\'angolo **in alto a destra** dell\'`.avatar` (alto e largo `100px`).',
   C('<div class="avatar">\n  <span class="badge">3</span>\n</div>', '.avatar {\n  width: 100px;\n  height: 100px;\n  position: relative;\n}\n\n.badge {\n  position: absolute;\n  top: 0;\n  right: 0;\n}'),
   'const a = el(".avatar").getBoundingClientRect();\nconst b = el(".badge").getBoundingClientRect();\ncheck("absolute", css(".badge", "position") === "absolute", "il badge ha position: absolute");\ncheck("in alto", Math.abs(b.top - a.top) <= 1, "il badge tocca il bordo superiore dell\'avatar");\ncheck("a destra", Math.abs(b.right - a.right) <= 1, "il badge tocca il bordo destro dell\'avatar");',
   ['Sull\'avatar `position: relative;`.', 'Sul badge `position: absolute; top: 0; right: 0;`.'], start=C('<div class="avatar">\n  <span class="badge">3</span>\n</div>', '.avatar {\n  width: 100px;\n  height: 100px;\n  /* scrivi qui */\n}')),
 L('08-transition', 'Animazioni morbide: transition',
   """`transition` fa cambiare una proprietà **gradualmente** invece che di colpo:

```css
.bottone {
  background-color: gray;
  transition: background-color 0.3s;
}
.bottone:hover { background-color: gold; }
```

Si scrive la proprietà da animare e la durata (`0.3s` = 3 decimi di secondo).""",
   C('<div class="c">Box</div>', '.c {\n  transition: transform 0.5s;\n}\n.c:hover {\n  transform: scale(1.1);\n}'),
   'Fai in modo che la `.moneta` cambi la sua `transform` in `0.4s`, e che al passaggio del mouse si ingrandisca con `transform: scale(1.2)`.',
   C('<div class="moneta">🪙</div>', '.moneta {\n  transition: transform 0.4s;\n}\n\n.moneta:hover {\n  transform: scale(1.2);\n}'),
   REGOLE + 'check("durata", css(".moneta", "transition-duration") === "0.4s", "transition di 0.4s sulla moneta");\ncheck("proprietà", /transform|all/.test(css(".moneta", "transition-property")), "la transizione riguarda transform");\nconst h = regole.find((r) => /\\.moneta:hover/.test(r.selectorText || ""));\ncheck("ingrandimento", h && /scale\\(1\\.2\\)/.test(h.style.transform), ".moneta:hover con transform: scale(1.2)");',
   ['`.moneta { transition: transform 0.4s; }`', '`.moneta:hover { transform: scale(1.2); }`'], start=C('<div class="moneta">🪙</div>')),
], B('Boss: il Re Spettro dei fogli di stile', 'L\'ultimo boss vuole una pagina che si adatta a ogni schermo.', [
   ('Su `:root` definisci `--accento: #ff4fd8`. La `.vetrina` è una griglia di 3 colonne uguali con `12px` di spazio; il `.titolo` occupa tutta la prima riga ed è colorato con `var(--accento)`.', 'check("variabile", getComputedStyle(document.documentElement).getPropertyValue("--accento").trim().toLowerCase() === "#ff4fd8", "--accento su :root");\nconst it = all(".vetrina .oggetto").map((x) => x.getBoundingClientRect());\ncheck("tre colonne", it[0].top === it[2].top && Math.round(it[1].left - it[0].right) === 12, "3 colonne con gap 12px");\ncheck("titolo largo", Math.abs(el(".titolo").getBoundingClientRect().width - el(".vetrina").getBoundingClientRect().width) <= 1, "il titolo occupa tutta la riga");\ncheck("colore", css(".titolo", "color") === "rgb(255, 79, 216)", "titolo color: var(--accento)");', ['`grid-template-columns: repeat(3, 1fr); gap: 12px;`', '`.titolo { grid-column: 1 / -1; color: var(--accento); }`']),
   ('Ogni `.oggetto` è `position: relative`; il suo `.prezzo` sta nell\'angolo in basso a destra. Al passaggio del mouse l\'oggetto si alza con `transform: translateY(-4px)`, con una `transition` di `0.2s`.', REGOLE + 'const o = el(".oggetto").getBoundingClientRect();\nconst p = el(".oggetto .prezzo").getBoundingClientRect();\ncheck("prezzo in basso a destra", Math.abs(p.right - o.right) <= 1 && Math.abs(p.bottom - o.bottom) <= 1, "prezzo absolute con bottom: 0 e right: 0");\ncheck("transizione", css(".oggetto", "transition-duration") === "0.2s", "transition 0.2s");\nconst h = regole.find((r) => /\\.oggetto:hover/.test(r.selectorText || ""));\ncheck("hover", h && /translateY\\(-4px\\)/.test(h.style.transform), ".oggetto:hover con translateY(-4px)");', ['`.oggetto { position: relative; transition: transform 0.2s; }`', '`.prezzo { position: absolute; bottom: 0; right: 0; }`']),
   ('Con `@media (max-width: 600px)` la `.vetrina` diventa di **1 colonna** e il `.titolo` passa a `font-size: 20px`.', REGOLE + 'const mq = regole.find((r) => r.media && /max-width:\\s*600px/.test(r.conditionText || r.media.mediaText));\ncheck("media query", !!mq, "serve @media (max-width: 600px)");\nconst dentro = mq ? [...mq.cssRules] : [];\ncheck("una colonna", dentro.some((r) => /\\.vetrina/.test(r.selectorText) && /^1fr$/.test(r.style.gridTemplateColumns.trim())), ".vetrina con 1fr nella media query");\ncheck("titolo piccolo", dentro.some((r) => /\\.titolo/.test(r.selectorText) && r.style.fontSize === "20px"), ".titolo con font-size 20px nella media query");', ['Le regole dentro `@media (max-width: 600px) { ... }`.', '`.vetrina { grid-template-columns: 1fr; }`']),
 ], C('<div class="vetrina">\n  <h2 class="titolo">Negozio di Bit</h2>\n  <div class="oggetto">Spada <span class="prezzo">50</span></div>\n  <div class="oggetto">Scudo <span class="prezzo">40</span></div>\n  <div class="oggetto">Pozione <span class="prezzo">5</span></div>\n</div>', ':root {\n  --accento: #ff4fd8;\n}\n\n.vetrina {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n  gap: 12px;\n}\n\n.titolo {\n  grid-column: 1 / -1;\n  color: var(--accento);\n}\n\n.oggetto {\n  position: relative;\n  height: 80px;\n  transition: transform 0.2s;\n}\n\n.oggetto:hover {\n  transform: translateY(-4px);\n}\n\n.prezzo {\n  position: absolute;\n  bottom: 0;\n  right: 0;\n}\n\n@media (max-width: 600px) {\n  .vetrina {\n    grid-template-columns: 1fr;\n  }\n\n  .titolo {\n    font-size: 20px;\n  }\n}'),
  start=C('<div class="vetrina">\n  <h2 class="titolo">Negozio di Bit</h2>\n  <div class="oggetto">Spada <span class="prezzo">50</span></div>\n  <div class="oggetto">Scudo <span class="prezzo">40</span></div>\n  <div class="oggetto">Pozione <span class="prezzo">5</span></div>\n</div>', '.oggetto {\n  height: 80px;\n}\n\n/* scrivi qui */')))
