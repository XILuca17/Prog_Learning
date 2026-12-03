---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
Scrivi `acronimo(frase)`: le iniziali maiuscole delle parole.

# Test 1
```ruby
eq("PNG", acronimo("portable network graphics"), "PNG")
eq("spazi", acronimo("  ciao  mondo "), "CM")
```

# Suggerimenti 1
1. `frase.split` e la prima lettera di ognuna.
2. Unisci e poi `upcase`.

# Fase 2
Scrivi `palindroma?(s)`: vera se, senza spazi e in minuscolo, si legge uguale al contrario (`reverse`).

# Test 2
```ruby
eq("anna", palindroma?("Anna"), true)
eq("frase", palindroma?("I topi non avevano nipoti"), true)
eq("no", palindroma?("pixel"), false)
```

# Suggerimenti 2
1. `p = s.delete(" ").downcase`
2. `p == p.reverse`

# Fase 3
Scrivi `parola_piu_lunga(frase)` (a parità, la prima).

# Test 3
```ruby
eq("lunga", parola_piu_lunga("il drago dormiva sereno"), "dormiva")
eq("parità", parola_piu_lunga("re su"), "re")
```

# Suggerimenti 3
1. Scorri le parole tenendo la migliore.
2. Aggiorna solo se strettamente più lunga.

# Suggerimenti
1. `frase.split` e la prima lettera di ognuna.
2. Unisci e poi `upcase`.

# Soluzione
```ruby
def acronimo(frase)
  r = ""
  frase.split.each { |p| r += p[0] }
  r.upcase
end

def palindroma?(s)
  p = s.delete(" ").downcase
  p == p.reverse
end

def parola_piu_lunga(frase)
  migliore = ""
  frase.split.each { |p| migliore = p if p.length > migliore.length }
  migliore
end
```
