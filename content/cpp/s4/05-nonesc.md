---
title: Errori senza eccezioni
type: bug
xp: 35
---

# Spiegazione
Il C++ ha le **eccezioni** (`throw`, `try`/`catch`), ma molti progetti (videogiochi, sistemi embedded, e anche questo ambiente WebAssembly) le disattivano per velocità. Alternative moderne:

- `std::optional<T>` → il valore o niente
- `std::expected<T, E>` (C++23) → il valore **o** un errore che spiega cosa è andato storto
- una struttura risultato fatta a mano, come qui sotto

```cpp
struct Risultato {
    bool ok;
    int valore;
    std::string errore;
};

Risultato dividi(int a, int b) {
    if (b == 0) return {false, 0, "divisione per zero"};
    return {true, a / b, ""};
}
```

Con le eccezioni attive si scriverebbe:

```cpp
try { int x = std::stoi("abc"); }
catch (const std::invalid_argument& e) { std::cout << e.what(); }
```

`[[nodiscard]]` su una funzione fa avvisare il compilatore se ignori il risultato: perfetto per i codici d'errore.

# Esempio
```cpp
[[nodiscard]] std::optional<int> trova(...);
```

# Esercizio
`converti(s)` deve trasformare una stringa di sole cifre (eventualmente con un `-` iniziale) in un numero, segnalando gli errori `"vuota"` e `"non è un numero"`. `preleva(saldo, importo)` deve rifiutare importi negativi (`"importo negativo"`) e superiori al saldo (`"saldo insufficiente"`). Correggi i bug.

# Codice
```cpp
#include <string>

struct Risultato {
    bool ok;
    long valore;
    std::string errore;
};

Risultato converti(const std::string& s) {
    if (s.empty()) return {true, 0, "vuota"};
    long n = 0;
    bool neg = s[0] == '-';
    for (size_t i = neg ? 1 : 0; i < s.size(); i++) {
        if (s[i] < '0' || s[i] > '9') return {false, 0, "non è un numero"};
        n = n * 10 + s[i];
    }
    return {true, neg ? -n : n, ""};
}

Risultato preleva(long saldo, long importo) {
    if (importo > saldo) return {false, saldo, "saldo insufficiente"};
    return {true, saldo - importo, ""};
}
```

# Test
```cpp
auto a = converti("123");
check("ok", a.ok);
eq("valore", a.valore, 123L);
eq("negativo", converti("-45").valore, -45L);
auto b = converti("");
check("vuota non ok", !b.ok, "una stringa vuota è un errore");
eq("errore vuota", b.errore, std::string("vuota"));
eq("lettere", converti("12a").errore, std::string("non è un numero"));
check("solo meno", !converti("-").ok, "il solo segno meno non è un numero");
eq("prelievo", preleva(100, 30).valore, 70L);
eq("troppo", preleva(100, 300).errore, std::string("saldo insufficiente"));
eq("negativo", preleva(100, -5).errore, std::string("importo negativo"));
```

# Suggerimenti
1. Per la stringa vuota il risultato deve avere `ok = false`.
2. Il valore di una cifra è `s[i] - '0'`, non il codice del carattere.
3. Il solo `"-"` (nessuna cifra) va rifiutato; e in `preleva` manca il controllo sugli importi negativi.

# Soluzione
```cpp
#include <string>

struct Risultato {
    bool ok;
    long valore;
    std::string errore;
};

Risultato converti(const std::string& s) {
    if (s.empty()) return {false, 0, "vuota"};
    long n = 0;
    bool neg = s[0] == '-';
    if (neg && s.size() == 1) return {false, 0, "non è un numero"};
    for (size_t i = neg ? 1 : 0; i < s.size(); i++) {
        if (s[i] < '0' || s[i] > '9') return {false, 0, "non è un numero"};
        n = n * 10 + (s[i] - '0');
    }
    return {true, neg ? -n : n, ""};
}

Risultato preleva(long saldo, long importo) {
    if (importo < 0) return {false, saldo, "importo negativo"};
    if (importo > saldo) return {false, saldo, "saldo insufficiente"};
    return {true, saldo - importo, ""};
}
```
