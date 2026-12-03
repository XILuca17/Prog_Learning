---
title: "Intervalli ed each"
type: code
xp: 25
---

# Spiegazione
Un **intervallo** `1..5` va da 1 a 5 compreso; `1...5` esclude il 5. Con `each` si scorre:

```ruby
(1..3).each do |n|
  puts n * 10
end
```

# Esempio
```ruby
(1..4).each { |n| puts "*" * n }
```

# Esercizio
Completa `somma_fino(n)`: la somma da 1 a n con un intervallo, `each` e un accumulatore.

# Codice
```ruby
def somma_fino(n)
  # scrivi qui
end
```

# Test
```ruby
eq("fino a 4", somma_fino(4), 10)
eq("fino a 100", somma_fino(100), 5050)
eq("fino a 0", somma_fino(0), 0)
```

# Suggerimenti
1. Parti da `totale = 0`.
2. Alla fine scrivi `totale` da solo: è il valore restituito.

# Soluzione
```ruby
def somma_fino(n)
  totale = 0
  (1..n).each do |i|
    totale += i
  end
  totale
end
```
