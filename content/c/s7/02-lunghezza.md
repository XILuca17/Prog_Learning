---
title: "Lunghezza a mano"
type: code
xp: 25
---

# Spiegazione
Per sapere quanto è lunga una stringa si contano i caratteri fino al `'\0'`. Una stringa passata a una funzione è un `const char *`:

```c
for (int i = 0; s[i] != '\0'; i++) {
    ...
}
```

# Esempio
```c
const char *s = "pixel";
int i = 0;
while (s[i] != '\0') i++;
printf("%d\n", i);
```

# Esercizio
Scrivi `int conta_char(const char *s, char c)`: quante volte compare il carattere c (senza usare librerie).

# Codice
```c
#include <stdio.h>

int conta_char(const char *s, char c) {
    // scrivi qui
    return -1;
}

int main(void) {
    printf("%d\n", conta_char("banana", 'a'));
    return 0;
}
```

# Test
```c
eq_int("banana", conta_char("banana", 'a'), 3);
eq_int("nessuna", conta_char("ciao", 'z'), 0);
eq_int("vuota", conta_char("", 'a'), 0);
```

# Suggerimenti
1. Scorri finché `s[i] != '\0'`.
2. Confronta `s[i] == c`.

# Soluzione
```c
#include <stdio.h>

int conta_char(const char *s, char c) {
    int n = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] == c) n++;
    }
    return n;
}

int main(void) {
    printf("%d\n", conta_char("banana", 'a'));
    return 0;
}
```
