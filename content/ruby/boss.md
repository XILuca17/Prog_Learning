---
title: "Boss: la biblioteca incantata"
type: boss
xp: 100
---

# Spiegazione
La biblioteca incantata ha bisogno di un catalogo. Userai classi, hash, array e blocchi (`select`, `map`, `group_by`, `sort_by`, `count`).

- `group_by { |x| ... }` raggruppa in un hash
- `sort_by { |x| ... }` ordina secondo un criterio
- `max_by { |x| ... }` trova l'elemento massimo secondo un criterio
- `transform_values { |v| ... }` trasforma i valori di un hash

# Esempio
```ruby
parole = ["ape", "bue", "asino"]
p parole.group_by { |w| w[0] }        # {"a"=>["ape", "asino"], "b"=>["bue"]}
p parole.max_by { |w| w.length }      # "asino"
```

# Esercizio
Crea la classe `Biblioteca` con:

1. `aggiungi(titolo, autore, anno)` → aggiunge il libro e restituisce il numero di libri presenti
2. `di(autore)` → array dei titoli di quell'autore, **ordinati per anno**
3. `piu_antico` → il titolo del libro più vecchio (`nil` se non ci sono libri)
4. `per_secolo` → hash `secolo => numero di libri`, dove il secolo è `(anno - 1) / 100 + 1` (per esempio il 1999 è nel secolo 20)

# Codice
```ruby
class Biblioteca
  def initialize
    @libri = []
  end
end
```

# Fase 1
Scrivi `aggiungi` (restituisce quanti libri ci sono) e `di(autore)`, ordinato per anno.

# Test 1
```ruby
b1 = Biblioteca.new
eq("primo libro", b1.aggiungi("Il codice nel castello", "Ada", 1999), 1)
b1.aggiungi("La macchina analitica", "Ada", 1843)
b1.aggiungi("Bit leggendari", "Ada", 2001)
eq("libri di Ada per anno", b1.di("Ada"), ["La macchina analitica", "Il codice nel castello", "Bit leggendari"])
eq("autore sconosciuto", b1.di("Zed"), [])
```

# Fase 2
Scrivi `piu_antico`: il titolo del libro più vecchio (`nil` se non ci sono libri).

# Test 2
```ruby
b2 = Biblioteca.new
eq("vuota: nessun libro antico", b2.piu_antico, nil)
b2.aggiungi("Draghi e algoritmi", "Grace", 2021)
b2.aggiungi("La macchina analitica", "Ada", 1843)
eq("più antico", b2.piu_antico, "La macchina analitica")
```

# Fase 3
Scrivi `per_secolo`: hash secolo → numero di libri.

# Test 3
```ruby
b3 = Biblioteca.new
b3.aggiungi("Il codice nel castello", "Ada", 1999)
b3.aggiungi("Draghi e algoritmi", "Grace", 2021)
b3.aggiungi("La macchina analitica", "Ada", 1843)
b3.aggiungi("Bit leggendari", "Ada", 2001)
eq("per secolo", b3.per_secolo, { 19 => 1, 20 => 1, 21 => 2 })
```

# Suggerimenti
1. Salva ogni libro come hash: `{ titolo: titolo, autore: autore, anno: anno }`.
2. `di` = `select` per autore, `sort_by` per anno, `map` per il titolo.
3. Per `per_secolo` puoi usare `group_by { |l| (l[:anno] - 1) / 100 + 1 }.transform_values(&:count)`.

# Soluzione
```ruby
class Biblioteca
  def initialize
    @libri = []
  end

  def aggiungi(titolo, autore, anno)
    @libri << { titolo: titolo, autore: autore, anno: anno }
    @libri.length
  end

  def di(autore)
    @libri.select { |l| l[:autore] == autore }.sort_by { |l| l[:anno] }.map { |l| l[:titolo] }
  end

  def piu_antico
    libro = @libri.min_by { |l| l[:anno] }
    libro && libro[:titolo]
  end

  def per_secolo
    @libri.group_by { |l| (l[:anno] - 1) / 100 + 1 }.transform_values(&:count)
  end
end
```
