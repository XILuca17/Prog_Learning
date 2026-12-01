---
title: Accessori e metodi speciali
type: code
xp: 30
---

# Spiegazione
In Ruby le variabili d'istanza (`@nome`) sono sempre private: si espongono con:

- `attr_reader :nome` → crea il metodo per leggere
- `attr_writer :nome` → crea il metodo per scrivere (`obj.nome = x`)
- `attr_accessor :nome` → entrambi

Alcuni metodi hanno un ruolo speciale:

- `to_s` → usato da `puts` e dall'interpolazione
- `inspect` → usato da `p`
- `==` → confronto di uguaglianza
- `<=>` → confronto per l'ordinamento
- i metodi che finiscono con `?` restituiscono vero/falso, quelli con `!` modificano l'oggetto

# Esempio
```ruby
class Moneta
  attr_reader :valore
  def initialize(valore) = @valore = valore
  def to_s = "#{valore} €"
  def ==(altra) = altra.is_a?(Moneta) && valore == altra.valore
end
puts Moneta.new(2)              # 2 €
p Moneta.new(1) == Moneta.new(1)  # true
```

# Esercizio
Scrivi la classe `Frazione`:

- `Frazione.new(num, den)` salva la frazione **ridotta ai minimi termini** (usa `gcd`); `num` e `den` si leggono da fuori
- `to_s` → `"3/4"`
- `==` → vero se le frazioni sono uguali
- `+(altra)` → la somma, come nuova `Frazione`
- `intera?` → vero se il denominatore è 1

# Codice
```ruby
class Frazione
end
```

# Test
```ruby
eq("riduce", Frazione.new(6, 8).to_s, "3/4")
eq("interpolazione", "#{Frazione.new(2, 4)}", "1/2")
check("uguaglianza", Frazione.new(1, 2) == Frazione.new(3, 6))
eq("somma", (Frazione.new(1, 2) + Frazione.new(1, 3)).to_s, "5/6")
eq("intera", (Frazione.new(1, 2) + Frazione.new(1, 2)).intera?, true)
eq("lettura", [Frazione.new(9, 3).num, Frazione.new(9, 3).den], [3, 1])
```

# Suggerimenti
1. Nel costruttore: `g = num.gcd(den)`, poi `@num = num / g` e `@den = den / g`.
2. `attr_reader :num, :den` e `def to_s = "#{num}/#{den}"`.
3. La somma: `Frazione.new(num * altra.den + altra.num * den, den * altra.den)`.

# Soluzione
```ruby
class Frazione
  attr_reader :num, :den

  def initialize(num, den)
    g = num.gcd(den)
    @num = num / g
    @den = den / g
  end

  def to_s
    "#{num}/#{den}"
  end

  def ==(altra)
    altra.is_a?(Frazione) && num == altra.num && den == altra.den
  end

  def +(altra)
    Frazione.new(num * altra.den + altra.num * den, den * altra.den)
  end

  def intera?
    den == 1
  end
end
```
