---
title: "Ordinare e contare: sort e uniq"
type: code
xp: 25
---

# Spiegazione
- `sort` ordina le righe; `sort -n` come numeri; `sort -r` al contrario
- `uniq` toglie le righe uguali **consecutive** (per questo si usa dopo `sort`)
- `uniq -c` le conta
- `head -n 3` prende le prime 3 righe, `tail -n 3` le ultime

# Esempio
```bash
printf 'b\na\nb\n' | sort | uniq
```

# Esercizio
Scrivi `piu_frequente` che legge delle parole (una per riga) dall'input e stampa quella che compare più volte (a parità, la prima in ordine alfabetico).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "frequente" "$(printf 'b\na\nb\na\nc\n' | piu_frequente)" "a"
eq "chiaro" "$(printf 'x\ny\ny\n' | piu_frequente)" "y"
```

# Suggerimenti
1. `sort | uniq -c` dà righe come `2 a`.
2. Poi `sort -k1,1nr -k2,2 | head -n 1` e prendi la parola con `awk '{print $2}'`.

# Soluzione
```bash
piu_frequente() {
  sort | uniq -c | sort -k1,1nr -k2,2 | head -n 1 | awk '{print $2}'
}
```
