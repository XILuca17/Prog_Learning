---
title: "Modificare il testo: sed"
type: code
xp: 25
---

# Spiegazione
`sed` modifica il testo che gli arriva, riga per riga. Il comando più usato è la sostituzione `s/vecchio/nuovo/`:

```bash
echo "gatto nero" | sed 's/nero/bianco/'      # gatto bianco
echo "a-a-a" | sed 's/a/b/g'                  # b-b-b (g = tutte)
sed 's/^/> /'                                 # aggiunge "> " a inizio riga
sed '/^#/d'                                   # cancella le righe che iniziano con #
```

# Esempio
```bash
printf 'riga uno\n# commento\nriga due\n' | sed '/^#/d'
```

# Esercizio
Scrivi `pulisci_config` che legge un file di configurazione dall'input, toglie le righe di commento (che iniziano con `#`) e le righe vuote, e sostituisce ogni ` = ` con `=`.

# Codice
```bash
# scrivi qui le funzioni
```

# Test
```bash
conf=$(printf '# impostazioni\nnome = Ada\n\nlivello = 3\n')
eq "pulito" "$(pulisci_config <<< "$conf")" "$(printf 'nome=Ada\nlivello=3')"
```

# Suggerimenti
1. Più comandi con `-e`.
2. `/^$/d` cancella le righe vuote.

# Soluzione
```bash
pulisci_config() {
  sed -e '/^#/d' -e '/^$/d' -e 's/ = /=/g'
}
```
