---
title: "Il primo programma"
type: code
xp: 25
---

# Spiegazione
Un programma C parte dalla funzione `main`. Per stampare si usa `printf`, che sta nella libreria `stdio.h`. A capo **non** si va da soli: serve `\n`.

```c
#include <stdio.h>

int main(void) {
    printf("Ciao!\n");
    return 0;
}
```

Ogni istruzione finisce con `;`. `return 0` dice "tutto bene".

# Esempio
```c
printf("Benvenuto in PixelCode\n");
```

# Esercizio
Stampa due righe: `Ciao, mondo!` e poi `Compilato!`

# Codice
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Output atteso
```
Ciao, mondo!
Compilato!
```

# Suggerimenti
1. Due `printf`, ognuno con `\n` alla fine.
2. Attenzione a maiuscole e punteggiatura.

# Soluzione
```c
#include <stdio.h>

int main(void) {
    printf("Ciao, mondo!\n");
    printf("Compilato!\n");
    return 0;
}
```
