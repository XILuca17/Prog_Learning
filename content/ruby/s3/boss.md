---
title: "Boss: il gioco di carte"
type: boss
xp: 140
---

# Spiegazione
Il Baro delle Taverne ti sfida a carte, ma vuole un mazzo programmato in Ruby. Userai **Data, Comparable, Enumerable, metodi di classe e moduli**.

# Esempio
```ruby
Carta = Data.define(:valore, :seme)
```

# Esercizio
Costruisci carte confrontabili, un mazzo enumerabile e una funzione che valuta una mano.

# Codice
```ruby
SEMI = %w[cuori quadri fiori picche].freeze

class Carta
end

class Mazzo
end

def valuta(mano)
end
```

# Fase 1
`Carta.new(valore, seme)` (valore da 1 a 13) è confrontabile con `<=>` in base al **valore** (`include Comparable`), ha `to_s` (es. `"Q♠"`: 1 = A, 11 = J, 12 = Q, 13 = K, altri numeri così come sono; simboli ♥ ♦ ♣ ♠ nell'ordine dei `SEMI`) e due carte sono `==` se hanno valore e seme uguali.

# Test 1
```ruby
eq("to_s figura", Carta.new(12, "picche").to_s, "Q♠")
eq("to_s numero", Carta.new(7, "cuori").to_s, "7♥")
check("confronto", Carta.new(13, "fiori") > Carta.new(1, "cuori"))
check("uguaglianza", Carta.new(5, "quadri") == Carta.new(5, "quadri") && Carta.new(5, "quadri") != Carta.new(5, "fiori"))
```

# Fase 2
`Mazzo.completo` (metodo di classe) crea un mazzo con le 52 carte, ordinate per seme (nell'ordine di `SEMI`) e poi per valore. Il mazzo include `Enumerable` (con `each`) e ha `pesca(n)`, che toglie e restituisce le prime `n` carte.

# Test 2
```ruby
m = Mazzo.completo
eq("52 carte", m.count, 52)
eq("prima carta", m.first.to_s, "A♥")
eq("picche", m.select { |c| c.seme == "picche" }.size, 13)
mano = m.pesca(3)
eq("pescate", mano.map(&:to_s), ["A♥", "2♥", "3♥"])
eq("rimaste", m.count, 49)
```

# Fase 3
`valuta(mano)` restituisce il punteggio di una mano di carte: `"colore"` se sono tutte dello stesso seme, `"scala"` se i valori ordinati sono consecutivi, `"coppia"` se almeno due hanno lo stesso valore, altrimenti `"carta alta: X"` con la carta più alta (`to_s`). Controlla nell'ordine colore, scala, coppia.

# Test 3
```ruby
c = ->(v, s) { Carta.new(v, s) }
eq("colore", valuta([c.(2, "cuori"), c.(9, "cuori"), c.(5, "cuori")]), "colore")
eq("scala", valuta([c.(5, "fiori"), c.(3, "cuori"), c.(4, "picche")]), "scala")
eq("coppia", valuta([c.(8, "fiori"), c.(8, "cuori"), c.(2, "picche")]), "coppia")
eq("carta alta", valuta([c.(2, "fiori"), c.(13, "cuori"), c.(9, "picche")]), "carta alta: K♥")
```

# Suggerimenti
1. `Carta`: `include Comparable`, `attr_reader :valore, :seme`, `def <=>(o) = valore <=> o.valore` e un `==` che confronta anche il seme. Per i nomi usa un hash `{ 1 => "A", 11 => "J", 12 => "Q", 13 => "K" }` e `%w[♥ ♦ ♣ ♠][SEMI.index(seme)]`.
2. `def self.completo = new(SEMI.flat_map { |s| (1..13).map { |v| Carta.new(v, s) } })` e `pesca(n) = @carte.shift(n)`.
3. In `valuta`: `mano.map(&:seme).uniq.size == 1`, valori ordinati confrontati con `each_cons(2).all? { |a, b| b == a + 1 }`, `valori.uniq.size < valori.size` per la coppia e `mano.max` per la carta alta.

# Soluzione
```ruby
SEMI = %w[cuori quadri fiori picche].freeze

class Carta
  include Comparable
  attr_reader :valore, :seme

  NOMI = { 1 => "A", 11 => "J", 12 => "Q", 13 => "K" }.freeze
  SIMBOLI = %w[♥ ♦ ♣ ♠].freeze

  def initialize(valore, seme)
    @valore = valore
    @seme = seme
  end

  def <=>(altra)
    valore <=> altra.valore
  end

  def ==(altra)
    altra.is_a?(Carta) && valore == altra.valore && seme == altra.seme
  end

  def to_s
    "#{NOMI.fetch(valore, valore.to_s)}#{SIMBOLI[SEMI.index(seme)]}"
  end
end

class Mazzo
  include Enumerable

  def self.completo
    new(SEMI.flat_map { |s| (1..13).map { |v| Carta.new(v, s) } })
  end

  def initialize(carte)
    @carte = carte
  end

  def each(&blocco)
    @carte.each(&blocco)
  end

  def pesca(n)
    @carte.shift(n)
  end
end

def valuta(mano)
  valori = mano.map(&:valore).sort
  return "colore" if mano.map(&:seme).uniq.size == 1
  return "scala" if valori.each_cons(2).all? { |a, b| b == a + 1 }
  return "coppia" if valori.uniq.size < valori.size
  "carta alta: #{mano.max}"
end
```
