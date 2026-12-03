---
title: "Cicli annidati"
type: code
xp: 25
---

# Spiegazione
Per ogni giro del ciclo esterno, quello interno fa tutti i suoi giri. Per aggiungere a un array: `lista << valore`.

```ruby
(1..2).each do |r|
  (1..3).each do |c|
    puts "#{r},#{c}"
  end
end
```

# Esempio
```ruby
(1..2).each { |i| (1..2).each { |j| print i * j, " " } }
puts
```

# Esercizio
Completa `tabellina(n)`: un array con i prodotti `i * j` per i e j da 1 a n (prima quelli con i = 1…).

# Codice
```ruby
def tabellina(n)
  # scrivi qui
end
```

# Test
```ruby
eq("n = 2", tabellina(2), [1, 2, 2, 4])
eq("n = 3", tabellina(3).size, 9)
```

# Suggerimenti
1. Parti da `risultati = []`.
2. Due `each` annidati con `risultati << i * j`.

# Soluzione
```ruby
def tabellina(n)
  risultati = []
  (1..n).each do |i|
    (1..n).each do |j|
      risultati << i * j
    end
  end
  risultati
end
```
