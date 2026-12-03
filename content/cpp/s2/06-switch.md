---
title: "Scegliere tra tanti: switch"
type: code
xp: 25
---

# Spiegazione
`switch` confronta un intero o un carattere con dei casi; senza `break` si "cade" nel caso dopo:

```cpp
switch (giorno) {
    case 6:
    case 7:
        return "weekend";
    default:
        return "feriale";
}
```

# Esempio
```cpp
char c = 'b';
switch (c) {
    case 'a': std::cout << "A\n"; break;
    default: std::cout << "?\n";
}
```

# Esercizio
Completa `int valore(char rarita)` con uno `switch`: `'c'` (comune) → 1, `'r'` (raro) → 5, `'e'` o `'l'` → 20, altrimenti 0.

# Codice
```cpp
#include <iostream>

int valore(char rarita) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << valore('r') << '\n';
    return 0;
}
```

# Test
```cpp
eq("comune", valore('c'), 1);
eq("raro", valore('r'), 5);
eq("leggendario", valore('l'), 20);
eq("altro", valore('x'), 0);
```

# Suggerimenti
1. Più `case` di fila condividono il codice.
2. Con `return` non serve `break`.

# Soluzione
```cpp
#include <iostream>

int valore(char rarita) {
    switch (rarita) {
        case 'c':
            return 1;
        case 'r':
            return 5;
        case 'e':
        case 'l':
            return 20;
        default:
            return 0;
    }
}

int main() {
    std::cout << valore('r') << '\n';
    return 0;
}
```
