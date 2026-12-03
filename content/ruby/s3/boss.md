---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

# Esempio
```ruby
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```ruby
# scrivi qui
```

# Fase 1
Scrivi `pari_fino(n)`: l'array dei pari da 2 a n.

# Test 1
```ruby
eq("fino a 10", pari_fino(10), [2, 4, 6, 8, 10])
eq("fino a 1", pari_fino(1), [])
```

# Suggerimenti 1
1. `2.step(n, 2)` e `<<`.
2. Oppure `(2..n).step(2).to_a`.

# Fase 2
Scrivi `scale(piani)`: quante scale servono se ognuna sale 3 piani. Usa un `while`.

# Test 2
```ruby
eq("10 piani", scale(10), 4)
eq("9 piani", scale(9), 3)
eq("0", scale(0), 0)
```

# Suggerimenti 2
1. `saliti = 0`, `n = 0`.
2. `while saliti < piani`

# Fase 3
Scrivi `quadrato(n)`: una stringa di n righe con n `#`, separate da `"\n"`.

# Test 3
```ruby
eq("2", quadrato(2), "##\n##")
eq("3", quadrato(3).count("#"), 9)
```

# Suggerimenti 3
1. Raccogli le righe in un array.
2. `righe.join("\n")`

# Suggerimenti
1. `2.step(n, 2)` e `<<`.
2. Oppure `(2..n).step(2).to_a`.

# Soluzione
```ruby
def pari_fino(n)
  r = []
  2.step(n, 2) { |i| r << i }
  r
end

def scale(piani)
  saliti = 0
  n = 0
  while saliti < piani
    saliti += 3
    n += 1
  end
  n
end

def quadrato(n)
  righe = []
  n.times { righe << "#" * n }
  righe.join("\n")
end
```
