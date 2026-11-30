---
title: Array, hash e blocchi
type: fill
xp: 25
---

# Spiegazione
Gli **array** sono liste: `[1, 2, 3]`. Gli **hash** associano chiavi a valori: `{ "spada" => 30 }` oppure con i **simboli** `{ spada: 30 }`.

I **blocchi** sono pezzi di codice passati ai metodi, tra `{ }` o `do … end`:

```ruby
[1, 2, 3].each { |n| puts n }
quadrati = [1, 2, 3].map { |n| n * n }     # [1, 4, 9]
pari = (1..10).select { |n| n.even? }      # [2, 4, 6, 8, 10]
somma = [1, 2, 3].sum                      # 6
```

La variabile tra le sbarre `|n|` riceve un elemento alla volta.

# Esempio
```ruby
prezzi = { pane: 2, latte: 1 }
prezzi.each { |cosa, euro| puts "#{cosa}: #{euro}" }
```

# Esercizio
Completa il metodo `forti(eroi, minimo)`: riceve un hash `nome => forza` e restituisce l'**array dei nomi** con forza **almeno** `minimo`, ordinati alfabeticamente.

# Codice
```ruby
def forti(eroi, minimo)
  eroi.___ { |nome, forza| forza ___ minimo }.___.sort
end

p forti({ "Ada" => 9, "Bob" => 3, "Cid" => 7 }, 5)
```

# Test
```ruby
eq("almeno 5", forti({ "Ada" => 9, "Bob" => 3, "Cid" => 7 }, 5), ["Ada", "Cid"])
eq("ordine alfabetico", forti({ "Zed" => 8, "Ann" => 8 }, 8), ["Ann", "Zed"])
eq("nessuno", forti({ "Bob" => 1 }, 5), [])
```

# Suggerimenti
1. Per tenere solo alcune coppie dell'hash si usa `select`.
2. "Almeno" si scrive `>=`.
3. `select` su un hash restituisce un hash: per avere solo i nomi usa il metodo `keys`.

# Soluzione
```ruby
def forti(eroi, minimo)
  eroi.select { |nome, forza| forza >= minimo }.keys.sort
end

p forti({ "Ada" => 9, "Bob" => 3, "Cid" => 7 }, 5)
```
