---
title: "Prendere colonne: cut"
type: code
xp: 25
---

# Spiegazione
`cut` prende dei pezzi da ogni riga. Con `-d` dici il separatore e con `-f` quale campo:

```bash
echo "Ada,12,maga" | cut -d',' -f1     # Ada
echo "Ada,12,maga" | cut -d',' -f2,3   # 12,maga
```

# Esempio
```bash
printf 'Ada,12\nBob,15\n' | cut -d',' -f1
```

# Esercizio
Scrivi `nomi` che legge righe CSV come `nome,eta,classe` e stampa solo i nomi, uno per riga, e `classi` che stampa la terza colonna.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
dati=$(printf 'Ada,12,maga\nBob,15,guerriero\n')
eq "nomi" "$(nomi <<< "$dati")" "$(printf 'Ada\nBob')"
eq "classi" "$(classi <<< "$dati")" "$(printf 'maga\nguerriero')"
```

# Suggerimenti
1. `cut -d',' -f1`
2. La terza colonna è `-f3`.

# Soluzione
```bash
nomi() {
  cut -d',' -f1
}

classi() {
  cut -d',' -f3
}
```
