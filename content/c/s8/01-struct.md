---
title: "Struct: dati insieme"
type: code
xp: 25
---

# Spiegazione
Una **struct** raggruppa campi di tipi diversi:

```c
struct Eroe {
    char nome[20];
    int vita;
};

struct Eroe ada = {"Ada", 100};
ada.vita -= 10;
printf("%s %d\n", ada.nome, ada.vita);
```

# Esempio
```c
struct Punto {
    int x, y;
};

struct Punto p = {3, 4};
```

# Esercizio
Data la `struct Punto`, scrivi `int distanza_manhattan(struct Punto a, struct Punto b)`: `|ax - bx| + |ay - by|` (`abs` è in `stdlib.h`).

# Codice
```c
#include <stdio.h>
#include <stdlib.h>

struct Punto {
    int x, y;
};

int distanza_manhattan(struct Punto a, struct Punto b) {
    // scrivi qui
    return -1;
}

int main(void) {
    struct Punto a = {0, 0}, b = {3, 4};
    printf("%d\n", distanza_manhattan(a, b));
    return 0;
}
```

# Test
```c
struct Punto a = {1, 2}, b = {4, -2};
eq_int("distanza", distanza_manhattan(a, b), 7);
eq_int("stesso punto", distanza_manhattan(a, a), 0);
```

# Suggerimenti
1. I campi si leggono con il punto: `a.x`.
2. `abs(a.x - b.x) + abs(a.y - b.y)`

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>

struct Punto {
    int x, y;
};

int distanza_manhattan(struct Punto a, struct Punto b) {
    return abs(a.x - b.x) + abs(a.y - b.y);
}

int main(void) {
    struct Punto a = {0, 0}, b = {3, 4};
    printf("%d\n", distanza_manhattan(a, b));
    return 0;
}
```
