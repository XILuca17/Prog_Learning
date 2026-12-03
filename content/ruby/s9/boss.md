---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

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
Crea `Combattente` con `attr_reader :nome, :forza`, `attr_accessor :vita`, `initialize(nome, vita, forza)`, `vivo?`, `subisci(d)` (vita minima 0) e `colpisci(altro)`.

# Test 1
```ruby
a = Combattente.new("A", 30, 10)
b = Combattente.new("B", 15, 4)
a.colpisci(b)
eq("colpo", b.vita, 5)
a.colpisci(b)
eq("minimo 0", b.vita, 0)
eq("sconfitto", b.vivo?, false)
```

# Suggerimenti 1
1. `altro.subisci(forza)`
2. `@vita = [@vita - d, 0].max`

# Fase 2
Crea `Golem < Combattente` che subisce metà dei danni (divisione intera) usando `super`, e aggiungi a `Combattente` il `to_s` `"A: 30 PV"`.

# Test 2
```ruby
g = Golem.new("G", 40, 3)
Combattente.new("X", 10, 10).colpisci(g)
eq("metà danno", g.vita, 35)
eq("to_s", Combattente.new("A", 30, 1).to_s, "A: 30 PV")
```

# Suggerimenti 2
1. Nel Golem: `def subisci(d) = super(d / 2)`.
2. `def to_s = "#{nome}: #{vita} PV"`

# Fase 3
Scrivi `duello(a, b)`: colpiscono a turno (prima `a`) finché uno cade; restituisce il nome del vincitore.

# Test 3
```ruby
eq("duello", duello(Combattente.new("Ada", 20, 8), Combattente.new("Bob", 30, 5)), "Ada")
```

# Suggerimenti 3
1. `while a.vivo? && b.vivo?`
2. Controlla `b.vivo?` prima che risponda.

# Suggerimenti
1. `altro.subisci(forza)`
2. `@vita = [@vita - d, 0].max`

# Soluzione
```ruby
class Combattente
  attr_reader :nome, :forza
  attr_accessor :vita

  def initialize(nome, vita, forza)
    @nome = nome
    @vita = vita
    @forza = forza
  end

  def vivo?
    vita > 0
  end

  def subisci(d)
    @vita = [@vita - d, 0].max
  end

  def colpisci(altro)
    altro.subisci(forza)
  end

  def to_s
    "#{nome}: #{vita} PV"
  end
end

class Golem < Combattente
  def subisci(d)
    super(d / 2)
  end
end

def duello(a, b)
  while a.vivo? && b.vivo?
    a.colpisci(b)
    b.colpisci(a) if b.vivo?
  end
  a.vivo? ? a.nome : b.nome
end
```
