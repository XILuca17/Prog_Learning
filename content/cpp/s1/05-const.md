---
title: "Costanti: const e constexpr"
type: code
xp: 25
---

# Spiegazione
`const` rende una variabile non modificabile. `constexpr` va oltre: il valore è calcolato **mentre si compila**.

```cpp
const int vita_max = 100;
constexpr int secondi_giorno = 24 * 60 * 60;
```

# Esempio
```cpp
constexpr double pi = 3.14159;
std::cout << 2 * pi << '\n';
```

# Esercizio
Dichiara `constexpr int SECONDI_ORA = 3600;` e completa `int secondi(int ore, int minuti)`.

# Codice
```cpp
#include <iostream>

int secondi(int ore, int minuti) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << secondi(1, 30) << '\n';
    return 0;
}
```

# Test
```cpp
eq("costante", SECONDI_ORA, 3600);
eq("1h30", secondi(1, 30), 5400);
eq("0h1", secondi(0, 1), 60);
```

# Suggerimenti
1. `constexpr int SECONDI_ORA = 3600;` fuori dalle funzioni.
2. Un minuto sono 60 secondi.

# Soluzione
```cpp
#include <iostream>

constexpr int SECONDI_ORA = 3600;

int secondi(int ore, int minuti) {
    return ore * SECONDI_ORA + minuti * 60;
}

int main() {
    std::cout << secondi(1, 30) << '\n';
    return 0;
}
```
