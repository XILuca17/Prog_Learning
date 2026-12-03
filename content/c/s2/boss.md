---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```c
#include <stdio.h>

// scrivi qui le funzioni

int main(void) {
    printf("il ponte\n");
    return 0;
}
```

# Fase 1
Scrivi `int pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.

# Test 1
```c
eq_int("bambino", pedaggio(6), 0);
eq_int("adulto", pedaggio(30), 5);
eq_int("10 anni", pedaggio(10), 5);
eq_int("anziano", pedaggio(70), 2);
```

# Suggerimenti 1
1. Una catena di `if` / `else if`.
2. Attenzione ai confini: 10 paga.

# Fase 2
Scrivi `int puo_passare(int eta, int monete)`: 1 se le monete bastano.

# Test 2
```c
eq_int("bastano", puo_passare(30, 5), 1);
eq_int("non bastano", puo_passare(30, 4), 0);
```

# Suggerimenti 2
1. `return monete >= pedaggio(eta);`
2. Riusa `pedaggio`.

# Fase 3
Scrivi `int mancanti(int eta, int monete)`: quante monete mancano (0 se bastano), con l'operatore ternario.

# Test 3
```c
eq_int("passa", mancanti(30, 9), 0);
eq_int("mancano", mancanti(30, 2), 3);
```

# Suggerimenti 3
1. `int m = pedaggio(eta) - monete;`
2. `return m > 0 ? m : 0;`

# Suggerimenti
1. Una catena di `if` / `else if`.
2. Attenzione ai confini: 10 paga.

# Soluzione
```c
#include <stdio.h>

int pedaggio(int eta) {
    if (eta < 10) return 0;
    else if (eta >= 65) return 2;
    return 5;
}

int puo_passare(int eta, int monete) {
    return monete >= pedaggio(eta);
}

int mancanti(int eta, int monete) {
    int m = pedaggio(eta) - monete;
    return m > 0 ? m : 0;
}

int main(void) {
    printf("%d\n", mancanti(30, 2));
    return 0;
}
```
