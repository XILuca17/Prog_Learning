---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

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
    printf("alchimia\n");
    return 0;
}
```

# Fase 1
Scrivi `double fahrenheit(double c)` (F = C × 9 / 5 + 32).

# Test 1
```c
eq_double("0", fahrenheit(0), 32);
eq_double("37", fahrenheit(37), 98.6);
```

# Suggerimenti 1
1. `return c * 9 / 5 + 32;`
2. Con `double` la divisione ha la virgola.

# Fase 2
Scrivi `int mcd(int a, int b)` ricorsiva (algoritmo di Euclide: se b è 0 il risultato è a, altrimenti `mcd(b, a % b)`).

# Test 2
```c
eq_int("12 e 18", mcd(12, 18), 6);
eq_int("17 e 5", mcd(17, 5), 1);
eq_int("con 0", mcd(7, 0), 7);
```

# Suggerimenti 2
1. Caso base: `b == 0`.
2. `return mcd(b, a % b);`

# Fase 3
Scrivi `int contatore_pozioni(int aggiungi)`: tiene un totale `static` (parte da 0), ci somma `aggiungi` e lo restituisce.

# Test 3
```c
int x = contatore_pozioni(3);
int y = contatore_pozioni(4);
eq_int("prima", x, 3);
eq_int("dopo", y, 7);
```

# Suggerimenti 3
1. `static int totale = 0;`
2. `totale += aggiungi; return totale;`

# Suggerimenti
1. `return c * 9 / 5 + 32;`
2. Con `double` la divisione ha la virgola.

# Soluzione
```c
#include <stdio.h>

double fahrenheit(double c) {
    return c * 9 / 5 + 32;
}

int mcd(int a, int b) {
    if (b == 0) return a;
    return mcd(b, a % b);
}

int contatore_pozioni(int aggiungi) {
    static int totale = 0;
    totale += aggiungi;
    return totale;
}

int main(void) {
    printf("%d\n", mcd(12, 18));
    return 0;
}
```
