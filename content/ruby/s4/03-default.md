---
title: "Valori predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un valore predefinito:

```ruby
def saluta(nome, saluto = "Ciao")
  "#{saluto} #{nome}"
end
saluta("Ada")          # "Ciao Ada"
saluta("Ada", "Ehi")   # "Ehi Ada"
```

# Esempio
```ruby
def potenza(b, e = 2)
  b ** e
end
puts potenza(3), potenza(2, 5)
```

# Esercizio
Definisci `prezzo_finale(prezzo, sconto = 0)` (sconto in percentuale).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("senza sconto", prezzo_finale(50), 50)
eq("20%", prezzo_finale(50, 20), 40)
```

# Suggerimenti
1. `sconto = 0` tra i parametri.
2. Dividi per `100.0`.

# Soluzione
```ruby
def prezzo_finale(prezzo, sconto = 0)
  prezzo * (100 - sconto) / 100.0
end
```
