---
title: "Ereditare da una classe"
type: code
xp: 25
---

# Spiegazione
Con `: public Base` una classe **eredita** attributi e metodi. Il costruttore della figlia chiama quello della madre nella lista di inizializzazione:

```cpp
class Personaggio {
public:
    std::string nome;
    Personaggio(std::string n) : nome(n) {}
    std::string saluta() const { return "Ciao, sono " + nome; }
};

class Mago : public Personaggio {
public:
    int mana;
    Mago(std::string n) : Personaggio(n), mana(50) {}
};
```

# Esempio
```cpp
struct Animale { int zampe = 4; };
struct Gatto : Animale { bool fa_le_fusa = true; };
```

# Esercizio
Data la classe `Personaggio`, crea `Mago` (pubblicamente derivato) con `mana` (parte da 50) e il metodo `bool incanta(int costo)`: se il mana basta lo toglie e restituisce `true`.

# Codice
```cpp
#include <iostream>
#include <string>

class Personaggio {
public:
    std::string nome;
    Personaggio(std::string n) : nome(n) {}
    std::string saluta() const { return "Ciao, sono " + nome; }
};

// scrivi qui la classe Mago

int main() {
    std::cout << Personaggio("Ada").saluta() << '\n';
    return 0;
}
```

# Test
```cpp
Mago m("Merlo");
eq("saluta ereditato", m.saluta(), std::string("Ciao, sono Merlo"));
eq("incanta", m.incanta(20), true);
eq("mana", m.mana, 30);
eq("non basta", m.incanta(40), false);
```

# Suggerimenti
1. `class Mago : public Personaggio`
2. Nel costruttore: `: Personaggio(n), mana(50)`.

# Soluzione
```cpp
#include <iostream>
#include <string>

class Personaggio {
public:
    std::string nome;
    Personaggio(std::string n) : nome(n) {}
    std::string saluta() const { return "Ciao, sono " + nome; }
};

class Mago : public Personaggio {
public:
    int mana;
    Mago(std::string n) : Personaggio(n), mana(50) {}

    bool incanta(int costo) {
        if (costo > mana) return false;
        mana -= costo;
        return true;
    }
};

int main() {
    Mago m("Merlo");
    std::cout << m.saluta() << '\n';
    return 0;
}
```
