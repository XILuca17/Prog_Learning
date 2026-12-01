---
title: "Boss: l'archivista del terminale"
type: boss
xp: 100
---

# Spiegazione
Il boss della shell: uno script che lavora davvero con i **file**, nella cartella di lavoro della sandbox (che viene cancellata dopo l'esecuzione).

- `mkdir -p cartella` crea una cartella
- `echo "testo" > file.txt` scrive in un file (sovrascrive), `>>` aggiunge in fondo
- `wc -l < file.txt` conta le righe
- `grep -c "parola" file.txt` conta le righe che contengono la parola
- `ls cartella | wc -l` conta i file in una cartella
- in un `for` puoi usare i caratteri jolly: `for f in archivio/*.txt; do ...; done`
- `basename percorso .txt` toglie cartella ed estensione

# Esempio
```bash
mkdir -p note
echo "comprare il pane" > note/spesa.txt
echo "latte" >> note/spesa.txt
echo "Righe: $(wc -l < note/spesa.txt)"
```

# Esercizio
Scrivi tre funzioni:

1. `archivia NOME TESTO` → crea (se non esiste) la cartella `archivio` e **aggiunge** la riga `TESTO` al file `archivio/NOME.txt`
2. `conta_note NOME` → stampa quante righe ha `archivio/NOME.txt` (stampa `0` se il file non esiste)
3. `elenco` → stampa i nomi dei file dell'archivio **senza** `.txt`, uno per riga, in ordine alfabetico

# Codice
```bash
archivia() {
  :
}

conta_note() {
  :
}

elenco() {
  :
}
```

# Fase 1
Scrivi `archivia NOME TESTO`.

# Test 1
```bash
archivia spesa "pane"
archivia spesa "latte"
check "il file esiste" test -f archivio/spesa.txt
eq "contenuto" "$(cat archivio/spesa.txt | tr '\n' ' ')" "pane latte "
```

# Fase 2
Scrivi `conta_note NOME`.

# Test 2
```bash
mkdir -p archivio
printf 'a\nb\n' > archivio/spesa.txt
echo x > archivio/idee.txt
eq "due note di spesa" "$(conta_note spesa)" "2"
eq "una idea" "$(conta_note idee)" "1"
eq "file inesistente" "$(conta_note vacanze)" "0"
```

# Fase 3
Scrivi `elenco`.

# Test 3
```bash
mkdir -p archivio
touch archivio/spesa.txt archivio/idee.txt archivio/compiti.txt
eq "elenco ordinato" "$(elenco | tr '\n' ',')" "compiti,idee,spesa,"
```

# Suggerimenti
1. In `archivia`: `mkdir -p archivio` e poi `echo "$2" >> "archivio/$1.txt"`.
2. In `conta_note` controlla con `if [ -f "archivio/$1.txt" ]` e usa `wc -l < file` (il `tr -d ' '` toglie gli spazi che il Mac mette davanti al numero).
3. In `elenco` usa `for f in archivio/*.txt; do basename "$f" .txt; done` (il `*` restituisce già i file in ordine alfabetico).

# Soluzione
```bash
archivia() {
  mkdir -p archivio
  echo "$2" >> "archivio/$1.txt"
}

conta_note() {
  if [ -f "archivio/$1.txt" ]; then
    wc -l < "archivio/$1.txt" | tr -d ' '
  else
    echo 0
  fi
}

elenco() {
  for f in archivio/*.txt; do
    basename "$f" .txt
  done
}
```
