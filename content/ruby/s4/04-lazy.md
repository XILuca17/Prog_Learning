---
title: Enumeratori pigri
type: bug
xp: 30
---

# Spiegazione
Un **enumeratore pigro** (`lazy`) calcola gli elementi solo quando servono: così si possono usare sequenze **infinite**.

```ruby
(1..Float::INFINITY).lazy
  .map { |n| n * n }
  .select(&:even?)
  .first(3)              # [4, 16, 36]
```

Senza `lazy`, `map` proverebbe a calcolare tutti gli infiniti elementi e il programma non finirebbe mai.

Si possono anche creare enumeratori personalizzati:

```ruby
fib = Enumerator.new do |y|
  a, b = 0, 1
  loop { y << a; a, b = b, a + b }
end
fib.take(5)   # [0, 1, 1, 2, 3]
```

# Esempio
```ruby
p (1..Float::INFINITY).lazy.select { |n| n % 7 == 0 }.first(2)   # [7, 14]
```

# Esercizio
- `primi_quadrati_dispari(n)` deve restituire i primi `n` quadrati dispari (1, 9, 25…)
- `potenze_di_due` deve restituire un enumeratore infinito: 1, 2, 4, 8…

Il primo metodo non termina mai e il secondo è sbagliato: correggili.

# Codice
```ruby
def primi_quadrati_dispari(n)
  (1..Float::INFINITY).map { |x| x * x }.select(&:odd?).first(n)
end

def potenze_di_due
  Enumerator.new do |y|
    p = 1
    loop do
      y << p
      p += 2
    end
  end
end
```

# Test
```ruby
eq("quadrati dispari", primi_quadrati_dispari(4), [1, 9, 25, 49])
eq("potenze", potenze_di_due.take(6), [1, 2, 4, 8, 16, 32])
eq("con lazy", potenze_di_due.lazy.select { |x| x > 100 }.first, 128)
```

# Suggerimenti
1. Su un range infinito serve `.lazy` prima di `map`.
2. Le potenze di due si ottengono **raddoppiando**: `p *= 2`.

# Soluzione
```ruby
def primi_quadrati_dispari(n)
  (1..Float::INFINITY).lazy.map { |x| x * x }.select(&:odd?).first(n)
end

def potenze_di_due
  Enumerator.new do |y|
    p = 1
    loop do
      y << p
      p *= 2
    end
  end
end
```
