---
title: "Descrivere un oggetto: to_s"
type: code
xp: 25
---

# Spiegazione
`to_s` dice come trasformare l'oggetto in testo: lo usano `puts` e l'interpolazione.

```ruby
class Carta
  def initialize(v, s)
    @v, @s = v, s
  end
  def to_s
    "#{@v} di #{@s}"
  end
end
puts Carta.new(7, "cuori")
```

# Esempio
```ruby
class Oro
  def initialize(n)
    @n = n
  end

  def to_s
    "#{@n} oro"
  end
end
puts "Hai #{Oro.new(5)}"
```

# Esercizio
Crea la classe `Mostro` con nome e livello, e `to_s` che restituisce ad esempio `Slime (lv 3)`.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("to_s", Mostro.new("Slime", 3).to_s, "Slime (lv 3)")
eq("interpolazione", "#{Mostro.new("Topo", 1)}", "Topo (lv 1)")
```

# Suggerimenti
1. `def to_s` restituisce una stringa.
2. Usa `#{@nome}` e `#{@livello}`.

# Soluzione
```ruby
class Mostro
  def initialize(nome, livello)
    @nome = nome
    @livello = livello
  end

  def to_s
    "#{@nome} (lv #{@livello})"
  end
end
```
