---
title: Moduli e mixin
type: fill
xp: 30
---

# Spiegazione
Un **modulo** raggruppa metodi da "mescolare" (*mixin*) in più classi con `include`. Ruby ne offre di potentissimi:

- `include Comparable` + il metodo `<=>` → ottieni gratis `<`, `>`, `==`, `between?`, `clamp`
- `include Enumerable` + il metodo `each` → ottieni gratis `map`, `select`, `sort`, `min`, `sum`, `include?`…

```ruby
class Versione
  include Comparable
  attr_reader :numeri
  def initialize(s) = @numeri = s.split(".").map(&:to_i)
  def <=>(altra) = numeri <=> altra.numeri
end
Versione.new("1.10") > Versione.new("1.9")   # true
```

I moduli servono anche come **spazi dei nomi**: `module Gioco; class Mappa; end; end` → `Gioco::Mappa`.

# Esempio
```ruby
module Saluta
  def saluta = "Ciao da #{self.class}"
end
class Robot; include Saluta; end
```

# Esercizio
Completa la classe `Squadra`: deve essere enumerabile (sui suoi eroi) e le squadre devono essere confrontabili in base alla somma della forza degli eroi.

# Codice
```ruby
Eroe = Struct.new(:nome, :forza)

class Squadra
  include ___
  include Comparable

  def initialize(*eroi)
    @eroi = eroi
  end

  def ___(&blocco)
    @eroi.each(&blocco)
  end

  def forza
    sum(&:forza)
  end

  def ___(altra)
    forza <=> altra.forza
  end
end
```

# Test
```ruby
a = Squadra.new(Eroe.new("Ada", 9), Eroe.new("Bob", 3))
b = Squadra.new(Eroe.new("Cid", 7), Eroe.new("Dea", 4))
eq("forza", a.forza, 12)
eq("nomi", a.map(&:nome), ["Ada", "Bob"])
eq("più forte", a.max_by(&:forza).nome, "Ada")
check("confronto", a > b)
eq("massimo", [a, b].max.forza, 12)
```

# Suggerimenti
1. Il modulo che regala `map`, `sum`, `max_by` è `Enumerable`.
2. `Enumerable` ha bisogno che la classe definisca `each`.
3. `Comparable` ha bisogno del metodo "astronave" `<=>`.

# Soluzione
```ruby
Eroe = Struct.new(:nome, :forza)

class Squadra
  include Enumerable
  include Comparable

  def initialize(*eroi)
    @eroi = eroi
  end

  def each(&blocco)
    @eroi.each(&blocco)
  end

  def forza
    sum(&:forza)
  end

  def <=>(altra)
    forza <=> altra.forza
  end
end
```
