---
title: puts e variabili
type: code
xp: 20
---

# Spiegazione
In Ruby si stampa con `puts` (va a capo) o `print` (non va a capo). Le parentesi sono facoltative:

```ruby
puts "Ciao!"
puts("Ciao di nuovo")
```

Le variabili non hanno bisogno di simboli speciali: `nome = "Ada"`.

L'**interpolazione** inserisce valori nelle stringhe con le virgolette doppie: `"Ciao #{nome}"`. Dentro `#{ }` puoi mettere qualsiasi espressione, anche calcoli.

# Esempio
```ruby
monete = 12
puts "Hai #{monete} monete"
puts "Il doppio è #{monete * 2}"
```

# Esercizio
Crea la variabile `drago` con il valore `"Byte"` e `teste` con il valore `3`. Poi stampa:

```output
Il drago Byte ha 3 teste
Servono 6 colpi
```

(I colpi sono il doppio delle teste: calcolali con l'interpolazione.)

# Codice
```ruby
# scrivi qui

```

# Output atteso
```
Il drago Byte ha 3 teste
Servono 6 colpi
```

# Suggerimenti
1. `drago = "Byte"` e `teste = 3`.
2. `puts "Il drago #{drago} ha #{teste} teste"`
3. Nella seconda riga: `#{teste * 2}`.

# Soluzione
```ruby
drago = "Byte"
teste = 3
puts "Il drago #{drago} ha #{teste} teste"
puts "Servono #{teste * 2} colpi"
```
