---
title: "Boss: il Re Spettro dei rubini"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di Ruby usa ogni strumento.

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
Crea `IncantesimoNonValido < StandardError` e `leggi_potenza(testo)`: `Integer(testo)`, ma se non è un numero lancia `IncantesimoNonValido`.

# Test 1
```ruby
eq("numero", leggi_potenza("7"), 7)
ok = begin
  leggi_potenza("forte")
  false
rescue IncantesimoNonValido
  true
end
check("non numero", ok, "deve lanciare IncantesimoNonValido")
```

# Suggerimenti 1
1. `rescue ArgumentError` e poi `raise IncantesimoNonValido`.
2. Il metodo può avere `rescue` senza `begin`.

# Fase 2
Crea `Incantesimo = Struct.new(:nome, :potenza)` con il metodo `valido?` (potenza tra 1 e 10, usa `between?`).

# Test 2
```ruby
eq("valido", Incantesimo.new("fuoco", 5).valido?, true)
eq("troppo", Incantesimo.new("x", 11).valido?, false)
```

# Suggerimenti 2
1. `potenza.between?(1, 10)`
2. Il metodo nel blocco dello Struct.

# Fase 3
Scrivi `grimorio(righe)`: riceve righe `"nome:potenza"` e restituisce gli Incantesimi validi, saltando le righe con potenza non numerica.

# Test 3
```ruby
g = grimorio(["fuoco:3", "ghiaccio:x", "tuono:12", "luce:10"])
eq("nomi", g.map(&:nome), %w[fuoco luce])
```

# Suggerimenti 3
1. `nome, pot = riga.split(":")`
2. Un `begin/rescue IncantesimoNonValido` per riga, oppure `filter_map`.

# Suggerimenti
1. `rescue ArgumentError` e poi `raise IncantesimoNonValido`.
2. Il metodo può avere `rescue` senza `begin`.

# Soluzione
```ruby
class IncantesimoNonValido < StandardError; end

def leggi_potenza(testo)
  Integer(testo)
rescue ArgumentError
  raise IncantesimoNonValido, "non è un numero"
end

Incantesimo = Struct.new(:nome, :potenza) do
  def valido?
    potenza.between?(1, 10)
  end
end

def grimorio(righe)
  righe.filter_map do |riga|
    nome, pot = riga.split(":")
    begin
      inc = Incantesimo.new(nome, leggi_potenza(pot))
      inc if inc.valido?
    rescue IncantesimoNonValido
      nil
    end
  end
end
```
