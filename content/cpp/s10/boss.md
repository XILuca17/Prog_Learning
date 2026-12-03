---
title: "Boss: il Re dei template"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di C++ è generico in tutto.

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
#include <map>
#include <optional>
#include <string>
#include <vector>

// scrivi qui i template

int main() {
    std::cout << "il re attende\n";
    return 0;
}
```

# Fase 1
Scrivi `template <typename T> std::optional<T> massimo(const std::vector<T> &v)` (vuoto → `nullopt`).

# Test 1
```cpp
eq("int", massimo(std::vector<int>{3, 9, 2}).value_or(-1), 9);
eq("string", massimo(std::vector<std::string>{"b", "c", "a"}).value_or(""), std::string("c"));
check("vuoto", !massimo(std::vector<int>{}).has_value(), "con un vettore vuoto serve nullopt");
```

# Suggerimenti 1
1. Se `v.empty()` restituisci `std::nullopt`.
2. Altrimenti un ciclo che tiene il più grande.

# Fase 2
Scrivi il template di classe `Inventario<T>` con `void aggiungi(const T &x, int n = 1)`, `int quanti(const T &x) const` e `int totale() const`, usando una `std::map<T, int>` privata.

# Test 2
```cpp
Inventario<std::string> i;
i.aggiungi("pozione", 3);
i.aggiungi("spada");
i.aggiungi("pozione");
eq("pozioni", i.quanti("pozione"), 4);
eq("assente", i.quanti("arco"), 0);
eq("totale", i.totale(), 5);
```

# Suggerimenti 2
1. In `quanti` (che è `const`) usa `find` sulla map.
2. `totale` somma tutti i valori.

# Fase 3
Scrivi `template <typename T, typename F> auto trasforma(const std::vector<T> &v, F f)`: un vector con f applicata a ogni elemento (il tipo del risultato lo deduce il compilatore: `std::vector<decltype(f(v[0]))>`).

# Test 3
```cpp
auto l = trasforma(std::vector<std::string>{"re", "drago"}, [](const std::string &s) { return (int)s.size(); });
eq("lunghezze", l, std::vector<int>{2, 5});
auto d = trasforma(std::vector<int>{1, 2}, [](int x) { return x * 0.5; });
eq("metà", d, std::vector<double>{0.5, 1.0});
```

# Suggerimenti 3
1. `std::vector<decltype(f(v[0]))> r;`
2. `for (const auto &x : v) r.push_back(f(x));`

# Suggerimenti
1. Se `v.empty()` restituisci `std::nullopt`.
2. Altrimenti un ciclo che tiene il più grande.

# Soluzione
```cpp
#include <iostream>
#include <map>
#include <optional>
#include <string>
#include <vector>

template <typename T>
std::optional<T> massimo(const std::vector<T> &v) {
    if (v.empty()) return std::nullopt;
    T m = v[0];
    for (const T &x : v) if (x > m) m = x;
    return m;
}

template <typename T>
class Inventario {
    std::map<T, int> conti;

public:
    void aggiungi(const T &x, int n = 1) { conti[x] += n; }

    int quanti(const T &x) const {
        auto it = conti.find(x);
        return it == conti.end() ? 0 : it->second;
    }

    int totale() const {
        int t = 0;
        for (const auto &[k, n] : conti) t += n;
        return t;
    }
};

template <typename T, typename F>
auto trasforma(const std::vector<T> &v, F f) {
    std::vector<decltype(f(v[0]))> r;
    for (const auto &x : v) r.push_back(f(x));
    return r;
}

int main() {
    std::cout << massimo(std::vector<int>{3, 9}).value_or(0) << '\n';
    return 0;
}
```
