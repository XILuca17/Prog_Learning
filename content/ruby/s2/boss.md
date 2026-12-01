---
title: "Boss: il diario dei viaggi"
type: boss
xp: 120
---

# Spiegazione
Il Viandante Smemorato ha scritto il diario dei suoi viaggi ma non sa più leggerlo. Aiutalo con **hash, simboli, iteratori, Enumerable, yield e lambda**.

# Esempio
```ruby
tappe = [{ citta: "Roma", km: 0 }, { citta: "Napoli", km: 225 }]
puts tappe.sum { |t| t[:km] }
```

# Esercizio
Ogni tappa è un hash `{ citta:, km:, giorni: }`.

# Codice
```ruby
def statistiche(tappe)
end

def tappe_lunghe(tappe, soglia)
end

def con_filtro(tappe)
end
```

# Fase 1
`statistiche(tappe)` restituisce un hash con `:km` (somma), `:giorni` (somma) e `:media` (km al giorno arrotondati a 1 decimale; 0 se i giorni sono 0).

# Test 1
```ruby
t = [{ citta: "Roma", km: 0, giorni: 2 }, { citta: "Firenze", km: 280, giorni: 3 }, { citta: "Bologna", km: 105, giorni: 1 }]
eq("statistiche", statistiche(t), { km: 385, giorni: 6, media: 64.2 })
eq("vuoto", statistiche([]), { km: 0, giorni: 0, media: 0 })
```

# Fase 2
`tappe_lunghe(tappe, soglia)` restituisce i nomi delle città raggiunte con più di `soglia` km, ordinati per km decrescenti. Se riceve un blocco, applica il blocco a ogni nome prima di restituirlo.

# Test 2
```ruby
t = [{ citta: "Roma", km: 0, giorni: 2 }, { citta: "Firenze", km: 280, giorni: 3 }, { citta: "Bologna", km: 105, giorni: 1 }]
eq("lunghe", tappe_lunghe(t, 100), ["Firenze", "Bologna"])
eq("con blocco", tappe_lunghe(t, 200) { |c| c.upcase }, ["FIRENZE"])
```

# Fase 3
`con_filtro(tappe)` restituisce una **lambda** che riceve un criterio (`:brevi` = meno di 100 km, `:lunghe` = almeno 100 km, `:soste` = più di 2 giorni) e restituisce le città che lo rispettano nell'ordine originale; con un criterio sconosciuto solleva `ArgumentError`.

# Test 3
```ruby
t = [{ citta: "Roma", km: 0, giorni: 2 }, { citta: "Firenze", km: 280, giorni: 3 }, { citta: "Bologna", km: 105, giorni: 1 }]
filtro = con_filtro(t)
eq("è una lambda", filtro.lambda?, true)
eq("brevi", filtro.call(:brevi), ["Roma"])
eq("lunghe", filtro.(:lunghe), ["Firenze", "Bologna"])
eq("soste", filtro[:soste], ["Firenze"])
errore = begin; filtro.call(:boh); rescue ArgumentError; "ok"; end
eq("criterio sconosciuto", errore, "ok")
```

# Suggerimenti
1. `km = tappe.sum { |t| t[:km] }` e lo stesso per i giorni; la media con `(km.to_f / giorni).round(1)`.
2. In `tappe_lunghe`: `select`, `sort_by { |t| -t[:km] }`, `map { |t| t[:citta] }` e poi `block_given? ? nomi.map { |n| yield n } : nomi`.
3. In `con_filtro` restituisci `->(criterio) { ... }` con un `case criterio when :brevi ... else raise ArgumentError, "..." end`.

# Soluzione
```ruby
def statistiche(tappe)
  km = tappe.sum { |t| t[:km] }
  giorni = tappe.sum { |t| t[:giorni] }
  media = giorni.zero? ? 0 : (km.to_f / giorni).round(1)
  { km: km, giorni: giorni, media: media }
end

def tappe_lunghe(tappe, soglia)
  nomi = tappe.select { |t| t[:km] > soglia }.sort_by { |t| -t[:km] }.map { |t| t[:citta] }
  block_given? ? nomi.map { |n| yield n } : nomi
end

def con_filtro(tappe)
  lambda do |criterio|
    condizione =
      case criterio
      when :brevi then ->(t) { t[:km] < 100 }
      when :lunghe then ->(t) { t[:km] >= 100 }
      when :soste then ->(t) { t[:giorni] > 2 }
      else raise ArgumentError, "criterio sconosciuto: #{criterio}"
      end
    tappe.select(&condizione).map { |t| t[:citta] }
  end
end
```
