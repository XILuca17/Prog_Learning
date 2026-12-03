---
title: "Chiavi che mancano: fetch e default"
type: code
xp: 25
---

# Spiegazione
Leggere una chiave che manca dà `nil`. Per un valore di riserva:

```ruby
prezzi = { spada: 50 }
prezzi.fetch(:arco, 0)     # 0
prezzi.key?(:spada)        # true
```

# Esempio
```ruby
p = { mela: 1 }
puts p.fetch(:pera, "non disponibile")
```

# Esercizio
Definisci `prezzo(listino, oggetto)`: il prezzo, oppure `-1` se l'oggetto manca.

# Codice
```ruby
def prezzo(listino, oggetto)
  # scrivi qui
end
```

# Test
```ruby
eq("presente", prezzo({ spada: 50 }, :spada), 50)
eq("assente", prezzo({ spada: 50 }, :arco), -1)
```

# Suggerimenti
1. `listino.fetch(oggetto, -1)`
2. Il secondo argomento è il valore di riserva.

# Soluzione
```ruby
def prezzo(listino, oggetto)
  listino.fetch(oggetto, -1)
end
```
