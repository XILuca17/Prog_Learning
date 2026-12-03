---
title: "Boss: il contabile del regno"
type: boss
xp: 120
---

# Spiegazione
Il contabile non accetta errori.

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
Scrivi `preleva` che riceve saldo e importo e stampa il nuovo saldo; se l'importo supera il saldo stampa `saldo insufficiente` su stderr e restituisce 1.

# Test 1
```bash
eq "ok" "$(preleva 100 30)" "70"
eq "errore" "$(preleva 10 50 2>&1)" "saldo insufficiente"
check "codice" eval '! preleva 10 50 2> /dev/null'
```

# Suggerimenti 1
1. Controlla con `-gt`.
2. `echo "..." >&2; return 1`

# Fase 2
Aggiungi `estratto` che riceve un saldo iniziale e una serie di prelievi, li applica in ordine **saltando** quelli impossibili, e stampa il saldo finale.

# Test 2
```bash
eq "estratto" "$(estratto 100 30 80 50 2> /dev/null)" "20"
```

# Suggerimenti 2
1. `local s=$1; shift`
2. `n=$(preleva "$s" "$x" 2> /dev/null) && s=$n`

# Fase 3
Aggiungi `riepilogo` che fa come `estratto` ma stampa `Saldo finale:` allineato a sinistra in 15 caratteri seguito dal saldo allineato a destra in 5.

# Test 3
```bash
eq "riepilogo" "$(riepilogo 100 30 80 50 2> /dev/null)" "Saldo finale:     20"
```

# Suggerimenti 3
1. `printf "%-15s%5d\n" "Saldo finale:" "$s"`
2. Riusa `estratto`.

# Suggerimenti
1. Controlla con `-gt`.
2. `echo "..." >&2; return 1`

# Soluzione
```bash
preleva() {
  if [ "$2" -gt "$1" ]; then
    echo "saldo insufficiente" >&2
    return 1
  fi
  echo $(( $1 - $2 ))
}

estratto() {
  local s=$1
  shift
  local x
  local n
  for x in "$@"; do
    n=$(preleva "$s" "$x" 2> /dev/null) && s=$n
  done
  echo "$s"
}

riepilogo() {
  printf "%-15s%5d\n" "Saldo finale:" "$(estratto "$@")"
}
```
