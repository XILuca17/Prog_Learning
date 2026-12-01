// Traduce gli errori tecnici in spiegazioni semplici in italiano.
// Ogni regola: [regex, (match) => spiegazione]. La prima che corrisponde vince.

const common = [
  [/division by zero|divide by zero|DivideByZero|ZeroDivision|integer divide by zero|attempt to divide by zero/i, () => 'Stai dividendo per zero: in matematica (e nei computer) non si può. Controlla il divisore prima di dividere.'],
  [/index out of range|IndexError|out of bounds|ArrayIndexOutOfBounds|IndexOutOfRange|index out of bounds|Index was outside/i, () => 'Stai leggendo una posizione che non esiste nella lista/array. Ricorda: gli indici partono da 0 e l\'ultimo è lunghezza − 1.'],
  [/stack overflow|maximum recursion|RecursionError|Maximum call stack|StackOverflow/i, () => 'La funzione chiama sé stessa all\'infinito (ricorsione senza fine). Serve un "caso base" che fermi la ricorsione.'],
  [/null pointer|NullPointerException|NullReferenceException|nil can't|undefined method .* for nil|Cannot read propert(y|ies) of (undefined|null)|unexpectedly found nil/i, () => 'Stai usando un valore "vuoto" (null/nil/undefined) come se contenesse qualcosa. Controlla che la variabile abbia davvero un valore.'],
];

const rules = {
  python: [
    [/IndentationError: expected an indented block/, () => 'Dopo i due punti ":" (if, for, def…) la riga successiva deve essere rientrata di 4 spazi.'],
    [/IndentationError: unexpected indent/, () => 'C\'è una riga rientrata (con spazi all\'inizio) dove non dovrebbe. In Python i rientri hanno un significato: allinea la riga con quelle vicine.'],
    [/IndentationError|TabError/, () => 'I rientri non sono coerenti. Usa sempre 4 spazi per ogni livello e non mischiare spazi e tabulazioni.'],
    [/SyntaxError: .*expected ':'/, () => 'Manca il simbolo ":" alla fine della riga (dopo if, for, while, def, class…).'],
    [/SyntaxError: unterminated string|EOL while scanning/, () => 'Una stringa non è chiusa: hai aperto le virgolette ma non le hai chiuse.'],
    [/SyntaxError: '\(' was never closed|unexpected EOF/, () => 'Una parentesi è stata aperta ma non chiusa. Conta le parentesi ( ) [ ] { }.'],
    [/SyntaxError: invalid syntax. Perhaps you forgot a comma/, () => 'Probabilmente manca una virgola tra due elementi.'],
    [/SyntaxError/, () => 'Python non riesce a leggere questa riga: c\'è un errore di scrittura (sintassi). Controlla parentesi, virgolette e due punti.'],
    [/NameError: name '(\w+)' is not defined/, (m) => `Il nome "${m[1]}" non esiste. Forse è scritto in modo diverso (maiuscole/minuscole contano), oppure non l'hai ancora creato o la funzione non è definita.`],
    [/TypeError: can only concatenate str \(not "(\w+)"\) to str/, (m) => `Stai unendo una stringa con un ${m[1]}. Converti il numero con str(...) oppure usa una f-string: f"testo {valore}".`],
    [/TypeError: unsupported operand type\(s\) for ([^:]+): '(\w+)' and '(\w+)'/, (m) => `L'operazione "${m[1].trim()}" non funziona tra ${m[2]} e ${m[3]}. Forse un numero è in realtà una stringa? Usa int(...) o str(...).`],
    [/TypeError: (\w+)\(\) missing (\d+) required positional argument/, (m) => `Hai chiamato ${m[1]}() con meno argomenti del necessario (ne mancano ${m[2]}).`],
    [/TypeError: (\w+)\(\) takes (\d+) positional arguments? but (\d+)/, (m) => `${m[1]}() accetta ${m[2]} argomenti ma gliene hai passati ${m[3]}.`],
    [/TypeError: '(\w+)' object is not callable/, (m) => `Stai usando un ${m[1]} come se fosse una funzione (con le parentesi). Forse hai dato a una variabile lo stesso nome di una funzione?`],
    [/TypeError: '(\w+)' object is not subscriptable/, (m) => `Non puoi usare le parentesi quadre [ ] su un ${m[1]}.`],
    [/ValueError: invalid literal for int\(\)/, () => 'int(...) ha ricevuto un testo che non è un numero intero.'],
    [/KeyError: (.+)/, (m) => `La chiave ${m[1]} non esiste nel dizionario. Controlla di averla scritta bene o usa .get().`],
    [/AttributeError: '(\w+)' object has no attribute '(\w+)'/, (m) => `Un ${m[1]} non ha "${m[2]}". Forse il nome è sbagliato?`],
    [/UnboundLocalError/, () => 'Usi una variabile dentro una funzione prima di averle dato un valore.'],
  ],
  javascript: [
    [/ReferenceError: (\w+) is not defined/, (m) => `"${m[1]}" non esiste. Controlla come è scritto (maiuscole comprese) e di averlo dichiarato con let, const o function.`],
    [/Cannot access '(\w+)' before initialization/, (m) => `Usi "${m[1]}" prima della riga in cui lo dichiari con let/const.`],
    [/Assignment to constant variable/, () => 'Stai cambiando il valore di una costante (const). Se deve cambiare, dichiarala con let.'],
    [/(\w+(?:\.\w+)*) is not a function/, (m) => `"${m[1]}" non è una funzione: forse il nome è sbagliato o non è ancora stata definita.`],
    [/Unexpected end of input/, () => 'Il codice finisce all\'improvviso: probabilmente manca una parentesi graffa } o tonda ) di chiusura.'],
    [/Unexpected token/, () => 'C\'è un simbolo fuori posto. Controlla parentesi, virgole e punti e virgola vicino alla riga indicata.'],
    [/missing \) after argument list/, () => 'Manca una parentesi tonda ) di chiusura, o una virgola tra gli argomenti.'],
    [/Invalid or unexpected token|Unterminated string/, () => 'Una stringa non è chiusa oppure c\'è un carattere strano. Controlla le virgolette.'],
    [/has already been declared/, () => 'Hai dichiarato due volte la stessa variabile. Usa un nome diverso o togli una dichiarazione.'],
    [/SyntaxError/, () => 'Errore di scrittura (sintassi): JavaScript non riesce a leggere il codice. Controlla parentesi e virgolette.'],
  ],
  typescript: [
    [/TS2322: Type '(.+?)' is not assignable to type '(.+?)'/, (m) => `Stai mettendo un valore di tipo ${m[1]} dove serve un ${m[2]}. TypeScript controlla che i tipi combacino.`],
    [/TS2345: Argument of type '(.+?)' is not assignable to parameter of type '(.+?)'/, (m) => `Passi un ${m[1]} a una funzione che si aspetta un ${m[2]}.`],
    [/TS2304: Cannot find name '(\w+)'/, (m) => `"${m[1]}" non esiste. Forse è scritto male o non l'hai ancora dichiarato.`],
    [/TS2339: Property '(\w+)' does not exist on type '(.+?)'/, (m) => `Il tipo ${m[2]} non ha la proprietà "${m[1]}". Controlla il nome o aggiungila all'interfaccia.`],
    [/TS7006: Parameter '(\w+)' implicitly has an 'any' type/, (m) => `Al parametro "${m[1]}" manca il tipo. Scrivi ad esempio ${m[1]}: number.`],
    [/TS2741: Property '(\w+)' is missing/, (m) => `Manca la proprietà obbligatoria "${m[1]}" nell'oggetto.`],
    [/TS2554: Expected (\d+) arguments?, but got (\d+)/, (m) => `La funzione vuole ${m[1]} argomenti, ne hai passati ${m[2]}.`],
    [/TS2355|TS2366/, () => 'La funzione dichiara di restituire un valore, ma in qualche caso non fa return.'],
    [/TS1005: '(.+?)' expected/, (m) => `Manca "${m[1]}" vicino alla riga indicata.`],
    [/TS2588: Cannot assign to '(\w+)' because it is a constant/, (m) => `"${m[1]}" è una costante: non puoi cambiarla. Usa let se deve cambiare.`],
  ],
  c: [
    [/use of undeclared identifier '(\w+)'/, (m) => `"${m[1]}" non è dichiarato. In C ogni variabile va dichiarata con il suo tipo (es. int ${m[1]} = 0;) e le funzioni devono essere definite prima dell'uso.`],
    [/expected ';'/, () => 'Manca il punto e virgola ";" alla fine di un\'istruzione.'],
    [/call to undeclared function '(\w+)'|implicit declaration of function '(\w+)'/, (m) => `La funzione "${m[1] || m[2]}" non è stata dichiarata. Forse manca un #include o è definita dopo l'uso.`],
    [/undefined symbol: (\w+)/, (m) => `Il programma usa "${m[1]}" ma non trova la sua definizione. Hai scritto la funzione?`],
    [/incompatible (pointer|integer) types?|incompatible types/, () => 'Stai mescolando tipi diversi (ad esempio un numero e un puntatore).'],
    [/expected '\}'|expected '\)'/, () => 'Manca una parentesi di chiusura } o ).'],
    [/redefinition of '(\w+)'/, (m) => `"${m[1]}" è definito due volte.`],
    [/too (few|many) arguments to function call/, (m) => `Hai passato troppi ${m[1] === 'few' ? 'pochi' : 'molti'} argomenti alla funzione.`],
    [/unreachable|RuntimeError: memory access out of bounds/, () => 'Il programma ha letto o scritto fuori dalla memoria consentita (ad esempio oltre la fine di un array).'],
    [/no member named '(\w+)'/, (m) => `La struttura non ha un campo chiamato "${m[1]}".`],
  ],
  go: [
    [/undefined: (\w+)/, (m) => `"${m[1]}" non è definito. Controlla il nome (in Go le maiuscole contano) e di averlo dichiarato.`],
    [/declared and not used|declared but not used/, () => 'Hai dichiarato una variabile che poi non usi: in Go è un errore. Usala o toglila.'],
    [/expected '(.+?)'/, (m) => `Manca "${m[1]}" vicino alla riga indicata.`],
    [/cannot use (.+) as (.+) value/, (m) => `Tipo sbagliato: stai usando ${m[1]} come ${m[2]}.`],
    [/mismatched types/, () => 'Stai combinando due tipi diversi (per esempio int e float64). Converti uno dei due.'],
    [/missing return/, () => 'La funzione deve restituire un valore in tutti i casi: manca un return.'],
  ],
  ruby: [
    [/undefined local variable or method '(\w+)'/, (m) => `"${m[1]}" non esiste: né variabile né metodo con questo nome. Controlla come è scritto.`],
    [/undefined method '(\w+)' for/, (m) => `Il metodo "${m[1]}" non esiste per quel valore.`],
    [/syntax errors? found|syntax error|unexpected end-of-input|expected an `end`/, () => 'Errore di scrittura: spesso manca un "end" per chiudere def, if, do o un blocco.'],
    [/wrong number of arguments \(given (\d+), expected (\d+)\)/, (m) => `Hai passato ${m[1]} argomenti, ma il metodo ne vuole ${m[2]}.`],
    [/no implicit conversion of (\w+) into String|String can't be coerced/, (m) => `Non puoi unire una stringa con un ${m[1] || 'numero'}: usa .to_s o l'interpolazione "#{valore}".`],
  ],
  php: [
    [/Undefined variable \$(\w+)/, (m) => `La variabile $${m[1]} non esiste ancora. In PHP ogni variabile inizia con $ e va assegnata prima dell'uso.`],
    [/Call to undefined function (\w+)/, (m) => `La funzione ${m[1]}() non esiste. Controlla il nome.`],
    [/syntax error, unexpected (.+?) in/, (m) => `Errore di scrittura: simbolo inatteso ${m[1]}. Spesso manca un ";" o una parentesi.`],
    [/syntax error/, () => 'Errore di scrittura (sintassi): controlla punti e virgola, parentesi e il $ davanti alle variabili.'],
    [/Unsupported operand types/, () => 'Stai facendo un\'operazione tra tipi incompatibili (per esempio un array e un numero).'],
    [/Too few arguments to function (\w+)/, (m) => `Hai chiamato ${m[1]}() con troppi pochi argomenti.`],
  ],
  sql: [
    [/no such table: (\w+)/, (m) => `La tabella "${m[1]}" non esiste. Controlla il nome nelle tabelle disponibili.`],
    [/no such column: (\S+)/, (m) => `La colonna "${m[1]}" non esiste. Controlla come è scritta.`],
    [/near "(.+?)": syntax error/, (m) => `Errore di scrittura vicino a "${m[1]}". Controlla l'ordine: SELECT … FROM … WHERE … ORDER BY …`],
    [/incomplete input/, () => 'La query è incompleta: forse manca una parentesi o una parte dopo WHERE/FROM.'],
    [/UNIQUE constraint failed/, () => 'Stai inserendo un valore che deve essere unico ma esiste già.'],
    [/NOT NULL constraint failed: (\S+)/, (m) => `La colonna ${m[1]} non può restare vuota.`],
    [/ambiguous column name: (\S+)/, (m) => `La colonna "${m[1]}" esiste in più tabelle: specifica quale, es. tabella.${m[1]}.`],
  ],
  java: [
    [/cannot find symbol[\s\S]*?symbol:\s+(?:variable|method|class) (\w+)/, (m) => `Java non trova "${m[1]}". Controlla il nome (maiuscole comprese) e di averlo dichiarato.`],
    [/';' expected/, () => 'Manca il punto e virgola ";" alla fine dell\'istruzione.'],
    [/incompatible types: (.+?) cannot be converted to (.+)/, (m) => `Tipo sbagliato: ${m[1]} non può diventare ${m[2]}.`],
    [/missing return statement/, () => 'Il metodo deve restituire un valore: manca un return.'],
    [/class, interface, enum, or record expected|reached end of file while parsing/, () => 'Le parentesi graffe { } non tornano: probabilmente ne manca una.'],
    [/might not have been initialized/, () => 'Usi una variabile prima di averle dato un valore.'],
  ],
  csharp: [
    [/CS0103: The name '(\w+)' does not exist/, (m) => `"${m[1]}" non esiste in questo punto. Controlla il nome e dove è dichiarato.`],
    [/CS1002: ; expected/, () => 'Manca il punto e virgola ";".'],
    [/CS0029: Cannot implicitly convert type '(.+?)' to '(.+?)'/, (m) => `Non puoi mettere un ${m[1]} dove serve un ${m[2]}.`],
    [/CS0161: .*not all code paths return a value/, () => 'In qualche caso il metodo non restituisce un valore: manca un return.'],
    [/CS1513: } expected/, () => 'Manca una parentesi graffa } di chiusura.'],
    [/CS0165: Use of unassigned local variable '(\w+)'/, (m) => `Usi "${m[1]}" prima di averle dato un valore.`],
  ],
  kotlin: [
    [/Unresolved reference:? '?(\w+)'?/, (m) => `Kotlin non trova "${m[1]}". Controlla il nome e di averlo dichiarato.`],
    [/Val cannot be reassigned|'val' cannot be reassigned/, () => 'Una variabile "val" non può cambiare. Se deve cambiare, usa "var".'],
    [/Type mismatch|type mismatch|Argument type mismatch|Initializer type mismatch|Return type mismatch|Assignment type mismatch/, () => 'Tipo sbagliato: stai usando un valore di un tipo dove ne serve un altro.'],
    [/Only safe \(\?\.\) or non-null asserted/, () => 'Questa variabile può essere null: usa ?. oppure controlla che non sia null.'],
    [/Expecting/, () => 'Errore di scrittura: manca un simbolo (parentesi, virgola…) vicino alla riga indicata.'],
  ],
  swift: [
    [/cannot find '(\w+)' in scope/, (m) => `Swift non trova "${m[1]}". Controlla il nome e di averlo dichiarato.`],
    [/cannot assign to value: '(\w+)' is a 'let' constant/, (m) => `"${m[1]}" è una costante (let). Usa var se deve cambiare.`],
    [/cannot convert value of type '(.+?)' to (?:specified type|expected argument type) '(.+?)'/, (m) => `Tipo sbagliato: ${m[1]} al posto di ${m[2]}.`],
    [/missing return in/, () => 'Manca un return in qualche caso.'],
    [/expected '(.+?)'/, (m) => `Manca "${m[1]}".`],
  ],
  rust: [
    [/cannot find value `(\w+)` in this scope/, (m) => `Rust non trova "${m[1]}". Controlla il nome e di averlo dichiarato con let.`],
    [/cannot assign twice to immutable variable `(\w+)`/, (m) => `"${m[1]}" è immutabile: in Rust le variabili non cambiano se non le dichiari con "let mut".`],
    [/mismatched types/, () => 'Tipi diversi: Rust non converte da solo (es. i32 e f64, String e &str).'],
    [/borrow of moved value: `(\w+)`/, (m) => `"${m[1]}" è stato "spostato" e non lo puoi più usare. Prova a passarlo per riferimento (&${m[1]}) o a clonarlo.`],
    [/cannot borrow .* as mutable/, () => 'Stai modificando qualcosa che non è mutabile: serve "mut" (e &mut nei riferimenti).'],
    [/expected `;`|expected one of/, () => 'Manca un simbolo (spesso ";") vicino alla riga indicata.'],
    [/cannot find function `(\w+)`/, (m) => `La funzione "${m[1]}" non esiste.`],
  ],
  bash: [
    [/command not found/, () => 'Bash non trova questo comando: controlla come è scritto. Ricorda: niente spazi attorno a "=" quando assegni una variabile (nome=valore).'],
    [/syntax error near unexpected token `(.+?)'/, (m) => `Errore di scrittura vicino a "${m[1]}". Controlla then/fi, do/done e le parentesi.`],
    [/unexpected end of file/, () => 'Il file finisce troppo presto: probabilmente manca un "fi", "done" o "}".'],
    [/integer expression expected/, () => 'Nel confronto serve un numero, ma la variabile contiene altro (o è vuota).'],
    [/unbound variable/, () => 'Stai usando una variabile mai assegnata.'],
  ],
};
rules.cpp = [
  [/no member named '(\w+)' in namespace 'std'/, (m) => `std::${m[1]} non esiste o manca l'#include giusto.`],
  [/no matching function for call to '(\w+)'/, (m) => `Nessuna versione di ${m[1]}() accetta questi argomenti: controlla numero e tipi.`],
  [/cannot use 'throw' with exceptions disabled|exceptions disabled/, () => 'In questo ambiente le eccezioni C++ (throw/try) sono disattivate: usa valori di ritorno per segnalare gli errori.'],
  ...rules.c,
];
rules.htmlcss = [];

export function explainError(language, text) {
  const s = String(text || '');
  for (const [re, fn] of [...(rules[language] || []), ...common]) {
    const m = s.match(re);
    if (m) return fn(m);
  }
  return null;
}

/** Messaggio completo per l'interfaccia a partire dal verdetto del motore. */
export function describeFailure(language, verdict) {
  if (verdict.timedOut)
    return {
      title: 'Tempo scaduto ⏰',
      body: 'Il programma ci ha messo troppo ed è stato fermato. Spesso è un ciclo infinito: controlla che la condizione del ciclo prima o poi diventi falsa.',
      next: 'Trova il ciclo (while/for), controlla che la variabile della condizione cambi a ogni giro, poi premi Prova.',
    };
  if (verdict.memoryExceeded)
    return { title: 'Memoria esaurita', body: 'Il programma ha usato troppa memoria ed è stato fermato. Forse una lista cresce senza fine?', next: 'Cerca un ciclo che aggiunge elementi senza fermarsi, correggilo e premi Prova.' };
  const err = verdict.compileError || verdict.error;
  if (err) {
    if (err.kind === 'runner' || err.kind === 'runtime') return { title: 'Esecuzione non disponibile', body: err.message, technical: '', next: 'Non è colpa del tuo codice: non hai perso PV. Riprova quando il problema è risolto.' };
    const technical = err.text || err.message || '';
    const simple = explainError(language, technical + '\n' + (verdict.stderr || '')) ||
      (verdict.compileError
        ? 'Il codice contiene un errore di scrittura e non può partire. Leggi il messaggio tecnico qui sotto: indica la riga.'
        : 'Il programma si è fermato con un errore mentre girava.');
    const where = err.inTests
      ? ' (l\'errore è scattato durante i test: probabilmente manca qualcosa che i test si aspettano, come una funzione con il nome giusto)'
      : err.line ? ` (riga ${err.line})` : '';
    const next = verdict.compileError
      ? `Correggi ${err.line && !err.inTests ? `la riga ${err.line} (è evidenziata nell'editor)` : 'l\'errore di scrittura'} e premi Prova per controllare senza rischi.`
      : err.inTests
        ? 'Controlla che nomi e parametri delle funzioni siano esattamente quelli chiesti dall\'esercizio, poi premi Prova.'
        : 'Leggi la spiegazione qui sopra, correggi la riga indicata e premi Prova.';
    return { title: verdict.compileError ? 'Errore nel codice' : 'Errore durante l\'esecuzione', body: simple + where, technical, line: err.inTests ? null : err.line, next };
  }
  const failed = verdict.tests.filter((t) => !t.ok);
  if (failed.length)
    return {
      title: `${failed.length} test non superat${failed.length === 1 ? 'o' : 'i'}`,
      body: 'Il programma gira, ma non fa ancora quello che chiede l\'esercizio.',
      next: 'Guarda i test con ✘ qui sotto: dicono cosa ci si aspettava e cosa hai ottenuto. Correggi e premi Prova (gratis) prima di riprovare. Bloccato? Usa un Suggerimento o il tuo pet.',
    };
  return { title: 'Qualcosa non va', body: 'Non ho trovato risultati da verificare.' };
}
