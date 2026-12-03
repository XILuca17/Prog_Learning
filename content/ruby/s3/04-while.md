---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
`while condizione ... end` ripete finché la condizione è vera (`until` è il contrario: finché è falsa):

```ruby
vite = 3
while vite > 0
  vite -= 1
end
```

# Esempio
```ruby
n = 1
while n < 100
  n *= 2
end
puts n
```

# Esercizio
Completa `anni_per_raddoppio(soldi)`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?

# Codice
```ruby
def anni_per_raddoppio(soldi)
  # scrivi qui
end
```

# Test
```ruby
eq("da 100", anni_per_raddoppio(100), 8)
eq("da 1", anni_per_raddoppio(1), 8)
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. In Ruby non esiste `++`: usa `anni += 1`.

# Soluzione
```ruby
def anni_per_raddoppio(soldi)
  obiettivo = soldi * 2
  anni = 0
  while soldi < obiettivo
    soldi *= 1.1
    anni += 1
  end
  anni
end
```
