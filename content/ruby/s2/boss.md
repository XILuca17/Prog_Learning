---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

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
Scrivi `pedaggio(eta)` con `case` e intervalli: 0 sotto i 10 anni, 5 dai 10 ai 64, 2 dai 65 in su.

# Test 1
```ruby
eq("bambino", pedaggio(6), 0)
eq("adulto", pedaggio(30), 5)
eq("10 anni", pedaggio(10), 5)
eq("anziano", pedaggio(70), 2)
```

# Suggerimenti 1
1. `when 0..9 then 0`
2. `when 10..64 then 5`, `else 2`.

# Fase 2
Scrivi `puo_passare?(eta, monete)`: vero se le monete bastano. (In Ruby i metodi che rispondono sì/no finiscono con `?`.)

# Test 2
```ruby
eq("bastano", puo_passare?(30, 5), true)
eq("non bastano", puo_passare?(30, 4), false)
```

# Suggerimenti 2
1. `monete >= pedaggio(eta)`
2. Il `?` fa parte del nome.

# Fase 3
Scrivi `messaggio(eta, monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```ruby
eq("passa", messaggio(30, 9), "Passa pure")
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete")
```

# Suggerimenti 3
1. Usa `puo_passare?`.
2. `"Ti mancano #{pedaggio(eta) - monete} monete"`

# Suggerimenti
1. `when 0..9 then 0`
2. `when 10..64 then 5`, `else 2`.

# Soluzione
```ruby
def pedaggio(eta)
  case eta
  when 0..9 then 0
  when 10..64 then 5
  else 2
  end
end

def puo_passare?(eta, monete)
  monete >= pedaggio(eta)
end

def messaggio(eta, monete)
  puo_passare?(eta, monete) ? "Passa pure" : "Ti mancano #{pedaggio(eta) - monete} monete"
end
```
