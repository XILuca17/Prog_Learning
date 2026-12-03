---
title: "Numeri con la virgola e cast"
type: code
xp: 25
---

# Spiegazione
`double` contiene numeri con la virgola e si stampa con `%f` (o `%.2f` per 2 decimali). Per dividere due interi **con** la virgola, uno dei due va **convertito** (*cast*):

```c
int a = 7, b = 2;
double m = (double)a / b;   // 3.5
printf("%.1f\n", m);
```

# Esempio
```c
double prezzo = 3.5;
printf("%.2f\n", prezzo * 3);
```

# Esercizio
Completa `double media(int a, int b)`: la media con la virgola.

# Codice
```c
#include <stdio.h>

double media(int a, int b) {
    // scrivi qui
    return 0;
}

int main(void) {
    printf("%.1f\n", media(3, 4));
    return 0;
}
```

# Test
```c
eq_double("3 e 4", media(3, 4), 3.5);
eq_double("2 e 4", media(2, 4), 3.0);
```

# Suggerimenti
1. Dividi per `2.0` oppure fai il cast: `(double)(a + b) / 2`.
2. Senza, `7 / 2` darebbe 3.

# Soluzione
```c
#include <stdio.h>

double media(int a, int b) {
    return (a + b) / 2.0;
}

int main(void) {
    printf("%.1f\n", media(3, 4));
    return 0;
}
```
