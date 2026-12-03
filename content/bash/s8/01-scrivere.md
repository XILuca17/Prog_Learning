---
title: "Scrivere su file: > e >>"
type: code
xp: 25
---

# Spiegazione
- `>` scrive l'output in un file, **sostituendo** il contenuto
- `>>` **aggiunge** in fondo
- `cat file` stampa un file

```bash
echo "prima riga" > note.txt
echo "seconda" >> note.txt
cat note.txt
```

# Esempio
```bash
echo "ciao" > saluto.txt
cat saluto.txt
```

# Esercizio
Scrivi `registra` che riceve un nome di file e un messaggio e **aggiunge** il messaggio come nuova riga in fondo al file.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
rm -f diario.txt
registra diario.txt "giorno 1"
registra diario.txt "giorno 2"
eq "file" "$(cat diario.txt)" "$(printf 'giorno 1\ngiorno 2')"
```

# Suggerimenti
1. `echo "$2" >> "$1"`
2. Con `>` si perderebbero le righe precedenti.

# Soluzione
```bash
registra() {
  echo "$2" >> "$1"
}
```
