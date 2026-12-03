---
title: "Classi al volo: Struct"
type: code
xp: 25
---

# Spiegazione
`Struct.new` crea in una riga una classe con attributi, `initialize`, confronto `==` e `to_s`:

```ruby
Punto = Struct.new(:x, :y)
p1 = Punto.new(1, 2)
p1.x                    # 1
Punto.new(1, 2) == p1   # true
```

Si possono aggiungere metodi in un blocco: `Struct.new(:x, :y) do ... end`.

# Esempio
```ruby
Gemma = Struct.new(:colore, :valore)
g = Gemma.new("rubino", 50)
puts g.colore
```

# Esercizio
Crea `Oggetto = Struct.new(:nome, :prezzo, :quantita)` con il metodo `totale` (prezzo × quantità).

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("totale", Oggetto.new("pozione", 5, 3).totale, 15)
check("uguaglianza", Oggetto.new("a", 1, 1) == Oggetto.new("a", 1, 1), "due Struct con gli stessi valori sono uguali")
```

# Suggerimenti
1. `Struct.new(:nome, :prezzo, :quantita) do ... end`
2. Dentro, `def totale = prezzo * quantita`.

# Soluzione
```ruby
Oggetto = Struct.new(:nome, :prezzo, :quantita) do
  def totale
    prezzo * quantita
  end
end
```
