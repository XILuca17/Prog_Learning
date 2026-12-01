---
title: "Boss finale: il DSL della taverna"
type: boss
xp: 200
---

# Spiegazione
L'ultimo guardiano del mondo Ruby è il **Mago dei Linguaggi**. Ruby è famoso per i **DSL**: piccoli linguaggi su misura, come quelli di Rails o RSpec. Ne costruirai uno per descrivere il menu di una taverna, usando **blocchi, instance_eval, metaprogrammazione, eccezioni e Enumerable**.

# Esempio
```ruby
class Config
  def self.crea(&blocco) = new.tap { |c| c.instance_eval(&blocco) }
  def nome(n) = @nome = n
end
Config.crea { nome "Taverna" }
```

# Esercizio
Il DSL deve permettere di scrivere:

```ruby
menu = Menu.crea do
  nome "Il Drago Ubriaco"
  piatto "zuppa", 6, :primo
  piatto "arrosto", 14, :secondo
  piatto "torta", 5, :dolce
end
```

# Codice
```ruby
class PiattoNonValido < StandardError; end

class Menu
end
```

# Fase 1
`Menu.crea(&blocco)` crea un menu ed esegue il blocco **dentro** di esso (`instance_eval`). I metodi `nome(testo)` e `piatto(nome, prezzo, portata)` registrano i dati; i lettori `titolo` e `piatti` (array di hash `{ nome:, prezzo:, portata: }`) li restituiscono.

# Test 1
```ruby
m = Menu.crea do
  nome "Il Drago Ubriaco"
  piatto "zuppa", 6, :primo
  piatto "arrosto", 14, :secondo
end
eq("titolo", m.titolo, "Il Drago Ubriaco")
eq("piatti", m.piatti, [{ nome: "zuppa", prezzo: 6, portata: :primo }, { nome: "arrosto", prezzo: 14, portata: :secondo }])
```

# Fase 2
Validazione: `piatto` solleva `PiattoNonValido` se il prezzo non è un numero positivo o se la portata non è una di `:primo`, `:secondo`, `:dolce`. Il menu include `Enumerable` sui piatti (con `each`).

# Test 2
```ruby
errori = 0
begin; Menu.crea { piatto "aria", 0, :primo }; rescue PiattoNonValido; errori += 1; end
begin; Menu.crea { piatto "boh", 3, :spuntino }; rescue PiattoNonValido; errori += 1; end
eq("due errori", errori, 2)
m = Menu.crea do
  piatto "zuppa", 6, :primo
  piatto "torta", 5, :dolce
end
eq("enumerable", m.map { |p| p[:nome] }, ["zuppa", "torta"])
eq("min_by", m.min_by { |p| p[:prezzo] }[:nome], "torta")
```

# Fase 3
Metodi dinamici: per ogni portata il menu risponde a `primi`, `secondi`, `dolci` (i nomi dei piatti di quella portata) e a `costo_menu_completo`, la somma del piatto **più economico** di ogni portata presente. Crea i tre metodi con `define_method`.

# Test 3
```ruby
m = Menu.crea do
  piatto "zuppa", 6, :primo
  piatto "pasta", 8, :primo
  piatto "arrosto", 14, :secondo
  piatto "torta", 5, :dolce
end
eq("primi", m.primi, ["zuppa", "pasta"])
eq("dolci", m.dolci, ["torta"])
eq("costo minimo", m.costo_menu_completo, 6 + 14 + 5)
check("risponde a secondi", m.respond_to?(:secondi))
```

# Suggerimenti
1. `def self.crea(&blocco) = new.tap { |m| m.instance_eval(&blocco) }`; nel costruttore `@piatti = []`; `def nome(t) = @titolo = t`.
2. In `piatto` controlla `prezzo.is_a?(Numeric) && prezzo > 0` e `PORTATE.include?(portata)`, altrimenti `raise PiattoNonValido, "..."`; aggiungi `include Enumerable` e `def each(&b) = @piatti.each(&b)`.
3. `{ primi: :primo, secondi: :secondo, dolci: :dolce }.each { |metodo, portata| define_method(metodo) { select { |p| p[:portata] == portata }.map { |p| p[:nome] } } }` dentro la classe; per il costo usa `group_by { |p| p[:portata] }` e la somma dei minimi.

# Soluzione
```ruby
class PiattoNonValido < StandardError; end

class Menu
  include Enumerable
  PORTATE = %i[primo secondo dolce].freeze

  attr_reader :titolo, :piatti

  def self.crea(&blocco)
    new.tap { |m| m.instance_eval(&blocco) }
  end

  def initialize
    @piatti = []
  end

  def nome(testo)
    @titolo = testo
  end

  def piatto(nome, prezzo, portata)
    raise PiattoNonValido, "prezzo non valido per #{nome}" unless prezzo.is_a?(Numeric) && prezzo > 0
    raise PiattoNonValido, "portata sconosciuta: #{portata}" unless PORTATE.include?(portata)
    @piatti << { nome: nome, prezzo: prezzo, portata: portata }
  end

  def each(&blocco)
    @piatti.each(&blocco)
  end

  { primi: :primo, secondi: :secondo, dolci: :dolce }.each do |metodo, portata|
    define_method(metodo) { select { |p| p[:portata] == portata }.map { |p| p[:nome] } }
  end

  def costo_menu_completo
    group_by { |p| p[:portata] }.sum { |_, lista| lista.map { |p| p[:prezzo] }.min }
  end
end
```
