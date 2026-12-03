---
title: "Boss: il bibliotecario oscuro"
type: boss
xp: 120
---

# Spiegazione
Il bibliotecario archivia tutto in hash.

# Esempio
```ruby
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```ruby
# scrivi qui
```

# Fase 1
Scrivi `inventario(oggetti)`: un hash oggetto → quantità.

# Test 1
```ruby
eq("inventario", inventario(%w[spada pozione pozione]), { "spada" => 1, "pozione" => 2 })
```

# Suggerimenti 1
1. `oggetti.tally`
2. Oppure con `Hash.new(0)`.

# Fase 2
Scrivi `piu_frequente(oggetti)`: il più presente (a parità, il primo in ordine alfabetico).

# Test 2
```ruby
eq("frequente", piu_frequente(%w[b a b a c]), "a")
```

# Suggerimenti 2
1. Ordina le coppie per `[-quantità, nome]`.
2. `inventario(oggetti).min_by { |nome, n| [-n, nome] }.first`

# Fase 3
Scrivi `mancanti(richiesti, posseduti)`: gli oggetti richiesti che non possiedi, in ordine alfabetico e senza doppioni (`-` tra array toglie gli elementi).

# Test 3
```ruby
eq("mancanti", mancanti(%w[mappa corda torcia mappa], ["corda"]), %w[mappa torcia])
```

# Suggerimenti 3
1. `(richiesti - posseduti)`
2. Poi `.uniq.sort`.

# Suggerimenti
1. `oggetti.tally`
2. Oppure con `Hash.new(0)`.

# Soluzione
```ruby
def inventario(oggetti)
  oggetti.tally
end

def piu_frequente(oggetti)
  inventario(oggetti).min_by { |nome, n| [-n, nome] }.first
end

def mancanti(richiesti, posseduti)
  (richiesti - posseduti).uniq.sort
end
```
