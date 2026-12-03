---
title: "I tuoi metodi con blocco: yield"
type: code
xp: 25
---

# Spiegazione
Anche i tuoi metodi possono ricevere un **blocco**: `yield` lo esegue (passandogli dei valori).

```ruby
def due_volte
  yield
  yield
end
due_volte { puts "eco" }

def per_ogni_pari(lista)
  lista.each { |x| yield x if x.even? }
end
```

# Esempio
```ruby
def saluta
  yield "Ada"
end
saluta { |n| puts "Ciao #{n}" }
```

# Esercizio
Definisci `ripeti(n)` che esegue il blocco n volte passandogli il numero del giro (da 1), e restituisce un array con i risultati del blocco.

# Codice
```ruby
def ripeti(n)
  # scrivi qui
end
```

# Test
```ruby
eq("quadrati", ripeti(3) { |i| i * i }, [1, 4, 9])
eq("zero", ripeti(0) { |i| i }, [])
```

# Suggerimenti
1. `yield(i)` restituisce il valore del blocco.
2. Raccogli con `risultati << yield(i)`.

# Soluzione
```ruby
def ripeti(n)
  risultati = []
  (1..n).each { |i| risultati << yield(i) }
  risultati
end
```
