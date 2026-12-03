---
title: "Mettere tutto insieme"
type: code
xp: 25
---

# Spiegazione
La forza di Bash è **combinare** piccoli strumenti. Un esempio: le 3 parole più usate in un testo:

```bash
tr ' ' '\n' < testo.txt |   # una parola per riga
  tr 'A-Z' 'a-z' |          # tutto minuscolo
  grep -v '^$' |            # niente righe vuote
  sort | uniq -c |          # conta
  sort -k1,1nr -k2,2 |      # le più frequenti prima
  head -n 3
```

# Esempio
```bash
echo "il gatto e il cane e il topo" | tr ' ' '\n' | sort | uniq -c | sort -k1,1nr -k2,2 | head -n 1
```

# Esercizio
Scrivi `parole_top` che legge un testo dall'input e stampa le N parole più frequenti (N è il primo argomento), in minuscolo, una per riga, dalla più frequente (a parità, in ordine alfabetico).

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "top 2" "$(echo "Il gatto e il cane e IL topo" | parole_top 2)" "$(printf 'il\ne')"
eq "top 1" "$(echo "a b b" | parole_top 1)" "b"
```

# Suggerimenti
1. Segui l'esempio passo per passo.
2. Alla fine `head -n "$1"` e `awk '{print $2}'`.

# Soluzione
```bash
parole_top() {
  tr ' ' '\n' | tr 'A-Z' 'a-z' | grep -v '^$' | sort | uniq -c | sort -k1,1nr -k2,2 | head -n "$1" | awk '{print $2}'
}
```
