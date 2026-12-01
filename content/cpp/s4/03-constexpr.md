---
title: constexpr, auto e array
type: fill
xp: 35
---

# Spiegazione
Il C++ può fare calcoli **durante la compilazione**:

```cpp
constexpr int quadrato(int x) { return x * x; }
constexpr int N = quadrato(4);          // calcolato dal compilatore: 16
static_assert(N == 16, "conti sbagliati");   // controllo in compilazione
int griglia[N];                          // usabile dove serve una costante
```

- `constexpr` → può essere calcolato in compilazione (se gli argomenti sono costanti)
- `consteval` (C++20) → **deve** essere calcolato in compilazione
- `auto` → il tipo lo deduce il compilatore: `auto it = mappa.find(k);`
- `std::array<T, N>` → array di dimensione fissa con i comodi metodi dei contenitori (`size()`, iteratori, confronto con `==`)

# Esempio
```cpp
constexpr std::array<int, 4> potenze = {1, 2, 4, 8};
static_assert(potenze[3] == 8);
```

# Esercizio
Completa: `fattoriale` deve essere usabile in compilazione (lo controlla lo `static_assert`), `tabellina` restituisce uno `std::array` con i primi 10 multipli di `n`, e `somma_array` è un template che somma un `std::array` di qualunque dimensione.

# Codice
```cpp
#include <array>
#include <cstddef>

___ long long fattoriale(int n) {
    return n <= 1 ? 1 : n * fattoriale(n - 1);
}

static_assert(fattoriale(5) == 120, "fattoriale deve essere constexpr");

constexpr std::array<int, 10> tabellina(int n) {
    std::array<int, 10> r{};
    for (int i = 0; i < 10; i++) r[i] = n * (i + 1);
    return r;
}

template <std::size_t N>
int somma_array(const std::array<int, ___>& a) {
    int s = 0;
    for (___ x : a) s += x;
    return s;
}
```

# Test
```cpp
constexpr auto t7 = tabellina(7);
static_assert(t7[2] == 21);
eq("ultimo multiplo", t7[9], 70);
eq("fattoriale 10", fattoriale(10), 3628800LL);
eq("somma tabellina", somma_array(t7), 385);
std::array<int, 3> piccolo = {1, 2, 3};
eq("somma piccolo", somma_array(piccolo), 6);
```

# Suggerimenti
1. La parola chiave per i calcoli in compilazione è `constexpr`.
2. La dimensione dell'array è il parametro del template `N`.
3. Lascia dedurre il tipo al compilatore con `auto` (o scrivi `int`).

# Soluzione
```cpp
#include <array>
#include <cstddef>

constexpr long long fattoriale(int n) {
    return n <= 1 ? 1 : n * fattoriale(n - 1);
}

static_assert(fattoriale(5) == 120, "fattoriale deve essere constexpr");

constexpr std::array<int, 10> tabellina(int n) {
    std::array<int, 10> r{};
    for (int i = 0; i < 10; i++) r[i] = n * (i + 1);
    return r;
}

template <std::size_t N>
int somma_array(const std::array<int, N>& a) {
    int s = 0;
    for (auto x : a) s += x;
    return s;
}
```
