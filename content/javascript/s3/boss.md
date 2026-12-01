---
title: "Boss: il registro della gilda"
type: boss
xp: 140
---

# Spiegazione
Il Mastro della Gilda vuole un registro degli avventurieri a prova di imbroglioni. Userai **classi con campi privati, getter, ereditarietà, Map, Set e JSON**.

# Esempio
```javascript
class Registro {
  #voci = new Map();
  get dimensione() { return this.#voci.size; }
}
```

# Esercizio
Costruisci la classe `Gilda`. Ogni avventuriero ha `nome` (unico), `classe` e un insieme di `missioni` completate.

# Codice
```javascript
class Gilda {}
```

# Fase 1
`iscrivi(nome, classe)` aggiunge un avventuriero e restituisce `true`; se il nome esiste già restituisce `false`. Il getter `membri` restituisce il numero di iscritti. I dati vanno tenuti in un campo **privato** `#avventurieri` (una `Map`).

# Test 1
```javascript
const g1 = new Gilda();
eq("iscrivi", g1.iscrivi("Ada", "maga"), true);
eq("doppione", g1.iscrivi("Ada", "ladra"), false);
g1.iscrivi("Bob", "guerriero");
eq("membri", g1.membri, 2);
check("dati privati", !Object.keys(g1).includes("avventurieri"), "i dati devono stare in un campo privato #avventurieri");
```

# Fase 2
`completa(nome, missione)` aggiunge la missione all'insieme dell'avventuriero (le missioni ripetute contano una volta) e restituisce quante missioni diverse ha completato; per un nome sconosciuto restituisce `-1`. `perClasse(classe)` restituisce i nomi di quella classe in ordine alfabetico.

# Test 2
```javascript
const g2 = new Gilda();
g2.iscrivi("Ada", "maga");
g2.iscrivi("Cid", "maga");
g2.iscrivi("Bob", "guerriero");
eq("prima missione", g2.completa("Ada", "drago"), 1);
eq("missione ripetuta", g2.completa("Ada", "drago"), 1);
eq("seconda missione", g2.completa("Ada", "slime"), 2);
eq("sconosciuto", g2.completa("Zed", "x"), -1);
eq("per classe", g2.perClasse("maga"), ["Ada", "Cid"]);
```

# Fase 3
`esporta()` restituisce un JSON con un array di oggetti `{ nome, classe, missioni }` (missioni in ordine alfabetico), ordinato per numero di missioni decrescente e poi per nome. Il metodo statico `Gilda.importa(json)` crea una nuova gilda da quel JSON.

# Test 3
```javascript
const g3 = new Gilda();
g3.iscrivi("Bob", "guerriero");
g3.iscrivi("Ada", "maga");
g3.completa("Ada", "slime");
g3.completa("Ada", "drago");
const json = g3.esporta();
eq("esporta", JSON.parse(json), [
  { nome: "Ada", classe: "maga", missioni: ["drago", "slime"] },
  { nome: "Bob", classe: "guerriero", missioni: [] },
]);
const copia = Gilda.importa(json);
eq("importa: membri", copia.membri, 2);
eq("importa: missioni", copia.completa("Ada", "golem"), 3);
```

# Suggerimenti
1. `#avventurieri = new Map();` e in `iscrivi` controlla `this.#avventurieri.has(nome)`; salva `{ classe, missioni: new Set() }`.
2. In `completa` aggiungi al Set e restituisci `.size`; per `perClasse` scorri `[...this.#avventurieri]` con `filter`, `map` e `sort`.
3. In `esporta` costruisci gli oggetti con `[...missioni].sort()`, ordina con `(a, b) => b.missioni.length - a.missioni.length || a.nome.localeCompare(b.nome)`. In `importa` crea `new Gilda()` e richiama `iscrivi` e `completa`.

# Soluzione
```javascript
class Gilda {
  #avventurieri = new Map();

  iscrivi(nome, classe) {
    if (this.#avventurieri.has(nome)) return false;
    this.#avventurieri.set(nome, { classe, missioni: new Set() });
    return true;
  }

  get membri() {
    return this.#avventurieri.size;
  }

  completa(nome, missione) {
    const a = this.#avventurieri.get(nome);
    if (!a) return -1;
    a.missioni.add(missione);
    return a.missioni.size;
  }

  perClasse(classe) {
    return [...this.#avventurieri]
      .filter(([, a]) => a.classe === classe)
      .map(([nome]) => nome)
      .sort();
  }

  esporta() {
    const lista = [...this.#avventurieri].map(([nome, a]) => ({ nome, classe: a.classe, missioni: [...a.missioni].sort() }));
    lista.sort((x, y) => y.missioni.length - x.missioni.length || x.nome.localeCompare(y.nome));
    return JSON.stringify(lista);
  }

  static importa(json) {
    const g = new Gilda();
    for (const { nome, classe, missioni } of JSON.parse(json)) {
      g.iscrivi(nome, classe);
      for (const m of missioni) g.completa(nome, m);
    }
    return g;
  }
}
```
