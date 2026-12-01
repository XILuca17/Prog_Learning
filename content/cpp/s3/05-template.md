---
title: Template
type: order
xp: 35
---

# Spiegazione
I **template** permettono di scrivere codice valido per **qualsiasi tipo**: il compilatore genera la versione giusta per ogni tipo usato.

```cpp
template <typename T>
T massimo(T a, T b) { return a > b ? a : b; }

massimo(3, 7);          // T = int
massimo(2.5, 1.0);      // T = double
massimo<std::string>("a", "b");
```

Anche le classi possono essere template (è così che sono fatti `vector<T>` e `map<K, V>`):

```cpp
template <typename T>
class Scatola {
public:
    void metti(T v) { valore = v; }
    T prendi() const { return valore; }
private:
    T valore{};
};
```

In C++20 i **concept** limitano i tipi accettati: `template <std::integral T>` accetta solo interi, con errori di compilazione molto più chiari.

# Esempio
```cpp
template <typename T>
T somma(const std::vector<T>& v) {
    T s{};
    for (const T& x : v) s += x;
    return s;
}
```

# Esercizio
Riordina le righe della classe template `Pila<T>` con `push`, `pop` (restituisce l'elemento tolto), `vuota` e `dimensione`.

# Codice
```cpp
#include <vector>
template <typename T>
class Pila {
public:
    void push(const T& x) { dati.push_back(x); }
    T pop() {
        T x = dati.back();
        dati.pop_back();
        return x;
    }
    bool vuota() const { return dati.empty(); }
    int dimensione() const { return (int)dati.size(); }
private:
    std::vector<T> dati;
};
```

# Test
```cpp
Pila<int> p;
check("vuota", p.vuota());
p.push(1);
p.push(2);
eq("dimensione", p.dimensione(), 2);
eq("pop", p.pop(), 2);
eq("pop 2", p.pop(), 1);
Pila<std::string> parole;
parole.push("ciao");
eq("stringhe", parole.pop(), std::string("ciao"));
```

# Suggerimenti
1. Prima l'include, poi `template <typename T>` subito prima di `class Pila {`.
2. `pop` legge l'ultimo elemento, lo toglie e lo restituisce.
3. La parte `private:` con il vector va in fondo, prima di `};`.

# Soluzione
```cpp
#include <vector>
template <typename T>
class Pila {
public:
    void push(const T& x) { dati.push_back(x); }
    T pop() {
        T x = dati.back();
        dati.pop_back();
        return x;
    }
    bool vuota() const { return dati.empty(); }
    int dimensione() const { return (int)dati.size(); }
private:
    std::vector<T> dati;
};
```
