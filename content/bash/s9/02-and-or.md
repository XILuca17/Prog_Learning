---
title: "Comandi a catena: && e ||"
type: code
xp: 25
---

# Spiegazione
- `a && b`: esegue `b` **solo se** `a` è andato bene
- `a || b`: esegue `b` **solo se** `a` è fallito

```bash
mkdir cartella && echo "creata"
grep -q drago file.txt || echo "nessun drago"
```

# Esempio
```bash
[ 5 -gt 3 ] && echo "vero"
[ 1 -gt 3 ] || echo "falso"
```

# Esercizio
Scrivi `assicura_cartella` che riceve un nome: se la cartella esiste già stampa `esiste`, altrimenti la crea e stampa `creata`. Usa `&&` e `||` invece di `if`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
rm -rf tana
eq "prima volta" "$(assicura_cartella tana)" "creata"
check "esiste ora" [ -d tana ]
eq "seconda volta" "$(assicura_cartella tana)" "esiste"
```

# Suggerimenti
1. `[ -d "$1" ] && echo "esiste" || ...`
2. Raggruppa con `{ mkdir -p "$1" && echo "creata"; }`.

# Soluzione
```bash
assicura_cartella() {
  [ -d "$1" ] && echo "esiste" || { mkdir -p "$1" && echo "creata"; }
}
```
