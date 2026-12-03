---
title: "Uscire prima: return"
type: code
xp: 25
---

# Spiegazione
`return` esce subito dal metodo. È utile per gestire i casi particolari all'inizio (*guard clause*):

```ruby
def inverso(x)
  return nil if x == 0
  1.0 / x
end
```

# Esempio
```ruby
def iniziale(nome)
  return "?" if nome.empty?
  nome[0]
end
puts iniziale("Ada")
```

# Esercizio
Definisci `sconto(prezzo, eta)`: se l'età è sotto i 12 restituisci subito 0 (gratis), altrimenti il prezzo pieno; se l'età è almeno 65, metà prezzo.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("bambino", sconto(10, 8), 0)
eq("adulto", sconto(10, 30), 10)
eq("anziano", sconto(10, 70), 5)
```

# Suggerimenti
1. `return 0 if eta < 12`
2. L'ultima riga è il prezzo pieno.

# Soluzione
```ruby
def sconto(prezzo, eta)
  return 0 if eta < 12
  return prezzo / 2.0 if eta >= 65
  prezzo
end
```
