---
title: "Una classe e i suoi oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo per creare oggetti con `.new`. `initialize` prepara ogni oggetto; le variabili con `@` (**variabili d'istanza**) appartengono all'oggetto.

```ruby
class Eroe
  def initialize(nome)
    @nome = nome
    @vita = 100
  end
end
ada = Eroe.new("Ada")
```

# Esempio
```ruby
class Punto
  def initialize(x, y)
    @x = x
    @y = y
  end

  def somma
    @x + @y
  end
end
puts Punto.new(3, 4).somma
```

# Esercizio
Crea la classe `Pozione` con `initialize(nome, potenza)` che salva i valori, `@usata = false`, e i metodi `nome`, `potenza` e `usata?` che li restituiscono.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
p1 = Pozione.new("cura", 20)
eq("nome", p1.nome, "cura")
eq("potenza", p1.potenza, 20)
eq("non usata", p1.usata?, false)
```

# Suggerimenti
1. In `initialize` salva con `@nome = nome`.
2. Ogni metodo restituisce la sua variabile `@`.

# Soluzione
```ruby
class Pozione
  def initialize(nome, potenza)
    @nome = nome
    @potenza = potenza
    @usata = false
  end

  def nome
    @nome
  end

  def potenza
    @potenza
  end

  def usata?
    @usata
  end
end
```
