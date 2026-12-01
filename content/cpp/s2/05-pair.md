---
title: pair, tuple e optional
type: bug
xp: 35
---

# Spiegazione
Per restituire più valori o un valore "che potrebbe mancare":

```cpp
#include <utility>    // std::pair
#include <tuple>      // std::tuple
#include <optional>   // std::optional

std::pair<int, int> minmax_v(...);          // .first e .second
auto [mn, mx] = minmax_v(v);                // structured bindings

std::tuple<std::string, int, bool> t = {"Ada", 3, true};
std::get<1>(t);                             // 3

std::optional<int> trova(...) {
    if (...) return 42;
    return std::nullopt;                    // "nessun valore"
}
auto r = trova(...);
if (r) std::cout << *r;                     // oppure r.has_value(), r.value()
r.value_or(-1);                             // valore o un ripiego
```

`optional` è molto più chiaro dei vecchi valori speciali come -1.

# Esempio
```cpp
std::optional<int> indice_di(const std::vector<int>& v, int x) {
    for (size_t i = 0; i < v.size(); i++) if (v[i] == x) return (int)i;
    return std::nullopt;
}
```

# Esercizio
`min_max(v)` deve restituire la coppia (minimo, massimo) e `cerca_eta(nomi, eta, nome)` l'età della persona o "nessun valore". Correggi i bug.

# Codice
```cpp
#include <optional>
#include <string>
#include <utility>
#include <vector>

std::pair<int, int> min_max(const std::vector<int>& v) {
    int mn = 0, mx = 0;
    for (int x : v) {
        if (x < mn) mn = x;
        if (x > mx) mx = x;
    }
    return {mx, mn};
}

std::optional<int> cerca_eta(const std::vector<std::string>& nomi, const std::vector<int>& eta, const std::string& nome) {
    for (size_t i = 0; i < nomi.size(); i++) {
        if (nomi[i] == nome) return eta[i];
    }
    return 0;
}
```

# Test
```cpp
auto [mn, mx] = min_max({4, 9, 2, 7});
eq("minimo", mn, 2);
eq("massimo", mx, 9);
auto [mn2, mx2] = min_max({5, 8, 6});
eq("minimo positivo", mn2, 5);
auto [mn3, mx3] = min_max({-3, -8});
eq("massimo negativo", mx3, -3);
std::vector<std::string> nomi = {"Ada", "Bob"};
std::vector<int> eta = {36, 0};
eq("trovata", cerca_eta(nomi, eta, "Ada").value_or(-1), 36);
check("Bob ha 0 anni ma esiste", cerca_eta(nomi, eta, "Bob").has_value());
check("assente", !cerca_eta(nomi, eta, "Zoe").has_value(), "una persona inesistente deve dare nullopt");
```

# Suggerimenti
1. Inizializza `mn` e `mx` con il **primo elemento**, non con 0.
2. L'ordine della coppia restituita è (minimo, massimo).
3. Per dire "nessun valore" si restituisce `std::nullopt`, non 0.

# Soluzione
```cpp
#include <optional>
#include <string>
#include <utility>
#include <vector>

std::pair<int, int> min_max(const std::vector<int>& v) {
    int mn = v[0], mx = v[0];
    for (int x : v) {
        if (x < mn) mn = x;
        if (x > mx) mx = x;
    }
    return {mn, mx};
}

std::optional<int> cerca_eta(const std::vector<std::string>& nomi, const std::vector<int>& eta, const std::string& nome) {
    for (size_t i = 0; i < nomi.size(); i++) {
        if (nomi[i] == nome) return eta[i];
    }
    return std::nullopt;
}
```
