---
title: "La libreria string.h"
type: code
xp: 25
---

# Spiegazione
`string.h` ha le funzioni pronte per le stringhe:

| | |
|---|---|
| `strlen(s)` | lunghezza (senza `\0`) |
| `strcmp(a, b)` | 0 se uguali, <0 o >0 secondo l'ordine alfabetico |
| `strcpy(dest, src)` | copia |
| `strcat(dest, src)` | aggiunge in fondo |

`dest` deve essere un array **abbastanza grande**!

# Esempio
```c
char s[20] = "Ciao";
strcat(s, ", Ada");
printf("%s (%zu)\n", s, strlen(s));
```

# Esercizio
Scrivi `void saluto(char *dest, const char *nome)`: scrive in `dest` il testo `Ciao, NOME!` con `strcpy` e `strcat`.

# Codice
```c
#include <stdio.h>
#include <string.h>

void saluto(char *dest, const char *nome) {
    // scrivi qui
}

int main(void) {
    char b[50];
    saluto(b, "Ada");
    printf("%s\n", b);
    return 0;
}
```

# Test
```c
char b[50];
saluto(b, "Ada");
eq_str("Ada", b, "Ciao, Ada!");
saluto(b, "Bob");
eq_str("Bob", b, "Ciao, Bob!");
```

# Suggerimenti
1. Prima `strcpy(dest, "Ciao, ");`
2. Poi due `strcat`.

# Soluzione
```c
#include <stdio.h>
#include <string.h>

void saluto(char *dest, const char *nome) {
    strcpy(dest, "Ciao, ");
    strcat(dest, nome);
    strcat(dest, "!");
}

int main(void) {
    char b[50];
    saluto(b, "Ada");
    printf("%s\n", b);
    return 0;
}
```
