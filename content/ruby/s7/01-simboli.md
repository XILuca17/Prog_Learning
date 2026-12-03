---
title: "Simboli e hash"
type: code
xp: 25
---

# Spiegazione
Un **hash** associa chiavi e valori. Le chiavi sono spesso **simboli** (`:nome`): etichette leggere, scritte con i due punti davanti.

```ruby
eroe = { nome: "Ada", livello: 7 }   # chiavi :nome e :livello
eroe[:nome]          # "Ada"
eroe[:oro] = 50      # aggiunge
eroe[:livello] += 1  # modifica
```

# Esempio
```ruby
capitali = { italia: "Roma", francia: "Parigi" }
puts capitali[:francia]
```

# Esercizio
Crea l'hash `drago` con `nome: "Fiamma"` e `vita: 100`; poi aggiungi `elemento: "fuoco"` e togli 30 alla vita.

# Codice
```ruby
# scrivi qui
```

# Test
```ruby
eq("drago", drago, { nome: "Fiamma", vita: 70, elemento: "fuoco" })
```

# Suggerimenti
1. `{ chiave: valore }` crea chiavi simbolo.
2. Si legge e si scrive con `drago[:vita]`.

# Soluzione
```ruby
drago = { nome: "Fiamma", vita: 100 }
drago[:elemento] = "fuoco"
drago[:vita] -= 30
```
