---
title: "Aggiungere e togliere"
type: code
xp: 25
---

# Spiegazione
- `a << x` o `a.push(x)`: aggiunge in fondo
- `a.pop`: toglie l'ultimo
- `a.shift`: toglie il primo
- `a.delete(x)`: toglie tutti gli `x`

# Esempio
```ruby
p = [1, 2]
p << 3
puts p.pop, p.size
```

# Esercizio
Definisci `turno(coda, nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce (la coda viene modificata).

# Codice
```ruby
def turno(coda, nuovo)
  # scrivi qui
end
```

# Test
```ruby
c = ["Ada", "Bob"]
eq("esce il primo", turno(c, "Cid"), "Ada")
eq("coda aggiornata", c, ["Bob", "Cid"])
```

# Suggerimenti
1. `coda << nuovo`
2. L'ultima riga `coda.shift` è il valore restituito.

# Soluzione
```ruby
def turno(coda, nuovo)
  coda << nuovo
  coda.shift
end
```
