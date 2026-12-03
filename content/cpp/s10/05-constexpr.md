---
title: "Calcoli al momento della compilazione"
type: code
xp: 25
---

# Spiegazione
Una funzione `constexpr` può essere calcolata **mentre si compila**, se gli argomenti sono noti. `static_assert` verifica una condizione durante la compilazione: se è falsa, il programma non compila nemmeno!

```cpp
constexpr int quadrato(int x) { return x * x; }
static_assert(quadrato(4) == 16);
constexpr int tabella = quadrato(12);   // calcolato dal compilatore
```

# Esempio
```cpp
constexpr int cubo(int x) { return x * x * x; }
static_assert(cubo(3) == 27);
```

# Esercizio
Scrivi `constexpr long long fattoriale(int n)` e `constexpr bool primo(int n)`, poi aggiungi nel tuo codice `static_assert(fattoriale(5) == 120);` e `static_assert(primo(97));`.

# Codice
```cpp
#include <iostream>

// scrivi qui fattoriale, primo e gli static_assert

int main() {
    std::cout << "compilatore al lavoro\n";
    return 0;
}
```

# Test
```cpp
constexpr long long f = fattoriale(15);
eq("15!", f, 1307674368000LL);
constexpr bool p = primo(91);
eq("91", p, false);
eq("2", primo(2), true);
```

# Suggerimenti
1. Una funzione `constexpr` può avere cicli e variabili.
2. `static_assert` va fuori dalle funzioni.

# Soluzione
```cpp
#include <iostream>

constexpr long long fattoriale(int n) {
    long long r = 1;
    for (int i = 2; i <= n; i++) r *= i;
    return r;
}

constexpr bool primo(int n) {
    if (n < 2) return false;
    for (int d = 2; d * d <= n; d++) {
        if (n % d == 0) return false;
    }
    return true;
}

static_assert(fattoriale(5) == 120);
static_assert(primo(97));

int main() {
    std::cout << fattoriale(10) << '\n';
    return 0;
}
```
