---
title: "Template di funzione"
type: code
xp: 25
---

# Spiegazione
Un **template** è una funzione "con il tipo come parametro": il compilatore ne crea una versione per ogni tipo usato.

```cpp
template <typename T>
T massimo(T a, T b) {
    return a > b ? a : b;
}
massimo(3, 9);            // int
massimo(2.5, 1.0);        // double
massimo<std::string>("a", "b");
```

# Esempio
```cpp
template <typename T>
T primo(const std::vector<T> &v) { return v[0]; }
```

# Esercizio
Scrivi `template <typename T> int conta(const std::vector<T> &v, const T &x)` e `template <typename T> std::vector<T> ripeti(const T &x, int n)`.

# Codice
```cpp
#include <iostream>
#include <string>
#include <vector>

// scrivi qui i template conta e ripeti

int main() {
    std::cout << "template\n";
    return 0;
}
```

# Test
```cpp
eq("int", conta(std::vector<int>{1, 2, 1, 1}, 1), 3);
eq("string", conta(std::vector<std::string>{"a", "b"}, std::string("c")), 0);
eq("ripeti", ripeti(std::string("ah"), 3), std::vector<std::string>{"ah", "ah", "ah"});
eq("ripeti int", ripeti(7, 2), std::vector<int>{7, 7});
```

# Suggerimenti
1. `template <typename T>` prima della funzione.
2. `std::vector<T>(n, x)` crea n copie di x.

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <vector>

template <typename T>
int conta(const std::vector<T> &v, const T &x) {
    int c = 0;
    for (const T &e : v) if (e == x) c++;
    return c;
}

template <typename T>
std::vector<T> ripeti(const T &x, int n) {
    return std::vector<T>(n, x);
}

int main() {
    std::cout << conta(std::vector<int>{1, 2, 1}, 1) << '\n';
    return 0;
}
```
