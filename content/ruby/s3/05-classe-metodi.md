---
title: Metodi di classe e visibilità
type: order
xp: 30
---

# Spiegazione
I **metodi di classe** si definiscono con `self.` e si chiamano sulla classe:

```ruby
class Utente
  @@creati = 0                     # variabile di classe (condivisa)

  def self.crea(nome)              # metodo di classe
    @@creati += 1
    new(nome)
  end

  def self.creati = @@creati

  def initialize(nome) = @nome = nome

  private                          # tutto ciò che segue è privato

  def segreto = "solo per me"
end
```

- `private`: chiamabile solo dall'interno, senza ricevitore esplicito
- `protected`: chiamabile anche da altri oggetti della stessa classe (utile nei confronti)
- `public` è il valore predefinito

# Esempio
```ruby
class Conto
  def initialize(s) = @saldo = s
  def piu_ricco_di?(altro) = saldo > altro.saldo
  protected
  def saldo = @saldo
end
```

# Esercizio
Riordina le righe della classe `Generatore`: il metodo di classe `prossimo_id` restituisce 1, 2, 3… (contatore condiviso), e il metodo privato `formatta` è usato dal metodo pubblico `codice`.

# Codice
```ruby
class Generatore
  @@ultimo = 0
  def self.prossimo_id
    @@ultimo += 1
  end
  def codice(prefisso)
    formatta(prefisso, Generatore.prossimo_id)
  end
  private
  def formatta(prefisso, n)
    "#{prefisso}-#{n.to_s.rjust(3, "0")}"
  end
end
```

# Test
```ruby
g = Generatore.new
eq("primo codice", g.codice("PX"), "PX-001")
eq("secondo codice", g.codice("PX"), "PX-002")
privato = begin
  g.formatta("A", 1)
  false
rescue NoMethodError
  true
end
check("formatta è privato", privato)
```

# Suggerimenti
1. La variabile di classe viene subito dopo la dichiarazione della classe.
2. Il metodo di classe e il metodo pubblico `codice` vengono **prima** della parola `private`.
3. Dopo `private` c'è il metodo `formatta`, poi l'`end` della classe.

# Soluzione
```ruby
class Generatore
  @@ultimo = 0
  def self.prossimo_id
    @@ultimo += 1
  end
  def codice(prefisso)
    formatta(prefisso, Generatore.prossimo_id)
  end
  private
  def formatta(prefisso, n)
    "#{prefisso}-#{n.to_s.rjust(3, "0")}"
  end
end
```
