---
title: La potenza di Enumerable
type: order
xp: 30
---

# Spiegazione
Array, hash e range condividono i metodi del modulo **Enumerable**. Concatenandoli si risolvono problemi complessi in poche righe:

```ruby
voti = [["Ada", 9], ["Bob", 5], ["Cid", 7], ["Dea", 9]]
voti.partition { |_, v| v >= 6 }           # [promossi, bocciati]
voti.group_by { |_, v| v }                 # raggruppa per voto
voti.sort_by { |n, v| [-v, n] }            # per voto decrescente, poi nome
voti.each_with_object({}) { |(n, v), h| h[n] = v }   # costruisce un hash
voti.sum { |_, v| v }                      # 30
voti.find { |_, v| v < 6 }                 # ["Bob", 5]
```

# Esempio
```ruby
p (1..10).each_slice(3).map(&:sum)   # [6, 15, 24, 10]
```

# Esercizio
Riordina le righe di `report(vendite)`: riceve un array di hash `{ prodotto:, quantita: }` e restituisce le righe `"prodotto: totale"` per i prodotti venduti **almeno 2 volte in totale**, dal più venduto (a parità, in ordine alfabetico).

# Codice
```ruby
def report(vendite)
  totali = vendite.each_with_object(Hash.new(0)) do |v, h|
    h[v[:prodotto]] += v[:quantita]
  end
  totali
    .select { |_, q| q >= 2 }
    .sort_by { |p, q| [-q, p] }
    .map { |p, q| "#{p}: #{q}" }
end
```

# Test
```ruby
v = [{ prodotto: "pozione", quantita: 2 }, { prodotto: "spada", quantita: 1 }, { prodotto: "arco", quantita: 3 }, { prodotto: "pozione", quantita: 1 }]
eq("report", report(v), ["arco: 3", "pozione: 3"])
eq("vuoto", report([]), [])
```

# Suggerimenti
1. Prima si costruisce l'hash dei totali con il blocco `do ... end`.
2. Poi la catena di metodi: prima `select`, poi `sort_by`, infine `map`.
3. L'`end` finale chiude il metodo.

# Soluzione
```ruby
def report(vendite)
  totali = vendite.each_with_object(Hash.new(0)) do |v, h|
    h[v[:prodotto]] += v[:quantita]
  end
  totali
    .select { |_, q| q >= 2 }
    .sort_by { |p, q| [-q, p] }
    .map { |p, q| "#{p}: #{q}" }
end
```
