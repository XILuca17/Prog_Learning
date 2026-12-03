---
title: "Ereditarietà e super"
type: code
xp: 25
---

# Spiegazione
Con `<` una classe eredita da un'altra. `super` chiama il metodo della classe madre:

```ruby
class Animale
  def verso = "..."
end
class Gatto < Animale
  def verso = "miao"
end

class Mago < Eroe
  def initialize(nome)
    super(nome)       # come un Eroe
    @mana = 50
  end
end
```

# Esempio
```ruby
class A
  def saluta
    "ciao"
  end
end

class B < A
  def saluta
    super + "!"
  end
end
puts B.new.saluta
```

# Esercizio
Data la classe `Eroe` (già scritta), crea `Mago < Eroe` che con `super` riusa `initialize` e aggiunge `@mana = 50`, più `attr_reader :mana` e il metodo `incanta(costo)` che toglie mana e restituisce il mana rimasto.

# Codice
```ruby
class Eroe
  attr_reader :nome, :vita

  def initialize(nome)
    @nome = nome
    @vita = 100
  end
end

# scrivi qui la classe Mago
```

# Test
```ruby
m = Mago.new("Merlo")
eq("nome ereditato", m.nome, "Merlo")
eq("vita ereditata", m.vita, 100)
eq("incantesimo", m.incanta(20), 30)
check("è un Eroe", m.is_a?(Eroe))
```

# Suggerimenti
1. `class Mago < Eroe`
2. In `initialize`: `super(nome)` e poi `@mana = 50`.

# Soluzione
```ruby
class Eroe
  attr_reader :nome, :vita

  def initialize(nome)
    @nome = nome
    @vita = 100
  end
end

class Mago < Eroe
  attr_reader :mana

  def initialize(nome)
    super(nome)
    @mana = 50
  end

  def incanta(costo)
    @mana -= costo
  end
end
```
