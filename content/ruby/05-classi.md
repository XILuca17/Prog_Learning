---
title: Classi
type: order
xp: 30
---

# Spiegazione
Una classe Ruby:

```ruby
class Pozione
  attr_reader :nome          # crea il metodo nome per leggere @nome
  def initialize(nome, forza)
    @nome = nome             # le variabili con @ appartengono all'oggetto
    @forza = forza
  end
  def bevi
    "Hai bevuto #{@nome}: +#{@forza} vita"
  end
end

pozione = Pozione.new("Elisir", 5)
puts pozione.bevi
```

- `initialize` viene chiamato da `.new`
- `attr_reader`, `attr_writer`, `attr_accessor` creano metodi per leggere/scrivere

# Esempio
```ruby
class Gatto
  def initialize(nome) = @nome = nome
  def to_s = "Gatto #{@nome}"
end
puts Gatto.new("Pixel")
```

# Esercizio
Riordina le righe per creare la classe `Termometro`: parte da una temperatura data, ha `scalda(gradi)` che la aumenta e `fahrenheit` che la converte (C × 9 / 5 + 32).

# Codice
```ruby
class Termometro
  attr_reader :celsius
  def initialize(celsius)
    @celsius = celsius
  end
  def scalda(gradi)
    @celsius += gradi
  end
  def fahrenheit
    @celsius * 9 / 5.0 + 32
  end
end
```

# Test
```ruby
t = Termometro.new(20)
eq("temperatura iniziale", t.celsius, 20)
t.scalda(5)
eq("dopo scalda", t.celsius, 25)
eq("in fahrenheit", t.fahrenheit, 77.0)
```

# Suggerimenti
1. Si comincia con `class Termometro` e si finisce con l'`end` senza rientro.
2. `attr_reader` va subito dopo la dichiarazione della classe.
3. Ogni `def` ha il suo corpo e il suo `end`, con lo stesso rientro del `def`.

# Soluzione
```ruby
class Termometro
  attr_reader :celsius
  def initialize(celsius)
    @celsius = celsius
  end
  def scalda(gradi)
    @celsius += gradi
  end
  def fahrenheit
    @celsius * 9 / 5.0 + 32
  end
end
```
