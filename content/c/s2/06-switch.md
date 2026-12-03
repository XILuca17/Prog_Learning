---
title: "Scegliere tra tanti: switch"
type: code
xp: 25
---

# Spiegazione
`switch` confronta un intero (o un carattere) con dei casi. Attenzione: senza `break` si "cade" nel caso successivo!

```c
switch (giorno) {
    case 6:
    case 7:
        printf("weekend\n");
        break;
    default:
        printf("feriale\n");
}
```

# Esempio
```c
char c = 'b';
switch (c) {
    case 'a': printf("A\n"); break;
    case 'b': printf("B\n"); break;
    default: printf("?\n");
}
```

# Esercizio
Completa `int giorni_mese(int mese)` (anno non bisestile) con uno `switch`: 2 → 28; 4, 6, 9, 11 → 30; da 1 a 12 gli altri → 31; altrimenti 0.

# Codice
```c
#include <stdio.h>

int giorni_mese(int mese) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", giorni_mese(4));
    return 0;
}
```

# Test
```c
eq_int("febbraio", giorni_mese(2), 28);
eq_int("aprile", giorni_mese(4), 30);
eq_int("gennaio", giorni_mese(1), 31);
eq_int("dicembre", giorni_mese(12), 31);
eq_int("13", giorni_mese(13), 0);
```

# Suggerimenti
1. Più `case` di fila condividono lo stesso codice.
2. Con `return` non serve il `break`.

# Soluzione
```c
#include <stdio.h>

int giorni_mese(int mese) {
    switch (mese) {
        case 2:
            return 28;
        case 4: case 6: case 9: case 11:
            return 30;
        case 1: case 3: case 5: case 7: case 8: case 10: case 12:
            return 31;
        default:
            return 0;
    }
}

int main(void) {
    printf("%d\n", giorni_mese(4));
    return 0;
}
```
