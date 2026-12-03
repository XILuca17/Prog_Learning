---
title: "Moduli e mixin"
type: code
xp: 25
---

# Spiegazione
Un **modulo** raccoglie metodi da "mescolare" in più classi con `include` (*mixin*). Un modulo famoso è `Comparable`: se definisci `<=>`, ottieni gratis `<`, `>`, `between?`, `clamp`…

```ruby
module Volante
  def vola = "#{nome} vola!"
end
class Drago
  include Volante
  attr_reader :nome
  def initialize(n) = @nome = n
end
```

# Esempio
```ruby
module Saluto
  def ciao
    "ciao da #{self.class}"
  end
end

class Gatto
  include Saluto
end
puts Gatto.new.ciao
```

# Esercizio
Crea la classe `Gemma` con `attr_reader :valore` e `include Comparable`, definendo `<=>(altra)` in base al valore.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
a = Gemma.new(5)
b = Gemma.new(9)
check("minore", a < b, "Gemma.new(5) < Gemma.new(9)")
eq("massima", [a, b, Gemma.new(1)].max.valore, 9)
check("comparable", Gemma.include?(Comparable), "serve include Comparable")
```

# Suggerimenti
1. `include Comparable` dentro la classe.
2. `def <=>(altra) = valore <=> altra.valore`

# Soluzione
```ruby
class Gemma
  include Comparable
  attr_reader :valore

  def initialize(valore)
    @valore = valore
  end

  def <=>(altra)
    valore <=> altra.valore
  end
end
```
