---
title: "Formattare: printf"
type: code
xp: 25
---

# Spiegazione
`printf` stampa con un **formato**, come in C. Non va a capo da solo (serve `\n`):

```bash
printf "%s ha %d anni\n" "Ada" 12
printf "%5s|\n" "ab"        # allinea a destra in 5 spazi: "   ab|"
printf "%-5s|\n" "ab"       # a sinistra: "ab   |"
printf "%03d\n" 7           # 007
```

# Esempio
```bash
printf "%-6s%3d\n" "Ada" 9 "Bob" 12
```

# Esercizio
Scrivi `riga_tabella` che riceve un nome e dei punti e stampa il nome allineato a sinistra in 8 caratteri, poi i punti allineati a destra in 4, e infine un a capo. Ad esempio `Ada        9`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
eq "Ada" "$(riga_tabella Ada 9)" "Ada        9"
eq "Merlino" "$(riga_tabella Merlino 120)" "Merlino  120"
```

# Suggerimenti
1. `printf "%-8s%4d\n" "$1" "$2"`
2. `-` allinea a sinistra.

# Soluzione
```bash
riga_tabella() {
  printf "%-8s%4d\n" "$1" "$2"
}
```
