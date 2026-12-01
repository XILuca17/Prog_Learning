---
title: yield e blocchi personalizzati
type: fill
xp: 30
---

# Spiegazione
Ogni metodo Ruby può ricevere un **blocco** e chiamarlo con `yield`:

```ruby
def due_volte
  yield
  yield
end
due_volte { puts "ciao" }    # stampa ciao due volte

def ogni_pari(lista)
  return enum_for(:ogni_pari, lista) unless block_given?   # senza blocco restituisce un enumeratore
  lista.each { |x| yield x if x.even? }
end
```

- `yield valore` passa valori al blocco; il risultato del blocco è il valore di `yield`
- `block_given?` dice se è stato passato un blocco
- `&blocco` nei parametri cattura il blocco come oggetto

# Esempio
```ruby
def misura
  inizio = Time.now
  risultato = yield
  puts "durata: #{Time.now - inizio}"
  risultato
end
```

# Esercizio
Completa `riprova(volte)`: chiama il blocco; se il blocco lancia un errore riprova, fino a `volte` tentativi in totale. Restituisce il valore del blocco, oppure rilancia l'ultimo errore. Il blocco riceve il numero del tentativo (da 1).

# Codice
```ruby
def riprova(volte)
  tentativo = 0
  begin
    tentativo += 1
    ___ tentativo
  rescue => e
    ___ if tentativo < volte
    raise e
  end
end

def mappa_personale(lista)
  risultato = []
  lista.each { |x| risultato << ___(x) }
  risultato
end
```

# Test
```ruby
log = []
v = riprova(3) do |t|
  log << t
  raise "fallito" if t < 3
  "ok al #{t}"
end
eq("valore", v, "ok al 3")
eq("tentativi", log, [1, 2, 3])
errore = begin
  riprova(2) { raise "sempre" }
rescue => e
  e.message
end
eq("rilancia", errore, "sempre")
eq("mappa", mappa_personale([1, 2]) { |x| x * 10 }, [10, 20])
```

# Suggerimenti
1. Per chiamare il blocco passandogli un valore si usa `yield`.
2. Dentro `rescue`, la parola `retry` ricomincia il blocco `begin`.
3. Anche in `mappa_personale` il blocco si chiama con `yield`.

# Soluzione
```ruby
def riprova(volte)
  tentativo = 0
  begin
    tentativo += 1
    yield tentativo
  rescue => e
    retry if tentativo < volte
    raise e
  end
end

def mappa_personale(lista)
  risultato = []
  lista.each { |x| risultato << yield(x) }
  risultato
end
```
