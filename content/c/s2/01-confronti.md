---
title: "Vero e falso in C"
type: code
xp: 25
---

# Spiegazione
In C un confronto (`==`, `!=`, `<`, `>`, `<=`, `>=`) vale `1` se è vero e `0` se è falso. Qualsiasi numero diverso da 0 conta come "vero". (Con `#include <stdbool.h>` esistono anche `bool`, `true` e `false`.)

```c
printf("%d\n", 5 > 3);   // 1
printf("%d\n", 2 == 3);  // 0
```

# Esempio
```c
int vite = 0;
printf("%d\n", vite == 0);
```

# Esercizio
Completa `int sconfitto(int vite)`: 1 se le vite sono 0 o meno, altrimenti 0.

# Codice
```c
#include <stdio.h>

int sconfitto(int vite) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", sconfitto(0));
    return 0;
}
```

# Test
```c
eq_int("0 vite", sconfitto(0), 1);
eq_int("3 vite", sconfitto(3), 0);
eq_int("-1", sconfitto(-1), 1);
```

# Suggerimenti
1. `return vite <= 0;`
2. Il confronto vale già 1 o 0.

# Soluzione
```c
#include <stdio.h>

int sconfitto(int vite) {
    return vite <= 0;
}

int main(void) {
    printf("%d\n", sconfitto(0));
    return 0;
}
```
