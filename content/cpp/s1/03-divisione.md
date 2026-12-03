---
title: "Divisione intera e double"
type: code
xp: 25
---

# Spiegazione
Tra due `int`, `/` è una divisione **intera** e `%` dà il resto. Per avere la virgola serve un `double`; la conversione si fa con `static_cast<double>(x)`:

```cpp
int a = 7, b = 2;
a / b                          // 3
a % b                          // 1
static_cast<double>(a) / b     // 3.5
```

# Esempio
```cpp
std::cout << 17 / 5 << " " << 17 % 5 << " " << 17 / 5.0 << '\n';
```

# Esercizio
Completa `double media(int a, int b)`: la media con la virgola.

# Codice
```cpp
#include <iostream>

double media(int a, int b) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << media(3, 4) << '\n';
    return 0;
}
```

# Test
```cpp
eq("3 e 4", media(3, 4), 3.5);
eq("2 e 4", media(2, 4), 3.0);
```

# Suggerimenti
1. `static_cast<double>(a + b) / 2`
2. Oppure dividi per `2.0`.

# Soluzione
```cpp
#include <iostream>

double media(int a, int b) {
    return static_cast<double>(a + b) / 2;
}

int main() {
    std::cout << media(3, 4) << '\n';
    return 0;
}
```
