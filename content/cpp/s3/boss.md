---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

# Esempio
```cpp
#include <iostream>

int main() {
    // scrivi qui
    return 0;
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```cpp
#include <iostream>
#include <string>
#include <vector>

// scrivi qui le funzioni

int main() {
    std::cout << "la torre\n";
    return 0;
}
```

# Fase 1
Scrivi `long long fattoriale(int n)`.

# Test 1
```cpp
eq("5!", fattoriale(5), 120LL);
eq("0!", fattoriale(0), 1LL);
eq("15!", fattoriale(15), 1307674368000LL);
```

# Suggerimenti 1
1. Accumulatore che parte da 1.
2. `for (int i = 2; i <= n; i++)`

# Fase 2
Scrivi `std::vector<int> pari_fino(int n)`: i pari da 2 a n.

# Test 2
```cpp
eq("fino a 10", pari_fino(10), std::vector<int>{2, 4, 6, 8, 10});
eq("fino a 1", pari_fino(1).size(), size_t(0));
```

# Suggerimenti 2
1. `for (int i = 2; i <= n; i += 2)`
2. `push_back`

# Fase 3
Scrivi `std::string quadrato(int n)`: n righe di n `#` separate da `"\n"` (senza a capo finale).

# Test 3
```cpp
eq("2", quadrato(2), std::string("##\n##"));
eq("0", quadrato(0), std::string(""));
```

# Suggerimenti 3
1. `std::string(n, '#')` crea n cancelletti.
2. Aggiungi `"\n"` solo tra le righe.

# Suggerimenti
1. Accumulatore che parte da 1.
2. `for (int i = 2; i <= n; i++)`

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <vector>

long long fattoriale(int n) {
    long long r = 1;
    for (int i = 2; i <= n; i++) r *= i;
    return r;
}

std::vector<int> pari_fino(int n) {
    std::vector<int> r;
    for (int i = 2; i <= n; i += 2) r.push_back(i);
    return r;
}

std::string quadrato(int n) {
    std::string s;
    for (int r = 0; r < n; r++) {
        if (r > 0) s += "\n";
        s += std::string(n, '#');
    }
    return s;
}

int main() {
    std::cout << quadrato(3) << '\n';
    return 0;
}
```
