---
title: Proc e lambda
type: bug
xp: 30
---

# Spiegazione
Un blocco può diventare un oggetto, da salvare in una variabile e passare in giro:

```ruby
doppio = ->(x) { x * 2 }       # lambda (sintassi "stabby")
doppio.call(4)                 # 8
doppio.(4)                     # 8
doppio[4]                      # 8

saluta = proc { |nome| "Ciao #{nome}" }
```

Differenze tra **lambda** e **proc**:

- la lambda controlla il numero di argomenti; la proc no (quelli mancanti diventano `nil`)
- `return` dentro una lambda esce dalla lambda; dentro una proc esce dal **metodo** che la contiene

Le lambda si possono comporre: `(f >> g).call(x)` = `g(f(x))`; `method(:puts)` trasforma un metodo in un oggetto.

# Esempio
```ruby
piu_uno = ->(x) { x + 1 }
per_due = ->(x) { x * 2 }
puts (piu_uno >> per_due).call(3)   # 8
```

# Esercizio
- `componi_tutte(funzioni)` deve restituire una lambda che applica le funzioni in ordine, da sinistra a destra
- `applica_sconto` deve restituire una lambda che sconta un prezzo della percentuale indicata

Correggi i bug.

# Codice
```ruby
def componi_tutte(funzioni)
  funzioni.reduce { |f, g| f << g }
end

def applica_sconto(percento)
  proc { |prezzo| prezzo - prezzo * percento / 100.0 }
end
```

# Test
```ruby
f = componi_tutte([->(x) { x + 1 }, ->(x) { x * 10 }, ->(x) { x - 3 }])
eq("composizione in ordine", f.call(2), 27)
sconto = applica_sconto(20)
eq("sconto", sconto.call(50), 40.0)
eq("è una lambda", sconto.lambda?, true)
```

# Suggerimenti
1. `f << g` applica **prima** `g` e poi `f`; per l'ordine da sinistra a destra serve `>>`.
2. Il test chiede una vera lambda: usa `->(prezzo) { ... }` o `lambda { |prezzo| ... }`.

# Soluzione
```ruby
def componi_tutte(funzioni)
  funzioni.reduce { |f, g| f >> g }
end

def applica_sconto(percento)
  ->(prezzo) { prezzo - prezzo * percento / 100.0 }
end
```
