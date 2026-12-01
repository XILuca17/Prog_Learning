---
title: Struct e Data
type: bug
xp: 30
---

# Spiegazione
Per classi che contengono solo dati, Ruby offre delle scorciatoie:

```ruby
Punto = Struct.new(:x, :y) do
  def distanza = Math.sqrt(x**2 + y**2)
end
p = Punto.new(3, 4)
p.x = 10            # gli Struct sono modificabili
p.to_a              # [10, 4]

Coord = Data.define(:lat, :lon)      # Ruby 3.2+: immutabile
c = Coord.new(lat: 45.4, lon: 9.2)
c2 = c.with(lon: 10.0)               # copia con un campo cambiato
```

Struct e Data generano automaticamente costruttore, lettori, `==`, `to_s`, `to_h`.

# Esempio
```ruby
Colore = Data.define(:r, :g, :b)
puts Colore.new(r: 1, g: 2, b: 3) == Colore.new(r: 1, g: 2, b: 3)   # true
```

# Esercizio
Il tipo immutabile `Carta` (con `valore` e `seme`) deve avere il metodo `nome` (es. `"7 di cuori"`) e un metodo `alza(n)` che restituisce una **nuova** carta con il valore aumentato. Correggi i bug.

# Codice
```ruby
Carta = Data.define(:valore, :seme) do
  def nome
    "#{valore} di #{seme}"
  end

  def alza(n)
    self.valore += n
    self
  end
end
```

# Test
```ruby
c = Carta.new(valore: 7, seme: "cuori")
eq("nome", c.nome, "7 di cuori")
d = c.alza(2)
eq("nuova carta", d.nome, "9 di cuori")
eq("originale intatta", c.valore, 7)
check("uguaglianza", Carta.new(valore: 1, seme: "fiori") == Carta.new(valore: 1, seme: "fiori"))
```

# Suggerimenti
1. Un oggetto `Data` è immutabile: non ha il metodo `valore=`.
2. Per ottenere una copia con un campo diverso si usa `with(valore: valore + n)`.

# Soluzione
```ruby
Carta = Data.define(:valore, :seme) do
  def nome
    "#{valore} di #{seme}"
  end

  def alza(n)
    with(valore: valore + n)
  end
end
```
