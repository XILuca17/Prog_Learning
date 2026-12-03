---
title: "Modificare una stringa sul posto"
type: code
xp: 25
---

# Spiegazione
Una stringa in un array (`char s[] = "ciao";`) si può modificare carattere per carattere. Attenzione: un testo scritto direttamente (`"ciao"`) passato come `char *` **non** si può modificare!

```c
char s[] = "ciao";
s[0] = 'C';      // "Ciao"
```

# Esempio
```c
char s[] = "gatto";
s[0] = 'p';
printf("%s\n", s);
```

# Esercizio
Scrivi `void titolo(char *s)`: mette in maiuscolo la prima lettera di ogni parola e in minuscolo le altre (`"il DRAGO rosso"` → `"Il Drago Rosso"`).

# Codice
```c
#include <ctype.h>
#include <stdio.h>

void titolo(char *s) {
    // scrivi qui
}

int main(void) {
    char s[] = "il DRAGO rosso";
    titolo(s);
    printf("%s\n", s);
    return 0;
}
```

# Test
```c
char a[] = "il DRAGO rosso";
titolo(a);
eq_str("frase", a, "Il Drago Rosso");
char b[] = "  bit  farm";
titolo(b);
eq_str("spazi", b, "  Bit  Farm");
```

# Suggerimenti
1. Una variabile `inizio` dice se sei all'inizio di una parola.
2. Dopo uno spazio, `inizio = 1`.

# Soluzione
```c
#include <ctype.h>
#include <stdio.h>

void titolo(char *s) {
    int inizio = 1;
    for (int i = 0; s[i]; i++) {
        unsigned char c = s[i];
        if (isspace(c)) {
            inizio = 1;
        } else {
            s[i] = inizio ? toupper(c) : tolower(c);
            inizio = 0;
        }
    }
}

int main(void) {
    char s[] = "il DRAGO rosso";
    titolo(s);
    printf("%s\n", s);
    return 0;
}
```
