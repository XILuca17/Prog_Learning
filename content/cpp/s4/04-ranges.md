---
title: string_view e ranges
type: code
xp: 40
---

# Spiegazione
**`std::string_view`** è una "finestra" su una stringa esistente: non copia nulla, è velocissima da passare e da tagliare.

```cpp
#include <string_view>
void saluta(std::string_view nome);       // accetta string, "letterali" e pezzi di stringhe
std::string_view s = "ciao mondo";
s.substr(0, 4);                           // "ciao", senza allocare
s.starts_with("ci");                      // C++20
```

Attenzione: la string_view non possiede i caratteri, quindi la stringa originale deve restare viva.

**Ranges (C++20)**: gli algoritmi accettano direttamente il contenitore, e le **viste** si concatenano con `|` in modo pigro:

```cpp
#include <ranges>
std::ranges::sort(v);
auto pari_al_quadrato = v
    | std::views::filter([](int x) { return x % 2 == 0; })
    | std::views::transform([](int x) { return x * x; });
for (int x : pari_al_quadrato) ...
std::views::iota(1, 6)     // 1 2 3 4 5
std::views::take(3), std::views::reverse ...
```

# Esempio
```cpp
for (int i : std::views::iota(0, 3) | std::views::reverse) std::cout << i;   // 210
```

# Esercizio
Scrivi:

1. `std::vector<std::string_view> dividi(std::string_view s, char sep)` → i pezzi tra i separatori (senza copiare)
2. `std::vector<int> quadrati_dispari(const std::vector<int>& v)` → i quadrati dei numeri dispari, usando `views::filter` e `views::transform`
3. `int somma_primi(const std::vector<int>& v, int n)` → somma dei primi `n` elementi (usa `views::take`)

# Codice
```cpp
#include <ranges>
#include <string_view>
#include <vector>
#include <algorithm>

// scrivi qui

```

# Test
```cpp
std::string riga = "spada,scudo,,arco";
auto pezzi = dividi(riga, ',');
eq("pezzi", (int)pezzi.size(), 4);
eq("secondo", std::string(pezzi[1]), std::string("scudo"));
eq("vuoto", (int)pezzi[2].size(), 0);
eq("ultimo", std::string(pezzi[3]), std::string("arco"));
eq("quadrati dispari", quadrati_dispari({1, 2, 3, 4, 5}), std::vector<int>{1, 9, 25});
eq("primi 3", somma_primi({10, 20, 30, 40}, 3), 60);
eq("più del totale", somma_primi({1, 2}, 5), 3);
```

# Suggerimenti
1. In `dividi` usa `s.find(sep, inizio)`: se restituisce `std::string_view::npos` l'ultimo pezzo va fino in fondo; altrimenti prendi `s.substr(inizio, pos - inizio)`.
2. Costruisci il risultato: `for (int x : v | std::views::filter(...) | std::views::transform(...)) r.push_back(x);`
3. `for (int x : v | std::views::take(n)) s += x;` (take si ferma da solo alla fine).

# Soluzione
```cpp
#include <ranges>
#include <string_view>
#include <vector>
#include <algorithm>

std::vector<std::string_view> dividi(std::string_view s, char sep) {
    std::vector<std::string_view> r;
    std::size_t inizio = 0;
    while (true) {
        std::size_t pos = s.find(sep, inizio);
        if (pos == std::string_view::npos) {
            r.push_back(s.substr(inizio));
            return r;
        }
        r.push_back(s.substr(inizio, pos - inizio));
        inizio = pos + 1;
    }
}

std::vector<int> quadrati_dispari(const std::vector<int>& v) {
    std::vector<int> r;
    for (int x : v | std::views::filter([](int n) { return n % 2 != 0; })
                   | std::views::transform([](int n) { return n * n; })) {
        r.push_back(x);
    }
    return r;
}

int somma_primi(const std::vector<int>& v, int n) {
    int s = 0;
    for (int x : v | std::views::take(n)) s += x;
    return s;
}
```
