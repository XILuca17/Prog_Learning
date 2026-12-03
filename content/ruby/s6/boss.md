---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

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
Scrivi `aggiungi_unico(lista, oggetto)`: aggiunge l'oggetto solo se non c'è già e restituisce la lista.

# Test 1
```ruby
eq("aggiunto", aggiungi_unico(["a"], "b"), ["a", "b"])
eq("doppione", aggiungi_unico(["a"], "a"), ["a"])
```

# Suggerimenti 1
1. `lista << oggetto unless lista.include?(oggetto)`
2. Poi restituisci `lista`.

# Fase 2
Scrivi `nomi_costosi(oggetti, soglia)`: riceve array `[nome, prezzo]` e restituisce i nomi con prezzo almeno uguale alla soglia, in ordine alfabetico.

# Test 2
```ruby
eq("costosi", nomi_costosi([["spada", 50], ["arco", 70], ["mela", 1]], 50), ["arco", "spada"])
```

# Suggerimenti 2
1. `select { |nome, prezzo| prezzo >= soglia }` (le coppie si "spacchettano")
2. Poi `map(&:first).sort`.

# Fase 3
Scrivi `piu_caro(oggetti)`: il nome dell'oggetto con il prezzo più alto (`max_by`).

# Test 3
```ruby
eq("più caro", piu_caro([["spada", 50], ["arco", 70]]), "arco")
```

# Suggerimenti 3
1. `oggetti.max_by { |_, prezzo| prezzo }`
2. Poi `.first` per il nome.

# Suggerimenti
1. `lista << oggetto unless lista.include?(oggetto)`
2. Poi restituisci `lista`.

# Soluzione
```ruby
def aggiungi_unico(lista, oggetto)
  lista << oggetto unless lista.include?(oggetto)
  lista
end

def nomi_costosi(oggetti, soglia)
  oggetti.select { |_, prezzo| prezzo >= soglia }.map(&:first).sort
end

def piu_caro(oggetti)
  oggetti.max_by { |_, prezzo| prezzo }.first
end
```
