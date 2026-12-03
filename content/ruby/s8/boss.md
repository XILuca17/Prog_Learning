---
title: "Boss: il fabbro dei blocchi"
type: boss
xp: 120
---

# Spiegazione
Il fabbro forgia metodi che accettano blocchi.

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
Scrivi `conta_se(lista)`: quanti elementi rendono vero il blocco.

# Test 1
```ruby
eq("pari", conta_se([1, 2, 3, 4]) { |x| x.even? }, 2)
```

# Suggerimenti 1
1. Un contatore e `yield(x)`.
2. Oppure `lista.count { |x| yield x }`.

# Fase 2
Scrivi `componi(f, g)`: restituisce una lambda che applica prima `f` e poi `g`.

# Test 2
```ruby
piu1 = ->(x) { x + 1 }
per10 = ->(x) { x * 10 }
eq("componi", componi(piu1, per10).call(2), 30)
```

# Suggerimenti 2
1. `->(x) { g.call(f.call(x)) }`
2. Oppure `f >> g`.

# Fase 3
Scrivi `raggruppa_somma(coppie)`: riceve `[nome, punti]` e restituisce l'hash nome → somma dei punti, con `each_with_object(Hash.new(0))`.

# Test 3
```ruby
eq("somme", raggruppa_somma([["a", 2], ["b", 1], ["a", 5]]), { "a" => 7, "b" => 1 })
```

# Suggerimenti 3
1. `each_with_object(Hash.new(0)) { |(n, p), h| h[n] += p }`
2. Le coppie si spacchettano con le parentesi.

# Suggerimenti
1. Un contatore e `yield(x)`.
2. Oppure `lista.count { |x| yield x }`.

# Soluzione
```ruby
def conta_se(lista)
  lista.count { |x| yield x }
end

def componi(f, g)
  ->(x) { g.call(f.call(x)) }
end

def raggruppa_somma(coppie)
  coppie.each_with_object(Hash.new(0)) { |(n, p), h| h[n] += p }
end
```
