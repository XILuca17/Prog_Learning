---
title: Tipi e divisioni
type: predict
xp: 20
---

# Spiegazione
In C ogni variabile va **dichiarata con il suo tipo** prima di usarla:

```c
int vite = 3;          // numero intero
double prezzo = 2.5;   // numero con la virgola
char lettera = 'A';    // un singolo carattere (apici singoli!)
```

Attenzione alle divisioni: tra due `int` il risultato è **intero** (si perde la parte decimale). Se almeno uno è `double`, il risultato è decimale.

Con `%.2f` printf stampa un decimale con 2 cifre dopo la virgola.

# Esempio
```c
int a = 7, b = 2;
printf("%d %d\n", a / b, a % b);   // 3 1
printf("%.1f\n", a / 2.0);         // 3.5
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```c
#include <stdio.h>

int main(void) {
    int x = 10;
    int y = 4;
    double z = x / y;
    printf("%d\n", x / y);
    printf("%d\n", x % y);
    printf("%.2f\n", z);
    printf("%.2f\n", (double)x / y);
    x++;
    printf("%d %c\n", x, 'A' + 2);
    return 0;
}
```

# Suggerimenti
1. `x / y` tra interi: 10 / 4 = 2 (con resto 2).
2. `z` riceve il risultato di una divisione **intera**, già troncato a 2, poi diventa 2.00.
3. Con `(double)x` la divisione diventa decimale. `'A' + 2` è la lettera due posti dopo la A.

# Soluzione
```
2
2
2.00
2.50
11 C
```
