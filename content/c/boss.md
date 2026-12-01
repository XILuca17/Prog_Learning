---
title: "Boss: il cifrario del castello"
type: boss
xp: 100
---

# Spiegazione
Le porte del castello si aprono solo con messaggi cifrati. Dovrai lavorare con **stringhe** in C, che sono array di `char` terminati dal carattere speciale `'\0'`.

```c
char parola[] = "ciao";   // in memoria: 'c' 'i' 'a' 'o' '\0'
```

- `strlen(s)` (da `<string.h>`) dà la lunghezza
- un `char` è un piccolo numero: `'a' + 1` è `'b'`
- `isupper(c)`, `islower(c)`, `isalpha(c)` (da `<ctype.h>`) dicono che tipo di carattere è

# Esempio
```c
#include <ctype.h>
void maiuscolo(char *s) {
    for (int i = 0; s[i] != '\0'; i++) s[i] = toupper(s[i]);
}
```

# Esercizio
Scrivi tre funzioni:

1. `void cesare(char *s, int k)` → sposta ogni **lettera** di `k` posizioni nell'alfabeto, ricominciando dall'inizio dopo la z (cifrario di Cesare). Mantieni maiuscole e minuscole; gli altri caratteri restano uguali. `k` è tra 0 e 25.
2. `int conta_vocali(const char *s)` → quante vocali (a, e, i, o, u, maiuscole o minuscole)
3. `int palindroma(const char *s)` → 1 se la stringa si legge uguale al contrario, 0 altrimenti

# Codice
```c
#include <string.h>
#include <ctype.h>

void cesare(char *s, int k) {
}

int conta_vocali(const char *s) {
    return 0;
}

int palindroma(const char *s) {
    return 0;
}
```

# Fase 1
Scrivi `cesare(s, k)`: sposta ogni lettera di `k` posizioni, ricominciando dopo la z.

# Test 1
```c
char m1[] = "abc";
cesare(m1, 1);
eq_str("abc +1", m1, "bcd");
char m2[] = "Xyz, Ciao!";
cesare(m2, 3);
eq_str("ricomincia dopo la z", m2, "Abc, Fldr!");
char m3[] = "zz";
cesare(m3, 0);
eq_str("k = 0", m3, "zz");
```

# Fase 2
Scrivi `conta_vocali(s)`.

# Test 2
```c
eq_int("vocali in Castello", conta_vocali("Castello"), 3);
eq_int("vocali in AEIOU", conta_vocali("AEIOU"), 5);
eq_int("nessuna vocale", conta_vocali("xyz"), 0);
```

# Fase 3
Scrivi `palindroma(s)`.

# Test 3
```c
eq_int("radar", palindroma("radar"), 1);
eq_int("castello", palindroma("castello"), 0);
eq_int("stringa vuota", palindroma(""), 1);
```

# Suggerimenti
1. Per una minuscola: `s[i] = 'a' + (s[i] - 'a' + k) % 26;` e lo stesso con `'A'` per le maiuscole.
2. Per le vocali usa `tolower(s[i])` e confrontalo con `'a'`, `'e'`, `'i'`, `'o'`, `'u'` (oppure `strchr("aeiou", c)`).
3. Per la palindroma confronta `s[i]` con `s[n - 1 - i]` per `i` da 0 a metà.

# Soluzione
```c
#include <string.h>
#include <ctype.h>

void cesare(char *s, int k) {
    for (int i = 0; s[i] != '\0'; i++) {
        if (islower((unsigned char)s[i])) {
            s[i] = 'a' + (s[i] - 'a' + k) % 26;
        } else if (isupper((unsigned char)s[i])) {
            s[i] = 'A' + (s[i] - 'A' + k) % 26;
        }
    }
}

int conta_vocali(const char *s) {
    int n = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        char c = tolower((unsigned char)s[i]);
        if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') n++;
    }
    return n;
}

int palindroma(const char *s) {
    int n = strlen(s);
    for (int i = 0; i < n / 2; i++) {
        if (s[i] != s[n - 1 - i]) return 0;
    }
    return 1;
}
```
