---
title: "Stesso nome, tipi diversi: overloading"
type: code
xp: 25
---

# Spiegazione
In C++ più funzioni possono avere lo **stesso nome** se i parametri sono diversi: il compilatore sceglie quella giusta (*overloading*).

```cpp
int doppio(int x) { return x * 2; }
std::string doppio(std::string s) { return s + s; }

doppio(4);        // 8
doppio("ah");     // "ahah"
```

# Esempio
```cpp
double area(double r) { return 3.14 * r * r; }
double area(double b, double h) { return b * h; }
```

# Esercizio
Scrivi tre versioni di `descrivi`: `std::string descrivi(int n)` → `"intero 5"`, `std::string descrivi(double d)` → `"decimale"` e `std::string descrivi(bool b)` → `"vero"` o `"falso"`.

# Codice
```cpp
#include <iostream>
#include <string>

// scrivi qui le tre funzioni descrivi

int main() {
    std::cout << "overloading\n";
    return 0;
}
```

# Test
```cpp
eq("int", descrivi(5), std::string("intero 5"));
eq("double", descrivi(2.5), std::string("decimale"));
eq("bool", descrivi(true), std::string("vero"));
eq("falso", descrivi(false), std::string("falso"));
```

# Suggerimenti
1. Tre funzioni con lo stesso nome e parametri di tipo diverso.
2. `std::to_string(n)` per l'intero.

# Soluzione
```cpp
#include <iostream>
#include <string>

std::string descrivi(int n) {
    return "intero " + std::to_string(n);
}

std::string descrivi(double d) {
    return "decimale";
}

std::string descrivi(bool b) {
    return b ? "vero" : "falso";
}

int main() {
    std::cout << descrivi(5) << '\n';
    return 0;
}
```
