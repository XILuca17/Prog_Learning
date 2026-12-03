---
title: "Oggetti congelati: freeze"
type: code
xp: 25
---

# Spiegazione
`freeze` **congela** un oggetto: non si può più modificare (darebbe `FrozenError`). Utile per le costanti. Per "cambiarlo" si crea una copia: `dup` dà una copia non congelata.

```ruby
COLORI = %w[rosso verde].freeze
COLORI << "blu"    # FrozenError!
```

# Esempio
```ruby
nome = "ada".freeze
puts nome.frozen?
puts nome.upcase
```

# Esercizio
Definisci `con_aggiunta(lista, x)`: restituisce una **nuova** lista con `x` in fondo, funzionante anche se `lista` è congelata (non modificarla).

# Codice
```ruby
def con_aggiunta(lista, x)
  # scrivi qui
end
```

# Test
```ruby
base = %w[a b].freeze
eq("nuova", con_aggiunta(base, "c"), %w[a b c])
eq("originale", base, %w[a b])
```

# Suggerimenti
1. `lista + [x]` crea un nuovo array.
2. Oppure `lista.dup << x`.

# Soluzione
```ruby
def con_aggiunta(lista, x)
  lista + [x]
end
```
