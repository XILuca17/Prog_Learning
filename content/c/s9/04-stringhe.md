---
title: "Stringhe dinamiche"
type: code
xp: 25
---

# Spiegazione
Per creare una stringa nuova bisogna ricordarsi del posto per il `'\0'`: `strlen(s) + 1` byte.

```c
char *copia(const char *s) {
    char *r = malloc(strlen(s) + 1);
    if (r) strcpy(r, s);
    return r;
}
```

# Esempio
```c
char *s = malloc(6);
strcpy(s, "ciao!");
printf("%s\n", s);
free(s);
```

# Esercizio
Scrivi `char *ripeti(const char *s, int volte)`: una nuova stringa con `s` ripetuta `volte` volte.

# Codice
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *ripeti(const char *s, int volte) {
    // scrivi qui
    return NULL;
}

int main(void) {
    char *r = ripeti("ah", 3);
    if (r) printf("%s\n", r);
    free(r);
    return 0;
}
```

# Test
```c
char *r = ripeti("ah", 3);
eq_str("ahahah", r, "ahahah");
free(r);
r = ripeti("x", 0);
eq_str("zero volte", r, "");
free(r);
```

# Suggerimenti
1. Servono `strlen(s) * volte + 1` byte.
2. Parti da una stringa vuota (`r[0] = '\0'`) e usa `strcat`.

# Soluzione
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *ripeti(const char *s, int volte) {
    size_t n = strlen(s);
    char *r = malloc(n * volte + 1);
    if (r == NULL) return NULL;
    r[0] = '\0';
    for (int i = 0; i < volte; i++) strcat(r, s);
    return r;
}

int main(void) {
    char *r = ripeti("ah", 3);
    printf("%s\n", r);
    free(r);
    return 0;
}
```
