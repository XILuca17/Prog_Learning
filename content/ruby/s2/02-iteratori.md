---
title: Iteratori e range
type: code
xp: 25
---

# Spiegazione
In Ruby non si scrivono quasi mai i cicli `for`: si usano **iteratori** con i blocchi.

```ruby
5.times { |i| print i }                    # 01234
1.upto(3) { |i| print i }                  # 123
(1..10).step(3) { |i| print i }            # 14710
%w[a b c].each_with_index { |x, i| ... }   # elemento e posizione
[1, 2, 3, 4].each_slice(2).to_a            # [[1, 2], [3, 4]]
[1, 2, 3].each_cons(2).to_a                # [[1, 2], [2, 3]]
(1..4).reduce(:*)                          # 24  (reduce = inject)
```

I **range** `1..5` (5 incluso) e `1...5` (5 escluso) funzionano anche con le lettere: `("a".."e").to_a`.

# Esempio
```ruby
somma = (1..100).select(&:even?).sum   # &:even? = { |n| n.even? }
puts somma                              # 2550
```

# Esercizio
Scrivi:

1. `fattoriale(n)` usando un range e `reduce` (fattoriale di 0 = 1)
2. `a_coppie(lista)` → array di coppie consecutive, ad esempio `[1, 2, 3]` → `[[1, 2], [2, 3]]`
3. `numerati(lista)` → array di stringhe come `"1. mela"`

# Codice
```ruby
def fattoriale(n)
end

def a_coppie(lista)
end

def numerati(lista)
end
```

# Test
```ruby
eq("5!", fattoriale(5), 120)
eq("0!", fattoriale(0), 1)
eq("coppie", a_coppie([1, 2, 3]), [[1, 2], [2, 3]])
eq("coppie corte", a_coppie([1]), [])
eq("numerati", numerati(%w[mela pera]), ["1. mela", "2. pera"])
```

# Suggerimenti
1. `(1..n).reduce(1, :*)`: il valore iniziale 1 gestisce anche n = 0.
2. `lista.each_cons(2).to_a`
3. `lista.each_with_index.map { |x, i| "#{i + 1}. #{x}" }`

# Soluzione
```ruby
def fattoriale(n)
  (1..n).reduce(1, :*)
end

def a_coppie(lista)
  lista.each_cons(2).to_a
end

def numerati(lista)
  lista.each_with_index.map { |x, i| "#{i + 1}. #{x}" }
end
```
