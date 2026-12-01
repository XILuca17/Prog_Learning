---
title: Ereditarietà e super
type: predict
xp: 30
---

# Spiegazione
Una classe eredita da un'altra con `<`:

```ruby
class Animale
  def initialize(nome)
    @nome = nome
  end
  def verso = "..."
  def presentati = "#{@nome} fa #{verso}"
end

class Gatto < Animale
  def verso = "miao"
end
```

- `super` chiama lo stesso metodo della classe genitore (senza parentesi passa gli stessi argomenti, `super()` non ne passa nessuno)
- `self.class` è la classe dell'oggetto, `Gatto.superclass` il genitore, `Gatto.ancestors` l'intera catena
- `obj.is_a?(Animale)` è vero anche per le sottoclassi

# Esempio
```ruby
class Leone < Gatto
  def verso = super.upcase + "!"
end
puts Leone.new("Re").presentati   # Re fa MIAO!
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```ruby
class Personaggio
  attr_reader :nome, :vita

  def initialize(nome, vita = 10)
    @nome = nome
    @vita = vita
  end

  def attacco = 2

  def to_s = "#{self.class.name.downcase} #{nome} (#{vita}) attacca #{attacco}"
end

class Mago < Personaggio
  def initialize(nome)
    super(nome, 6)
  end

  def attacco = super * 4
end

class Arcimago < Mago
  def attacco = super + 1
end

puts Personaggio.new("Bob")
puts Mago.new("Ada")
puts Arcimago.new("Zed")
puts Arcimago.ancestors.take(3).join(" < ")
```

# Suggerimenti
1. `Mago` passa 6 come vita al genitore e moltiplica l'attacco del genitore per 4.
2. `Arcimago` aggiunge 1 all'attacco del `Mago` (8 + 1).
3. `ancestors` parte dalla classe stessa e risale verso i genitori.

# Soluzione
```
personaggio Bob (10) attacca 2
mago Ada (6) attacca 8
arcimago Zed (6) attacca 9
Arcimago < Mago < Personaggio
```
