---
title: map e set
type: fill
xp: 35
---

# Spiegazione
La libreria standard (STL) offre contenitori pronti:

- `std::map<K, V>` → coppie chiave/valore **ordinate per chiave**
- `std::unordered_map<K, V>` → come sopra ma con una tabella hash (più veloce, non ordinata)
- `std::set<T>` → valori unici e ordinati

```cpp
#include <map>
#include <set>

std::map<std::string, int> punti;
punti["Ada"] = 10;          // inserisce o modifica
punti["Ada"] += 5;          // con [] una chiave mancante viene creata con valore 0!
punti.count("Bob")          // 0 o 1: c'è la chiave?
punti.find("Bob") != punti.end()   // altro modo di controllare
for (const auto& [nome, p] : punti) { ... }   // structured bindings (C++17)

std::set<int> visti = {3, 1, 3};   // contiene 1 e 3
visti.insert(2);
```

# Esempio
```cpp
std::map<char, int> conta;
for (char c : std::string("banana")) conta[c]++;
// conta = { a:3, b:1, n:2 }
```

# Esercizio
Completa: `frequenze` conta le parole di un vettore; `uniche` restituisce le parole distinte in ordine alfabetico; `piu_frequente` restituisce la parola più frequente (a parità la prima in ordine alfabetico).

# Codice
```cpp
#include <map>
#include <set>
#include <string>
#include <vector>

std::map<std::string, int> frequenze(const std::vector<std::string>& parole) {
    std::map<std::string, int> f;
    for (const auto& p : parole) f[p]___;
    return f;
}

std::vector<std::string> uniche(const std::vector<std::string>& parole) {
    std::___<std::string> s(parole.begin(), parole.end());
    return std::vector<std::string>(s.begin(), s.end());
}

std::string piu_frequente(const std::vector<std::string>& parole) {
    std::string migliore;
    int max = 0;
    for (const auto& [parola, n] : ___(parole)) {
        if (n > max) {
            max = n;
            migliore = parola;
        }
    }
    return migliore;
}
```

# Test
```cpp
std::vector<std::string> testo = {"drago", "elfo", "drago", "nano", "elfo", "drago"};
auto f = frequenze(testo);
eq("drago", f["drago"], 3);
eq("nano", f["nano"], 1);
eq("chiavi", (int)f.size(), 3);
eq("uniche", uniche(testo), std::vector<std::string>{"drago", "elfo", "nano"});
eq("più frequente", piu_frequente(testo), std::string("drago"));
eq("parità", piu_frequente({"b", "a", "b", "a"}), std::string("a"));
```

# Suggerimenti
1. Per incrementare il conteggio basta `++`.
2. Il contenitore di valori unici e ordinati è `set`.
3. Puoi scorrere direttamente il risultato di `frequenze`: la map è già in ordine alfabetico.

# Soluzione
```cpp
#include <map>
#include <set>
#include <string>
#include <vector>

std::map<std::string, int> frequenze(const std::vector<std::string>& parole) {
    std::map<std::string, int> f;
    for (const auto& p : parole) f[p]++;
    return f;
}

std::vector<std::string> uniche(const std::vector<std::string>& parole) {
    std::set<std::string> s(parole.begin(), parole.end());
    return std::vector<std::string>(s.begin(), s.end());
}

std::string piu_frequente(const std::vector<std::string>& parole) {
    std::string migliore;
    int max = 0;
    for (const auto& [parola, n] : frequenze(parole)) {
        if (n > max) {
            max = n;
            migliore = parola;
        }
    }
    return migliore;
}
```
