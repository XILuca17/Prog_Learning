---
title: "Numeri e testo: snprintf e atoi"
type: code
xp: 25
---

# Spiegazione
- `snprintf(buf, dimensione, formato, ...)` è come `printf`, ma scrive in un array (senza mai superarne la dimensione)
- `atoi("42")` (da `stdlib.h`) converte un testo in intero

```c
char buf[32];
snprintf(buf, sizeof buf, "%d punti", 150);
int n = atoi("12") + 1;   // 13
```

# Esempio
```c
char b[20];
snprintf(b, sizeof b, "lv%d", 7);
printf("%s %d\n", b, atoi("41") + 1);
```

# Esercizio
Scrivi `void orario(char *buf, int dim, int secondi)` che scrive l'ora nel formato `HH:MM:SS` con gli zeri (`%02d`): 3725 → `"01:02:05"`.

# Codice
```c
#include <stdio.h>

void orario(char *buf, int dim, int secondi) {
    // scrivi qui
}

int main(void) {
    char b[16];
    orario(b, sizeof b, 3725);
    printf("%s\n", b);
    return 0;
}
```

# Test
```c
char b[16];
orario(b, sizeof b, 3725);
eq_str("3725", b, "01:02:05");
orario(b, sizeof b, 0);
eq_str("zero", b, "00:00:00");
orario(b, sizeof b, 86399);
eq_str("fine giornata", b, "23:59:59");
```

# Suggerimenti
1. `%02d` stampa almeno due cifre con lo zero davanti.
2. Minuti: `secondi / 60 % 60`.

# Soluzione
```c
#include <stdio.h>

void orario(char *buf, int dim, int secondi) {
    snprintf(buf, dim, "%02d:%02d:%02d", secondi / 3600, secondi / 60 % 60, secondi % 60);
}

int main(void) {
    char b[16];
    orario(b, sizeof b, 3725);
    printf("%s\n", b);
    return 0;
}
```
