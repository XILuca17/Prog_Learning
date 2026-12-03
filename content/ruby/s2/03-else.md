---
title: "Altrimenti: else"
type: code
xp: 25
---

# Spiegazione
`else` dice cosa fare se la condizione è falsa. In Ruby un metodo restituisce l'**ultimo valore** calcolato, quindi spesso non serve `return`:

```ruby
def parita(n)
  if n % 2 == 0
    "pari"
  else
    "dispari"
  end
end
```

(I metodi `def` li vedrai bene più avanti.)

# Esempio
```ruby
eta = 15
if eta >= 18
  puts "maggiorenne"
else
  puts "minorenne"
end
```

# Esercizio
Completa `segno(n)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.

# Codice
```ruby
def segno(n)
  # scrivi qui
end
```

# Test
```ruby
eq("5", segno(5), "positivo")
eq("-2", segno(-2), "non positivo")
eq("0", segno(0), "non positivo")
```

# Suggerimenti
1. La condizione è `n > 0`.
2. Le due stringhe nei due rami, senza `return`.

# Soluzione
```ruby
def segno(n)
  if n > 0
    "positivo"
  else
    "non positivo"
  end
end
```
