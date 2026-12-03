---
title: "Segnalare un errore: raise"
type: code
xp: 25
---

# Spiegazione
`raise` lancia un errore:

```ruby
def imposta_eta(eta)
  raise ArgumentError, "età negativa" if eta < 0
  eta
end
```

# Esempio
```ruby
begin
  raise "qualcosa non va"
rescue => e
  puts e.message
end
```

# Esercizio
Definisci `preleva(saldo, importo)`: il nuovo saldo, oppure `raise ArgumentError, "saldo insufficiente"` se l'importo è troppo alto.

# Codice
```ruby
def preleva(saldo, importo)
  # scrivi qui
end
```

# Test
```ruby
eq("prelievo", preleva(100, 30), 70)
msg = begin
  preleva(10, 50)
  nil
rescue ArgumentError => e
  e.message
end
eq("errore", msg, "saldo insufficiente")
```

# Suggerimenti
1. `raise ArgumentError, "saldo insufficiente" if importo > saldo`
2. Poi `saldo - importo`.

# Soluzione
```ruby
def preleva(saldo, importo)
  raise ArgumentError, "saldo insufficiente" if importo > saldo
  saldo - importo
end
```
