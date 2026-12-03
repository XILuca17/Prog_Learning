---
title: "Parametri con nome"
type: code
xp: 25
---

# Spiegazione
I **parametri con nome** (*keyword arguments*) si passano scrivendo il nome: più chiari e in qualsiasi ordine.

```ruby
def crea_eroe(nome:, classe: "guerriero")
  "#{nome} il #{classe}"
end
crea_eroe(nome: "Ada", classe: "mago")
crea_eroe(nome: "Bob")
```

# Esempio
```ruby
def rettangolo(base:, altezza:)
  base * altezza
end
puts rettangolo(altezza: 2, base: 5)
```

# Esercizio
Definisci `firma(nome:, ruolo: nil)`: restituisce `"Ada"` oppure `"Ada, maga"` se il ruolo c'è.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("senza ruolo", firma(nome: "Ada"), "Ada")
eq("con ruolo", firma(ruolo: "maga", nome: "Ada"), "Ada, maga")
```

# Suggerimenti
1. `def firma(nome:, ruolo: nil)`
2. Un ternario su `ruolo`.

# Soluzione
```ruby
def firma(nome:, ruolo: nil)
  ruolo ? "#{nome}, #{ruolo}" : nome
end
```
