---
title: "Leggere il codice"
type: predict
xp: 20
---

# Spiegazione
Ricorda: tra interi `/` è intera, `puts` va a capo, `print` no, e `p` stampa la forma "da programmatore" (le stringhe con le virgolette).

# Esempio
```ruby
print "a"
print "b"
puts
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```ruby
x = 7
y = 2
puts x / y
puts x / y.to_f
print "x", "y"
puts
p "ciao"
puts "#{x}#{y}"
```

# Suggerimenti
1. `x / y.to_f` divide per 2.0.
2. `p` mostra le virgolette, `puts` no.

# Soluzione
```
3
3.5
xy
"ciao"
72
```
