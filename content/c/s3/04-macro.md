---
title: Il preprocessore
type: bug
xp: 35
---

# Spiegazione
Prima della compilazione il **preprocessore** elabora le righe che iniziano con `#`:

```c
#include <stdio.h>          // incolla il contenuto di un file
#define MAX_VITE 3          // sostituisce il testo MAX_VITE con 3
#define QUADRATO(x) ((x) * (x))
#ifdef DEBUG                // compila questo pezzo solo se DEBUG è definito
    printf("debug!\n");
#endif
```

Le macro sono **sostituzioni di testo**, non funzioni! Per questo:

- metti sempre le parentesi attorno ai parametri **e** a tutta l'espressione: senza, `QUADRATO(1 + 2)` diventerebbe `1 + 2 * 1 + 2 = 5`
- attenzione agli argomenti con effetti collaterali: `QUADRATO(i++)` incrementa due volte
- spesso è meglio una funzione `static inline`

Macro predefinite utili: `__LINE__`, `__FILE__`.

# Esempio
```c
#define MIN(a, b) ((a) < (b) ? (a) : (b))
#define LUNGHEZZA(arr) (sizeof(arr) / sizeof((arr)[0]))
```

# Esercizio
Le macro hanno dei bug dovuti alla sostituzione di testo. Correggile.

# Codice
```c
#define DOPPIO(x) x + x
#define CUBO(x) (x * x * x)
#define MEDIA(a, b) (a + b) / 2
#define LUNGHEZZA(arr) (sizeof(arr) / sizeof(arr[0]))
```

# Test
```c
eq_int("doppio in un prodotto", 3 * DOPPIO(2), 12);
eq_int("cubo di una somma", CUBO(1 + 1), 8);
eq_int("media divisa", 100 / MEDIA(2, 8), 20);
int v[7];
eq_int("lunghezza", (int)LUNGHEZZA(v), 7);
```

# Suggerimenti
1. `3 * DOPPIO(2)` diventa `3 * 2 + 2`: servono parentesi attorno a tutta la macro.
2. `CUBO(1 + 1)` diventa `(1 + 1 * 1 + 1 * 1 + 1)`: servono parentesi attorno a ogni `x`.
3. `MEDIA` deve essere tutta tra parentesi: `((a) + (b)) / 2` va racchiusa ancora.

# Soluzione
```c
#define DOPPIO(x) ((x) + (x))
#define CUBO(x) ((x) * (x) * (x))
#define MEDIA(a, b) (((a) + (b)) / 2)
#define LUNGHEZZA(arr) (sizeof(arr) / sizeof((arr)[0]))
```
