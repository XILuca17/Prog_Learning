---
title: "Caratteri e stringhe"
type: code
xp: 25
---

# Spiegazione
Un `char` è un singolo carattere, tra apici: `'a'`. In realtà è un piccolo numero (il codice ASCII), quindi si può fare aritmetica: `'a' + 1` è `'b'`.

Una **stringa** è un array di `char` che finisce con il carattere speciale `'\0'` (il terminatore):

```c
char nome[] = "Ada";   // {'A', 'd', 'a', '\0'}: 4 char
printf("%c\n", nome[0]);   // %c stampa un char
```

# Esempio
```c
char c = 'A';
printf("%c %d\n", c, c);
```

# Esercizio
Scrivi `char successivo(char c)`: la lettera dopo (`'a'` → `'b'`), ma dopo `'z'` torna `'a'`.

# Codice
```c
#include <stdio.h>

char successivo(char c) {
    // scrivi qui
    return '?';
}

int main(void) {
    printf("%c\n", successivo('a'));
    return 0;
}
```

# Test
```c
eq_int("a", successivo('a'), 'b');
eq_int("m", successivo('m'), 'n');
eq_int("z", successivo('z'), 'a');
```

# Suggerimenti
1. Caso speciale: `if (c == 'z') return 'a';`
2. Altrimenti `c + 1`.

# Soluzione
```c
#include <stdio.h>

char successivo(char c) {
    if (c == 'z') return 'a';
    return c + 1;
}

int main(void) {
    printf("%c\n", successivo('a'));
    return 0;
}
```
