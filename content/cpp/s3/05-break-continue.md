---
title: "break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro dopo

# Esempio
```cpp
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) continue;
    if (i > 7) break;
    std::cout << i << ' ';
}
```

# Esercizio
Completa `int primo_multiplo(std::vector<int> v, int k)`: il primo multiplo di k, oppure -1. Usa `break` (o `return`) appena lo trovi.

# Codice
```cpp
#include <iostream>
#include <vector>

int primo_multiplo(std::vector<int> v, int k) {
    // scrivi qui
    return 0;
}

int main() {
    std::cout << primo_multiplo({3, 14, 21}, 7) << '\n';
    return 0;
}
```

# Test
```cpp
eq("multiplo di 7", primo_multiplo({3, 14, 21}, 7), 14);
eq("nessuno", primo_multiplo({1, 2, 4}, 3), -1);
```

# Suggerimenti
1. Salva il numero e poi `break`.
2. Parti da `trovato = -1`.

# Soluzione
```cpp
#include <iostream>
#include <vector>

int primo_multiplo(std::vector<int> v, int k) {
    int trovato = -1;
    for (int x : v) {
        if (x % k == 0) {
            trovato = x;
            break;
        }
    }
    return trovato;
}

int main() {
    std::cout << primo_multiplo({3, 14, 21}, 7) << '\n';
    return 0;
}
```
