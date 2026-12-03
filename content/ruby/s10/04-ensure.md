---
title: "Sempre e comunque: ensure"
type: code
xp: 25
---

# Spiegazione
`ensure` si esegue **sempre**, errore o no (come il `finally` di altri linguaggi):

```ruby
begin
  rischioso
rescue => e
  puts "errore"
ensure
  puts "fine"
end
```

# Esempio
```ruby
begin
  puts "provo"
ensure
  puts "fine"
end
```

# Esercizio
Definisci `prova(registro)`: esegue il blocco; aggiunge a `registro` `"ok"` o `"errore"` (se lancia uno `StandardError`) e **sempre** `"fine"`. Restituisce il risultato del blocco o `nil`.

# Codice
```ruby
def prova(registro)
  # scrivi qui
end
```

# Test
```ruby
r1 = []
eq("valido", prova(r1) { 5 }, 5)
eq("registro ok", r1, %w[ok fine])
r2 = []
eq("errore", prova(r2) { raise "x" }, nil)
eq("registro errore", r2, %w[errore fine])
```

# Suggerimenti
1. Nel metodo puoi usare `rescue` ed `ensure` senza `begin`.
2. Il valore di `ensure` non cambia quello restituito.

# Soluzione
```ruby
def prova(registro)
  r = yield
  registro << "ok"
  r
rescue StandardError
  registro << "errore"
  nil
ensure
  registro << "fine"
end
```
