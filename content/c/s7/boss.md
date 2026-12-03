---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

# Esempio
```c
#include <stdio.h>

int main(void) {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```c
#include <ctype.h>
#include <stdio.h>
#include <string.h>

// scrivi qui le funzioni

int main(void) {
    printf("pergamene\n");
    return 0;
}
```

# Fase 1
Scrivi `void rovescia(char *s)`: rovescia la stringa sul posto.

# Test 1
```c
char s[] = "pixel";
rovescia(s);
eq_str("pixel", s, "lexip");
char v[] = "";
rovescia(v);
eq_str("vuota", v, "");
```

# Suggerimenti 1
1. Usa `strlen` e scambia `s[i]` con `s[n - 1 - i]`.
2. Solo fino a metà.

# Fase 2
Scrivi `int palindroma(const char *s)`: 1 se si legge uguale al contrario ignorando maiuscole e spazi.

# Test 2
```c
eq_int("Anna", palindroma("Anna"), 1);
eq_int("frase", palindroma("I topi non avevano nipoti"), 1);
eq_int("no", palindroma("pixel"), 0);
```

# Suggerimenti 2
1. Due indici, uno dall'inizio e uno dalla fine.
2. Salta gli spazi con `isspace` e confronta con `tolower`.

# Fase 3
Scrivi `int conta_parole(const char *s)`: le parole separate da uno o più spazi.

# Test 3
```c
eq_int("tre", conta_parole("il drago rosso"), 3);
eq_int("spazi", conta_parole("  ciao   mondo "), 2);
eq_int("vuota", conta_parole(""), 0);
```

# Suggerimenti 3
1. Conta quando passi da spazio a non-spazio.
2. Una variabile "dentro una parola".

# Suggerimenti
1. Usa `strlen` e scambia `s[i]` con `s[n - 1 - i]`.
2. Solo fino a metà.

# Soluzione
```c
#include <ctype.h>
#include <stdio.h>
#include <string.h>

void rovescia(char *s) {
    int n = strlen(s);
    for (int i = 0; i < n / 2; i++) {
        char t = s[i];
        s[i] = s[n - 1 - i];
        s[n - 1 - i] = t;
    }
}

int palindroma(const char *s) {
    int i = 0, j = strlen(s) - 1;
    while (i < j) {
        if (isspace((unsigned char)s[i])) { i++; continue; }
        if (isspace((unsigned char)s[j])) { j--; continue; }
        if (tolower((unsigned char)s[i]) != tolower((unsigned char)s[j])) return 0;
        i++;
        j--;
    }
    return 1;
}

int conta_parole(const char *s) {
    int n = 0, dentro = 0;
    for (int i = 0; s[i]; i++) {
        if (isspace((unsigned char)s[i])) dentro = 0;
        else if (!dentro) {
            dentro = 1;
            n++;
        }
    }
    return n;
}

int main(void) {
    printf("%d\n", conta_parole("il drago rosso"));
    return 0;
}
```
