---
title: "Blocco facoltativo: block_given?"
type: code
xp: 25
---

# Spiegazione
`block_given?` dice se chi chiama ha passato un blocco: così il blocco diventa facoltativo.

```ruby
def formatta(x)
  block_given? ? yield(x) : x.to_s
end
```

# Esempio
```ruby
def prova
  block_given? ? "con blocco" : "senza"
end
puts prova, prova {}
```

# Esercizio
Definisci `trasforma(lista)`: se c'è un blocco lo applica a ogni elemento, altrimenti restituisce una copia della lista.

# Codice
```ruby
def trasforma(lista)
  # scrivi qui
end
```

# Test
```ruby
eq("con blocco", trasforma([1, 2]) { |x| x * 10 }, [10, 20])
eq("senza blocco", trasforma([1, 2]), [1, 2])
```

# Suggerimenti
1. `return lista.dup unless block_given?`
2. Poi `lista.map { |x| yield x }`.

# Soluzione
```ruby
def trasforma(lista)
  return lista.dup unless block_given?
  lista.map { |x| yield x }
end
```
