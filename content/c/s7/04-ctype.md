---
title: "Lettere, cifre, maiuscole: ctype.h"
type: code
xp: 25
---

# Spiegazione
`ctype.h` riconosce e trasforma i caratteri:

```c
isdigit('7')   // vero
isalpha('x')   // vero
isspace(' ')   // vero
toupper('a')   // 'A'
tolower('Q')   // 'q'
```

# Esempio
```c
printf("%c%c\n", toupper('o'), toupper('k'));
```

# Esercizio
Scrivi `int conta_cifre(const char *s)`: quante cifre contiene il testo.

# Codice
```c
#include <ctype.h>
#include <stdio.h>

int conta_cifre(const char *s) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", conta_cifre("R2-D2"));
    return 0;
}
```

# Test
```c
eq_int("R2-D2", conta_cifre("R2-D2"), 2);
eq_int("data", conta_cifre("3/12/2026"), 7);
eq_int("nessuna", conta_cifre("ciao"), 0);
```

# Suggerimenti
1. `if (isdigit(s[i])) n++;`
2. `s[i]` da solo è vero finché non arriva il `\0`.

# Soluzione
```c
#include <ctype.h>
#include <stdio.h>

int conta_cifre(const char *s) {
    int n = 0;
    for (int i = 0; s[i]; i++) {
        if (isdigit((unsigned char)s[i])) n++;
    }
    return n;
}

int main(void) {
    printf("%d\n", conta_cifre("R2-D2"));
    return 0;
}
```
