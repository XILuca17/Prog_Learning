---
title: "Vero o falso: bool"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```cpp
int vite = 0;
bool sconfitto = vite == 0;   // true
```

# Esempio
```cpp
std::cout << std::boolalpha << (5 > 3) << '\n';
```

# Esercizio
Completa `bool sconfitto(int vite)`: vero se le vite sono 0 o meno.

# Codice
```cpp
#include <iostream>

bool sconfitto(int vite) {
    // scrivi qui
    return false;
}

int main() {
    std::cout << sconfitto(0) << '\n';
    return 0;
}
```

# Test
```cpp
eq("0 vite", sconfitto(0), true);
eq("3 vite", sconfitto(3), false);
eq("-1", sconfitto(-1), true);
```

# Suggerimenti
1. `return vite <= 0;`
2. Il confronto è già un `bool`.

# Soluzione
```cpp
#include <iostream>

bool sconfitto(int vite) {
    return vite <= 0;
}

int main() {
    std::cout << sconfitto(0) << '\n';
    return 0;
}
```
