---
title: "Uscire o saltare: break e next"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo (e può restituire un valore: `break n`)
- `next` passa al giro successivo

# Esempio
```ruby
(1..10).each do |n|
  break if n == 5
  next if n.even?
  puts n
end
```

# Esercizio
Completa `primo_multiplo(numeri, k)`: il primo numero multiplo di k, oppure `nil`. Usa `each` e fermati appena lo trovi.

# Codice
```ruby
def primo_multiplo(numeri, k)
  # scrivi qui
end
```

# Test
```ruby
eq("multiplo di 7", primo_multiplo([3, 14, 21], 7), 14)
eq("nessuno", primo_multiplo([1, 2, 4], 3), nil)
```

# Suggerimenti
1. Salva il numero e poi `break`.
2. Alla fine restituisci `trovato`.

# Soluzione
```ruby
def primo_multiplo(numeri, k)
  trovato = nil
  numeri.each do |n|
    if n % k == 0
      trovato = n
      break
    end
  end
  trovato
end
```
