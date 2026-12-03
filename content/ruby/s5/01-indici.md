---
title: "Lettere e posizioni"
type: code
xp: 25
---

# Spiegazione
```ruby
parola = "pixel"
parola[0]       # "p"
parola[-1]      # "l" (l'ultimo)
parola[1..3]    # "ixe"
parola.length   # 5
```

# Esempio
```ruby
nome = "Ada"
puts nome[1], nome.length
```

# Esercizio
Definisci `codice(nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("Leonardo", codice("Leonardo"), "Leodo")
eq("Pixel", codice("Pixel"), "Pixel")
```

# Suggerimenti
1. Le prime 3: `nome[0, 3]` (da 0, lunghe 3).
2. Le ultime 2: `nome[-2..]`.

# Soluzione
```ruby
def codice(nome)
  nome[0, 3] + nome[-2..]
end
```
