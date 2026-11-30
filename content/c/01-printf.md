---
title: Ciao da C
type: code
xp: 20
---

# Spiegazione
Un programma C ha sempre una funzione `main`, da cui parte l'esecuzione:

```c
#include <stdio.h>

int main(void) {
    printf("Ciao!\n");
    return 0;
}
```

- `#include <stdio.h>` porta le funzioni di input/output, come `printf`
- ogni istruzione finisce con `;`
- `\n` va a capo (printf **non** va a capo da solo)
- `return 0;` dice "tutto è andato bene"

`printf` usa dei **segnaposto**: `%d` per gli interi, `%f` per i decimali, `%s` per le stringhe, `%c` per un carattere.

# Esempio
```c
#include <stdio.h>

int main(void) {
    printf("Ho %d anni e mi chiamo %s\n", 52, "C");
    return 0;
}
```

# Esercizio
Scrivi un programma che stampi:

```output
Compilato con successo!
Il risultato è 21
```

Nella seconda riga il 21 deve essere calcolato come `3 * 7` usando `%d`.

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
Compilato con successo!
Il risultato è 21
```

# Suggerimenti
1. Ricorda il `\n` alla fine di ogni riga.
2. `printf("Il risultato è %d\n", 3 * 7);`

# Soluzione
```c
#include <stdio.h>

int main(void) {
    printf("Compilato con successo!\n");
    printf("Il risultato è %d\n", 3 * 7);
    return 0;
}
```
