---
title: Stringhe e string.h
type: fill
xp: 30
---

# Spiegazione
In C una stringa è un array di `char` che termina con il carattere `'\0'`. La libreria `<string.h>` offre:

| Funzione | Cosa fa |
|---|---|
| `strlen(s)` | lunghezza (senza `'\0'`) |
| `strcpy(dest, src)` / `strncpy` | copia |
| `strcat(dest, src)` | accoda |
| `strcmp(a, b)` | confronta: 0 se uguali, <0 o >0 per l'ordine |
| `strchr(s, c)` | puntatore al primo carattere `c` (o `NULL`) |
| `strstr(s, sub)` | puntatore alla prima sottostringa |

Attenzione: la destinazione deve essere **abbastanza grande**, altrimenti si scrive oltre l'array (buffer overflow). `snprintf(buf, sizeof buf, ...)` è il modo sicuro per comporre stringhe.

# Esempio
```c
char saluto[32];
snprintf(saluto, sizeof saluto, "Ciao %s, livello %d", "Ada", 3);
```

# Esercizio
Completa le funzioni:

- `conta_char(s, c)` → quante volte compare il carattere `c`
- `maiuscolo(s)` → trasforma la stringa in maiuscolo **sul posto**
- `componi(buf, n, nome, punti)` → scrive in `buf` il testo `"nome: punti pt"` in modo sicuro

# Codice
```c
#include <string.h>
#include <ctype.h>
#include <stdio.h>

int conta_char(const char *s, char c) {
    int n = 0;
    for (int i = 0; s[i] != ___; i++) {
        if (s[i] == c) n++;
    }
    return n;
}

void maiuscolo(char *s) {
    for (; *s; s++) {
        *s = ___((unsigned char)*s);
    }
}

void componi(char *buf, size_t n, const char *nome, int punti) {
    ___(buf, n, "%s: %d pt", nome, punti);
}
```

# Test
```c
eq_int("conta", conta_char("banana", 'a'), 3);
eq_int("nessuna", conta_char("ciao", 'z'), 0);
char s[] = "Pixel 8";
maiuscolo(s);
eq_str("maiuscolo", s, "PIXEL 8");
char buf[32];
componi(buf, sizeof buf, "Ada", 90);
eq_str("componi", buf, "Ada: 90 pt");
char piccolo[6];
componi(piccolo, sizeof piccolo, "Lunghissimo", 1);
eq_int("nessun overflow", (int)strlen(piccolo), 5);
```

# Suggerimenti
1. La fine della stringa è il carattere `'\0'`.
2. La funzione che rende maiuscolo un carattere è `toupper`.
3. Per scrivere in modo sicuro in un buffer si usa `snprintf`.

# Soluzione
```c
#include <string.h>
#include <ctype.h>
#include <stdio.h>

int conta_char(const char *s, char c) {
    int n = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] == c) n++;
    }
    return n;
}

void maiuscolo(char *s) {
    for (; *s; s++) {
        *s = toupper((unsigned char)*s);
    }
}

void componi(char *buf, size_t n, const char *nome, int punti) {
    snprintf(buf, n, "%s: %d pt", nome, punti);
}
```
