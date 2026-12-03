---
title: "Metodi con ? e !"
type: code
xp: 25
---

# Spiegazione
Convenzioni dei nomi in Ruby:

- `?` alla fine: il metodo risponde **sì/no** (`vuoto?`, `even?`, `include?`)
- `!` alla fine: versione "pericolosa", di solito **modifica** l'oggetto stesso (`upcase!`, `sort!`)

```ruby
4.even?             # true
s = "ciao"
s.upcase!           # ora s è "CIAO"
```

# Esempio
```ruby
puts 7.odd?
nomi = ["b", "a"]
nomi.sort!
p nomi
```

# Esercizio
Definisci `bisestile?(anno)`: divisibile per 4 ma non per 100, oppure divisibile per 400.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("2024", bisestile?(2024), true)
eq("1900", bisestile?(1900), false)
eq("2000", bisestile?(2000), true)
eq("2023", bisestile?(2023), false)
```

# Suggerimenti
1. Il `?` fa parte del nome: `def bisestile?(anno)`.
2. `(anno % 4 == 0 && anno % 100 != 0) || anno % 400 == 0`

# Soluzione
```ruby
def bisestile?(anno)
  (anno % 4 == 0 && anno % 100 != 0) || anno % 400 == 0
end
```
