---
title: Smart pointer
type: bug
xp: 40
---

# Spiegazione
Nel C++ moderno non si usano quasi mai `new` e `delete` a mano: si usano gli **smart pointer** di `<memory>`, che liberano la memoria da soli (RAII).

```cpp
#include <memory>

auto p = std::make_unique<Mostro>("Orco");   // unico proprietario
p->attacca();
auto q = std::move(p);                        // la proprietà passa a q, p diventa nullptr
// unique_ptr NON si può copiare

auto s1 = std::make_shared<Mappa>();          // proprietà condivisa
auto s2 = s1;                                 // ora ci sono 2 proprietari
s1.use_count();                               // 2
// la Mappa viene distrutta quando l'ultimo shared_ptr sparisce

std::weak_ptr<Mappa> w = s1;                  // osserva senza possedere
if (auto vivo = w.lock()) { ... }             // si ottiene uno shared_ptr se esiste ancora
```

Un `vector<unique_ptr<Base>>` è il modo standard di tenere una collezione di oggetti **polimorfici**.

# Esempio
```cpp
std::vector<std::unique_ptr<Forma>> forme;
forme.push_back(std::make_unique<Cerchio>(2.0));
```

# Esercizio
`Squadra` possiede i suoi eroi (`unique_ptr`). `aggiungi` deve inserire un nuovo eroe, `trasferisci` deve spostare il primo eroe in un'altra squadra. `Gilda` conta quanti la usano tramite `shared_ptr`. Correggi i bug.

# Codice
```cpp
#include <memory>
#include <string>
#include <vector>

struct Eroe {
    std::string nome;
    explicit Eroe(std::string n) : nome(std::move(n)) {}
};

class Squadra {
public:
    void aggiungi(const std::string& nome) {
        membri.push_back(std::unique_ptr<Eroe>());
    }
    void trasferisci(Squadra& altra) {
        if (membri.empty()) return;
        altra.membri.push_back(membri.front());
        membri.erase(membri.begin());
    }
    int quanti() const { return (int)membri.size(); }
    std::string nome(int i) const { return membri[i]->nome; }
private:
    std::vector<std::unique_ptr<Eroe>> membri;
};

struct Gilda { std::string nome; };

std::shared_ptr<Gilda> condividi(std::shared_ptr<Gilda> g) {
    return std::make_shared<Gilda>(*g);
}
```

# Test
```cpp
Squadra rossa, blu;
rossa.aggiungi("Ada");
rossa.aggiungi("Bob");
eq("nome", rossa.nome(1), std::string("Bob"));
rossa.trasferisci(blu);
eq("rossa", rossa.quanti(), 1);
eq("blu", blu.quanti(), 1);
eq("trasferito", blu.nome(0), std::string("Ada"));
auto g = std::make_shared<Gilda>(Gilda{"Pixel"});
auto g2 = condividi(g);
eq("stessa gilda", (int)g.use_count(), 2);
g2->nome = "Pixel!";
eq("modifica condivisa", g->nome, std::string("Pixel!"));
```

# Suggerimenti
1. Per creare l'eroe: `std::make_unique<Eroe>(nome)`.
2. Un `unique_ptr` non si copia: si sposta con `std::move(membri.front())`.
3. Per condividere lo stesso oggetto basta restituire lo stesso `shared_ptr` (copiarlo aumenta il contatore), non crearne uno nuovo.

# Soluzione
```cpp
#include <memory>
#include <string>
#include <vector>

struct Eroe {
    std::string nome;
    explicit Eroe(std::string n) : nome(std::move(n)) {}
};

class Squadra {
public:
    void aggiungi(const std::string& nome) {
        membri.push_back(std::make_unique<Eroe>(nome));
    }
    void trasferisci(Squadra& altra) {
        if (membri.empty()) return;
        altra.membri.push_back(std::move(membri.front()));
        membri.erase(membri.begin());
    }
    int quanti() const { return (int)membri.size(); }
    std::string nome(int i) const { return membri[i]->nome; }
private:
    std::vector<std::unique_ptr<Eroe>> membri;
};

struct Gilda { std::string nome; };

std::shared_ptr<Gilda> condividi(std::shared_ptr<Gilda> g) {
    return g;
}
```
