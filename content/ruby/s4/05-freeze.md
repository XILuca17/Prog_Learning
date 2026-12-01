---
title: freeze, dup e oggetti
type: order
xp: 30
---

# Spiegazione
In Ruby le variabili contengono **riferimenti** agli oggetti: due variabili possono puntare allo stesso oggetto!

```ruby
a = [1, 2]
b = a           # stesso array
b << 3
p a             # [1, 2, 3]  sorpresa!
c = a.dup       # copia (superficiale)
```

- `freeze` rende un oggetto immodificabile (`FrozenError` se ci provi); `frozen?` lo controlla
- `dup` crea una copia non congelata; `clone` copia anche lo stato "frozen"
- `object_id` identifica un oggetto; `equal?` confronta l'identità, `==` il contenuto
- le costanti (`MAIUSCOLE`) andrebbero congelate per non essere modificate per errore

# Esempio
```ruby
COLORI = %w[rosso verde].freeze
# COLORI << "blu"   → FrozenError
```

# Esercizio
Riordina le righe di `aggiungi_tappa(itinerario, tappa)`: deve restituire un **nuovo** itinerario congelato con la tappa in fondo, senza modificare quello ricevuto (che potrebbe essere congelato).

# Codice
```ruby
def aggiungi_tappa(itinerario, tappa)
  nuovo = itinerario.dup
  nuovo << tappa
  nuovo.freeze
end
```

# Test
```ruby
viaggio = ["Roma", "Firenze"].freeze
dopo = aggiungi_tappa(viaggio, "Bologna")
eq("nuovo itinerario", dopo, ["Roma", "Firenze", "Bologna"])
eq("originale intatto", viaggio, ["Roma", "Firenze"])
eq("congelato", dopo.frozen?, true)
check("oggetti diversi", !dopo.equal?(viaggio))
```

# Suggerimenti
1. Prima si crea la copia con `dup` (l'originale congelato non si può modificare).
2. Poi si aggiunge la tappa e infine si congela e si restituisce.

# Soluzione
```ruby
def aggiungi_tappa(itinerario, tappa)
  nuovo = itinerario.dup
  nuovo << tappa
  nuovo.freeze
end
```
