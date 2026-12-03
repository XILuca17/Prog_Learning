---
title: "Uno tra più tipi: variant"
type: code
xp: 25
---

# Spiegazione
Uno `std::variant<A, B>` (da `<variant>`) contiene **uno** tra più tipi. `std::holds_alternative<T>(v)` dice quale c'è, `std::get<T>(v)` lo estrae:

```cpp
std::variant<int, std::string> v = 42;
v = std::string("ciao");
if (std::holds_alternative<std::string>(v)) {
    std::cout << std::get<std::string>(v);
}
```

# Esempio
```cpp
std::variant<int, double> n = 2.5;
std::cout << std::holds_alternative<double>(n) << '\n';
```

# Esercizio
Scrivi `int peso(const std::variant<int, std::string, bool> &v)`: per un `int` il valore, per una stringa la lunghezza, per un `bool` 1 o 0.

# Codice
```cpp
#include <iostream>
#include <string>
#include <variant>

int peso(const std::variant<int, std::string, bool> &v) {
    // scrivi qui
    return -1;
}

int main() {
    std::cout << peso(std::string("ciao")) << '\n';
    return 0;
}
```

# Test
```cpp
eq("int", peso(7), 7);
eq("string", peso(std::string("ciao")), 4);
eq("vero", peso(true), 1);
eq("falso", peso(false), 0);
```

# Suggerimenti
1. Controlla con `std::holds_alternative<int>(v)`.
2. Estrai con `std::get<int>(v)`.

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <variant>

int peso(const std::variant<int, std::string, bool> &v) {
    if (std::holds_alternative<int>(v)) return std::get<int>(v);
    if (std::holds_alternative<std::string>(v)) return std::get<std::string>(v).size();
    return std::get<bool>(v) ? 1 : 0;
}

int main() {
    std::cout << peso(std::string("ciao")) << '\n';
    return 0;
}
```
