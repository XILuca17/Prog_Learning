---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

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
    printf("la torre\n");
    return 0;
}
```

# Fase 1
Scrivi `long long fattoriale(int n)` (il fattoriale di 0 è 1; `long long` contiene interi molto grandi).

# Test 1
```c
eq_int("5!", fattoriale(5), 120);
eq_int("0!", fattoriale(0), 1);
eq_int("15!", fattoriale(15), 1307674368000LL);
```

# Suggerimenti 1
1. Accumulatore `long long r = 1;`
2. `for (int i = 2; i <= n; i++) r *= i;`

# Fase 2
Scrivi `int scale(int piani)`: quante scale servono se ognuna sale 3 piani (usa un `while`).

# Test 2
```c
eq_int("10 piani", scale(10), 4);
eq_int("9 piani", scale(9), 3);
eq_int("0", scale(0), 0);
```

# Suggerimenti 2
1. Due variabili: piani saliti e scale.
2. `while (saliti < piani)`

# Fase 3
Scrivi `int primo(int n)`: 1 se n è primo, 0 altrimenti (prova i divisori finché `d * d <= n`).

# Test 3
```c
eq_int("2", primo(2), 1);
eq_int("97", primo(97), 1);
eq_int("91", primo(91), 0);
eq_int("1", primo(1), 0);
```

# Suggerimenti 3
1. I numeri minori di 2 non sono primi.
2. Se trovi un divisore, `return 0;`

# Suggerimenti
1. Accumulatore `long long r = 1;`
2. `for (int i = 2; i <= n; i++) r *= i;`

# Soluzione
```c
#include <stdio.h>

long long fattoriale(int n) {
    long long r = 1;
    for (int i = 2; i <= n; i++) r *= i;
    return r;
}

int scale(int piani) {
    int saliti = 0, n = 0;
    while (saliti < piani) {
        saliti += 3;
        n++;
    }
    return n;
}

int primo(int n) {
    if (n < 2) return 0;
    for (int d = 2; d * d <= n; d++) {
        if (n % d == 0) return 0;
    }
    return 1;
}

int main(void) {
    printf("%lld\n", fattoriale(5));
    return 0;
}
```
