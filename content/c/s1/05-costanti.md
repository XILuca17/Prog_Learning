---
title: "Costanti: #define e const"
type: code
xp: 25
---

# Spiegazione
Valori che non cambiano si dichiarano come costanti:

```c
#define VITA_MAX 100        // sostituito prima di compilare
const double PI = 3.14159;  // variabile in sola lettura
```

# Esempio
```c
#define GIORNI 7
printf("%d\n", GIORNI * 4);
```

# Esercizio
Definisci `SECONDI_ORA` (3600) con `#define` e completa `int secondi(int ore, int minuti)`.

# Codice
```c
#include <stdio.h>

int secondi(int ore, int minuti) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%d\n", secondi(1, 30));
    return 0;
}
```

# Test
```c
eq_int("costante", SECONDI_ORA, 3600);
eq_int("1h30", secondi(1, 30), 5400);
eq_int("0h1", secondi(0, 1), 60);
```

# Suggerimenti
1. `#define SECONDI_ORA 3600` (senza `=` e senza `;`).
2. Un minuto sono 60 secondi.

# Soluzione
```c
#include <stdio.h>

#define SECONDI_ORA 3600

int secondi(int ore, int minuti) {
    return ore * SECONDI_ORA + minuti * 60;
}

int main(void) {
    printf("%d\n", secondi(1, 30));
    return 0;
}
```
