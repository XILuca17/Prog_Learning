---
title: "Gestire gli errori: begin/rescue"
type: code
xp: 25
---

# Spiegazione
Se un'operazione può fallire, mettila tra `begin` e `rescue`: l'errore viene "salvato" invece di fermare il programma.

```ruby
begin
  n = Integer("ciao")
rescue ArgumentError
  n = 0
end
```

Dentro un metodo si può scrivere `rescue` direttamente, senza `begin`.

# Esempio
```ruby
begin
  puts 10 / 0
rescue ZeroDivisionError
  puts "impossibile"
end
```

# Esercizio
Definisci `numero_o_zero(testo)`: converte con `Integer(testo)`; se non è valido restituisce 0.

# Codice
```ruby
def numero_o_zero(testo)
  # scrivi qui
end
```

# Test
```ruby
eq("valido", numero_o_zero("42"), 42)
eq("non valido", numero_o_zero("abc"), 0)
```

# Suggerimenti
1. `Integer("abc")` lancia `ArgumentError`.
2. Nel metodo: `Integer(testo)` poi `rescue ArgumentError` e `0`.

# Soluzione
```ruby
def numero_o_zero(testo)
  Integer(testo)
rescue ArgumentError
  0
end
```
