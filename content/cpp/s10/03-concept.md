---
title: "Vincoli sui tipi: concept"
type: code
xp: 25
---

# Spiegazione
Un **concept** (C++20) dice che cosa deve saper fare un tipo per usare un template. Se il tipo non va bene, l'errore è chiaro. Molti sono già pronti in `<concepts>`:

```cpp
template <std::integral T>      // solo interi
bool pari(T x) { return x % 2 == 0; }

template <typename T>
concept Misurabile = requires(T x) { x.size(); };   // un concept fatto da te
```

# Esempio
```cpp
template <std::floating_point T>
T meta(T x) { return x / 2; }
```

# Esercizio
Scrivi `template <std::integral T> T somma_cifre(T n)` (n ≥ 0) e il concept `Misurabile` (ha `.size()`) con `template <Misurabile T> bool vuoto(const T &x)`.

# Codice
```cpp
#include <concepts>
#include <iostream>
#include <string>
#include <vector>

// scrivi qui somma_cifre, il concept Misurabile e vuoto

int main() {
    std::cout << "concept\n";
    return 0;
}
```

# Test
```cpp
eq("int", somma_cifre(2024), 8);
eq("long long", somma_cifre(999999999999LL), 108LL);
eq("string vuota", vuoto(std::string("")), true);
eq("vector pieno", vuoto(std::vector<int>{1}), false);
check("concept", Misurabile<std::string> && !Misurabile<int>, "string è Misurabile, int no");
```

# Suggerimenti
1. `template <std::integral T>` al posto di `template <typename T>`.
2. `concept Misurabile = requires(T x) { x.size(); };`

# Soluzione
```cpp
#include <concepts>
#include <iostream>
#include <string>
#include <vector>

template <std::integral T>
T somma_cifre(T n) {
    T s = 0;
    while (n > 0) {
        s += n % 10;
        n /= 10;
    }
    return s;
}

template <typename T>
concept Misurabile = requires(T x) { x.size(); };

template <Misurabile T>
bool vuoto(const T &x) {
    return x.size() == 0;
}

int main() {
    std::cout << somma_cifre(2024) << '\n';
    return 0;
}
```
