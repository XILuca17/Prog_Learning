---
title: "Blocchi in una variabile: lambda"
type: code
xp: 25
---

# Spiegazione
Una **lambda** è un blocco salvato in una variabile, da chiamare quando vuoi con `.call` o `.()`:

```ruby
doppio = ->(n) { n * 2 }
doppio.call(5)    # 10
doppio.(5)        # 10
[1, 2].map(&doppio)   # [2, 4]
```

# Esempio
```ruby
quadrato = ->(x) { x * x }
puts quadrato.call(9)
```

# Esercizio
Definisci `moltiplicatore(k)` che **restituisce** una lambda che moltiplica per k.

# Codice
```ruby
def moltiplicatore(k)
  # scrivi qui
end
```

# Test
```ruby
triplo = moltiplicatore(3)
eq("triplo", triplo.call(5), 15)
eq("con map", [1, 2].map(&moltiplicatore(2)), [2, 4])
```

# Suggerimenti
1. `->(x) { x * k }`
2. La lambda "ricorda" k.

# Soluzione
```ruby
def moltiplicatore(k)
  ->(x) { x * k }
end
```
