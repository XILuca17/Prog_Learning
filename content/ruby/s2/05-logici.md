---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
`&&` (e), `||` (o), `!` (non). Ruby ha anche `unless` ("se non") e le condizioni **in fondo alla riga**:

```ruby
puts "Attento" if vita < 10
puts "Tutto ok" unless vita < 10
```

# Esempio
```ruby
pioggia = false
puts "Esco" unless pioggia
puts "Ombrello!" if pioggia || false
```

# Esercizio
Completa `puo_entrare(eta, biglietto)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```ruby
def puo_entrare(eta, biglietto)
  # scrivi qui
end
```

# Test
```ruby
eq("ragazzo con biglietto", puo_entrare(14, true), true)
eq("ragazzo senza", puo_entrare(14, false), false)
eq("bambino", puo_entrare(8, true), false)
eq("anziano", puo_entrare(70, false), true)
```

# Suggerimenti
1. Due casi uniti da `||`.
2. L'espressione stessa è il valore restituito.

# Soluzione
```ruby
def puo_entrare(eta, biglietto)
  (eta >= 12 && biglietto) || eta >= 65
end
```
