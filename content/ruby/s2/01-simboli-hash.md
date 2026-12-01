---
title: Simboli e hash
type: predict
xp: 25
---

# Spiegazione
Un **simbolo** (`:nome`) è un'etichetta immutabile e unica: perfetta come chiave degli hash.

```ruby
eroe = { nome: "Ada", livello: 3 }     # equivale a { :nome => "Ada", :livello => 3 }
eroe[:nome]                             # "Ada"
eroe.fetch(:arma, "nessuna")            # valore predefinito se manca
eroe.key?(:livello)                     # true
```

Metodi utili degli hash: `each`, `map`, `select`, `reject`, `min_by`, `max_by`, `sort_by`, `sum`, `count`, `to_a`, `merge`, `transform_values`, `group_by`, `tally` (conta le occorrenze).

# Esempio
```ruby
p %w[a b a c a].tally          # {"a"=>3, "b"=>1, "c"=>1}
p({ a: 1 }.merge({ b: 2 }))    # {a: 1, b: 2}
```

# Esercizio
Prevedi esattamente cosa stampa il programma (in Ruby 3.4 `p` mostra gli hash con chiavi simbolo come `{a: 1}`).

# Codice
```ruby
prezzi = { spada: 30, scudo: 20, pozione: 5 }
puts prezzi[:scudo] + prezzi.fetch(:elmo, 0)
puts prezzi.select { |_, v| v >= 20 }.keys.join(",")
puts prezzi.max_by { |_, v| v }.first
p prezzi.transform_values { |v| v * 2 }.slice(:pozione)
puts %w[mela pera mela kiwi mela].tally["mela"]
```

# Suggerimenti
1. `fetch(:elmo, 0)` restituisce 0 perché la chiave manca.
2. `max_by` restituisce la coppia `[chiave, valore]`; `.first` prende la chiave (un simbolo, stampato senza i due punti da `puts`).
3. `slice(:pozione)` tiene solo quella chiave, con il valore raddoppiato.

# Soluzione
```
20
spada,scudo
spada
{pozione: 10}
3
```
