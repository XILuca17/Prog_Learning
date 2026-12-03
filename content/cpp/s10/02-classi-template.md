---
title: "Template di classe"
type: code
xp: 25
---

# Spiegazione
Anche le classi possono essere template: `std::vector<T>` stesso lo è!

```cpp
template <typename T>
class Scatola {
    T contenuto;
public:
    Scatola(T c) : contenuto(c) {}
    T apri() const { return contenuto; }
};
Scatola<int> s(42);
```

# Esempio
```cpp
template <typename T>
struct Coppia {
    T a, b;
    T somma() const { return a + b; }
};
```

# Esercizio
Scrivi il template di classe `Pila<T>` con `void metti(const T &x)`, `T togli()` (toglie e restituisce l'ultimo messo), `bool vuota() const` e `int quanti() const`, usando un `std::vector<T>` privato.

# Codice
```cpp
#include <iostream>
#include <string>
#include <vector>

// scrivi qui il template Pila

int main() {
    std::cout << "pile\n";
    return 0;
}
```

# Test
```cpp
Pila<int> p;
p.metti(1);
p.metti(2);
p.metti(3);
eq("quanti", p.quanti(), 3);
eq("ultimo", p.togli(), 3);
eq("poi", p.togli(), 2);
eq("non vuota", p.vuota(), false);
Pila<std::string> s;
s.metti("a");
eq("string", s.togli(), std::string("a"));
eq("vuota", s.vuota(), true);
```

# Suggerimenti
1. `template <typename T> class Pila { std::vector<T> dati; public: ... };`
2. In `togli` salva `dati.back()` prima di `pop_back()`.

# Soluzione
```cpp
#include <iostream>
#include <string>
#include <vector>

template <typename T>
class Pila {
    std::vector<T> dati;

public:
    void metti(const T &x) { dati.push_back(x); }

    T togli() {
        T x = dati.back();
        dati.pop_back();
        return x;
    }

    bool vuota() const { return dati.empty(); }
    int quanti() const { return dati.size(); }
};

int main() {
    Pila<int> p;
    p.metti(1);
    std::cout << p.quanti() << '\n';
    return 0;
}
```
