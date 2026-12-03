---
title: "Accessori: attr_reader e attr_accessor"
type: code
xp: 25
---

# Spiegazione
Scrivere metodi solo per leggere le `@variabili` è noioso: Ruby li crea per te.

- `attr_reader :nome` → si può leggere `oggetto.nome`
- `attr_accessor :vita` → si può leggere e anche scrivere `oggetto.vita = 5`

```ruby
class Eroe
  attr_reader :nome
  attr_accessor :vita
  def initialize(nome)
    @nome = nome
    @vita = 100
  end
end
```

# Esempio
```ruby
class Moneta
  attr_reader :valore
  def initialize(v)
    @valore = v
  end
end
puts Moneta.new(5).valore
```

# Esercizio
Crea la classe `Eroe` con `attr_reader :nome`, `attr_accessor :vita` (parte da 100) e il metodo `colpito(danno)` che toglie vita (minimo 0) e restituisce la vita rimasta.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
e = Eroe.new("Ada")
eq("colpo", e.colpito(30), 70)
eq("minimo 0", e.colpito(500), 0)
e.vita = 10
eq("scrivibile", e.vita, 10)
check("nome non scrivibile", !e.respond_to?(:nome=), "nome deve essere solo attr_reader")
```

# Suggerimenti
1. `[@vita - danno, 0].max` non scende sotto zero.
2. L'assegnazione è anche il valore restituito.

# Soluzione
```ruby
class Eroe
  attr_reader :nome
  attr_accessor :vita

  def initialize(nome)
    @nome = nome
    @vita = 100
  end

  def colpito(danno)
    @vita = [@vita - danno, 0].max
  end
end
```
