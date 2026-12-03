---
title: "Costruttori"
type: code
xp: 25
---

# Spiegazione
Il **costruttore** ha lo stesso nome della classe e prepara l'oggetto. La **lista di inizializzazione** (dopo `:`) imposta gli attributi:

```cpp
class Eroe {
public:
    std::string nome;
    int vita;
    Eroe(std::string n) : nome(n), vita(100) {}
};

Eroe ada("Ada");   // vita parte da 100
```

# Esempio
```cpp
class Moneta {
public:
    int valore;
    Moneta(int v) : valore(v) {}
};
```

# Esercizio
Crea la classe `Pozione` con attributi pubblici `nome`, `potenza` e `usata` (bool), e un costruttore `Pozione(std::string nome, int potenza)` che imposta `usata` a `false`.

# Codice
```cpp
#include <iostream>
#include <string>

// scrivi qui la classe Pozione

int main() {
    std::cout << "pozioni\n";
    return 0;
}
```

# Test
```cpp
Pozione p("cura", 20);
eq("nome", p.nome, std::string("cura"));
eq("potenza", p.potenza, 20);
eq("non usata", p.usata, false);
```

# Suggerimenti
1. Il costruttore non ha tipo di ritorno.
2. `: nome(n), potenza(p), usata(false) {}`

# Soluzione
```cpp
#include <iostream>
#include <string>

class Pozione {
public:
    std::string nome;
    int potenza;
    bool usata;

    Pozione(std::string n, int p) : nome(n), potenza(p), usata(false) {}
};

int main() {
    Pozione p("cura", 20);
    std::cout << p.nome << '\n';
    return 0;
}
```
