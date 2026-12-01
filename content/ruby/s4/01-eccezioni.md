---
title: Eccezioni
type: predict
xp: 30
---

# Spiegazione
In Ruby gli errori si gestiscono con `begin / rescue / else / ensure`:

```ruby
begin
  numero = Integer("12a")
rescue ArgumentError => e
  puts "Non è un numero: #{e.message}"
else
  puts "Tutto ok"            # solo se non ci sono stati errori
ensure
  puts "Sempre"              # in ogni caso
end
```

- `raise` lancia un errore: `raise ArgumentError, "valore non valido"`
- le eccezioni personalizzate ereditano da `StandardError`
- dentro un metodo si può usare `rescue` direttamente, senza `begin`
- `retry` riprova il blocco `begin`

# Esempio
```ruby
class SaldoInsufficiente < StandardError; end

def preleva(saldo, x)
  raise SaldoInsufficiente, "mancano #{x - saldo}" if x > saldo
  saldo - x
end
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```ruby
class TroppoGrande < StandardError; end

def controlla(n)
  raise TroppoGrande, "#{n} è troppo" if n > 100
  raise ArgumentError, "negativo" if n < 0
  "ok #{n}"
rescue TroppoGrande => e
  "catturato (#{e.message})"
ensure
  print "[#{n}] "
end

puts controlla(5)
puts controlla(500)
begin
  puts controlla(-1)
rescue => e
  puts e.class
end
puts [1, 0, 2].map { |x| 10 / x rescue "∞" }.inspect
```

# Suggerimenti
1. `ensure` stampa sempre, **prima** che `puts` stampi il valore restituito dal metodo.
2. `ArgumentError` non è catturato nel metodo: esce e arriva al `rescue` esterno.
3. `espressione rescue valore` è la forma breve: se c'è un errore usa il valore.

# Soluzione
```
[5] ok 5
[500] catturato (500 è troppo)
[-1] ArgumentError
[10, "∞", 5]
```
