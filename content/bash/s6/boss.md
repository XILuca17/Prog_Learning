---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

# Esempio
```bash
# scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```bash
# scrivi qui le funzioni
```

# Fase 1
Scrivi `conta` che riceve un valore e una lista, e stampa quante volte il valore compare.

# Test 1
```bash
eq "tre 1" "$(conta 1 1 3 1 1)" "3"
eq "nessuno" "$(conta 9 2)" "0"
```

# Suggerimenti 1
1. `local x=$1; shift`
2. Poi scorri `"$@"`.

# Fase 2
Aggiungi `media` che stampa la media intera degli argomenti (0 se nessuno).

# Test 2
```bash
eq "media" "$(media 6 7 8 11)" "8"
eq "vuoto" "$(media)" "0"
```

# Suggerimenti 2
1. Somma e dividi per `$#`.
2. Controlla prima se `$#` è 0.

# Fase 3
Aggiungi `ordinate_uniche` che stampa le parole senza doppioni e in ordine alfabetico, separate da spazi (usa `sort -u`).

# Test 3
```bash
eq "uniche" "$(ordinate_uniche mappa corda mappa arco)" "arco corda mappa"
```

# Suggerimenti 3
1. `printf '%s\n' "$@" | sort -u`
2. `sort -u` toglie anche i doppioni.

# Suggerimenti
1. `local x=$1; shift`
2. Poi scorri `"$@"`.

# Soluzione
```bash
conta() {
  local x=$1
  shift
  local c=0
  local n
  for n in "$@"; do
    if [ "$n" = "$x" ]; then
      c=$(( c + 1 ))
    fi
  done
  echo "$c"
}

media() {
  if [ "$#" -eq 0 ]; then
    echo 0
    return
  fi
  local t=0
  local n
  for n in "$@"; do
    t=$(( t + n ))
  done
  echo $(( t / $# ))
}

ordinate_uniche() {
  local r
  r=$(printf '%s\n' "$@" | sort -u)
  echo $r
}
```
