---
title: "Distruttori e RAII"
type: code
xp: 25
---

# Spiegazione
Il **distruttore** (`~NomeClasse()`) viene chiamato **automaticamente** quando un oggetto esce dal suo blocco. È la base del **RAII**: chi acquisisce una risorsa (memoria, file…) la rilascia nel distruttore, così non ci si dimentica mai. Gli oggetti si distruggono in ordine **inverso** rispetto alla creazione.

```cpp
struct Torcia {
    Torcia() { std::cout << "accesa\n"; }
    ~Torcia() { std::cout << "spenta\n"; }
};
{
    Torcia t;
}   // qui: "spenta"
```

# Esempio
```cpp
struct Log {
    std::string n;
    Log(std::string s) : n(s) { std::cout << "inizio " << n << '\n'; }
    ~Log() { std::cout << "fine " << n << '\n'; }
};
```

# Esercizio
Crea la struct `Porta` con un costruttore che riceve il nome e stampa `apro NOME` e un distruttore che stampa `chiudo NOME`. Nel `main`, dentro un blocco `{ }`, crea `Porta a("A");` e `Porta b("B");`, poi dopo il blocco stampa `fuori`.

# Codice
```cpp
#include <iostream>

int main() {
    // scrivi qui
    return 0;
}
```

# Output atteso
```
apro A
apro B
chiudo B
chiudo A
fuori
```

# Suggerimenti
1. Il distruttore si scrive `~Porta() { ... }`.
2. Si chiude prima B, poi A: l'ordine è inverso.

# Soluzione
```cpp
#include <iostream>
#include <string>

struct Porta {
    std::string nome;
    Porta(std::string n) : nome(n) {
        std::cout << "apro " << nome << '\n';
    }
    ~Porta() {
        std::cout << "chiudo " << nome << '\n';
    }
};

int main() {
    {
        Porta a("A");
        Porta b("B");
    }
    std::cout << "fuori\n";
    return 0;
}
```
