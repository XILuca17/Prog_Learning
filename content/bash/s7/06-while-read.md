---
title: "Leggere riga per riga"
type: code
xp: 25
---

# Spiegazione
Per fare qualcosa con **ogni riga** dell'input si usa `while read`:

```bash
while read -r riga; do
  echo "> $riga"
done
```

Con `IFS=','` si può anche spezzare ogni riga in più variabili:

```bash
while IFS=',' read -r nome eta; do
  echo "$nome ha $eta anni"
done
```

# Esempio
```bash
printf 'uno\ndue\n' | while read -r r; do
  echo "[$r]"
done
```

# Esercizio
Scrivi `somma_colonna` che legge righe CSV come `oggetto,prezzo` e stampa la somma dei prezzi.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "somma" "$(printf 'spada,50\nscudo,30\npozione,5\n' | somma_colonna)" "85"
eq "vuoto" "$(printf '' | somma_colonna)" "0"
```

# Suggerimenti
1. `while IFS=',' read -r nome prezzo; do`
2. Somma `prezzo` in `t` e stampa alla fine.

# Soluzione
```bash
somma_colonna() {
  local t=0
  local nome
  local prezzo
  while IFS=',' read -r nome prezzo; do
    t=$(( t + prezzo ))
  done
  echo "$t"
}
```
