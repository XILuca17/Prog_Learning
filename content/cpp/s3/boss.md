---
title: "Boss: l'arena polimorfica"
type: boss
xp: 150
---

# Spiegazione
Il Drago del Bug ha evocato un esercito di creature diverse. Per affrontarlo ti servono **ereditarietà, virtual, smart pointer, operatori e template**.

# Esempio
```cpp
std::vector<std::unique_ptr<Creatura>> esercito;
```

# Esercizio
Costruisci la gerarchia di creature e l'arena che le fa combattere.

# Codice
```cpp
#include <algorithm>
#include <memory>
#include <string>
#include <vector>

class Creatura {
public:
    Creatura(std::string nome, int vita, int forza) : nome(nome), vita(vita), forza(forza) {}
    virtual ~Creatura() = default;
    const std::string& get_nome() const { return nome; }
    int get_vita() const { return vita; }
    bool viva() const { return false; }
    virtual int attacco() const { return 0; }
    virtual void subisci(int danno) {}
    virtual std::string tipo() const { return ""; }
protected:
    std::string nome;
    int vita;
    int forza;
};
```

# Fase 1
Completa `Creatura`: `viva` se la vita è > 0; `attacco` = forza; `subisci` toglie il danno (la vita non scende sotto 0); `tipo` = `"creatura"`. Poi crea `Guerriero` (tipo `"guerriero"`, attacco = forza × 2) e `Golem` (tipo `"golem"`, dimezza i danni subiti arrotondando per difetto).

# Test 1
```cpp
Guerriero g("Ada", 30, 5);
Golem k("Rocco", 40, 3);
eq("attacco guerriero", g.attacco(), 10);
k.subisci(9);
eq("golem dimezza", k.get_vita(), 36);
Creatura& rif = g;
eq("tipo virtuale", rif.tipo(), std::string("guerriero"));
g.subisci(100);
eq("vita minima 0", g.get_vita(), 0);
check("sconfitto", !g.viva());
```

# Fase 2
Crea la classe `Arena` che **possiede** le creature (`std::vector<std::unique_ptr<Creatura>>`) con `void entra(std::unique_ptr<Creatura> c)`, `int vive() const` e `void round()`: ogni creatura viva, in ordine, attacca la **successiva creatura viva** (l'ultima attacca la prima).

# Test 2
```cpp
Arena a;
a.entra(std::make_unique<Guerriero>("G", 20, 4));
a.entra(std::make_unique<Golem>("K", 20, 6));
a.entra(std::make_unique<Creatura>("C", 5, 3));
eq("tre vive", a.vive(), 3);
a.round();
eq("dopo un round", a.vive(), 2);
a.round();
a.round();
eq("vive dopo 3 round", a.vive(), 2);
```

# Fase 3
Aggiungi ad `Arena`:

- `std::string campione() const` → il nome della creatura viva con più vita (a parità la prima entrata), `""` se nessuna
- un **template** libero `template <typename T> int conta_tipo(const Arena& a)` che conta quante creature sono del tipo `T` (usa `dynamic_cast` su un metodo `const std::vector<std::unique_ptr<Creatura>>& tutte() const`)

# Test 3
```cpp
Arena b;
b.entra(std::make_unique<Guerriero>("Uno", 10, 1));
b.entra(std::make_unique<Golem>("Due", 50, 1));
b.entra(std::make_unique<Guerriero>("Tre", 30, 1));
eq("campione", b.campione(), std::string("Due"));
eq("guerrieri", conta_tipo<Guerriero>(b), 2);
eq("golem", conta_tipo<Golem>(b), 1);
Arena vuota;
eq("nessun campione", vuota.campione(), std::string(""));
```

# Suggerimenti
1. `class Guerriero : public Creatura { public: using Creatura::Creatura; int attacco() const override { return forza * 2; } std::string tipo() const override { return "guerriero"; } };` Il Golem ridefinisce `subisci` chiamando `Creatura::subisci(danno / 2)`.
2. In `round`, per ogni indice `i` di una creatura viva cerca la prossima viva con `(j + 1) % n` saltando se stessa, poi `bersaglio->subisci(attaccante->attacco())`. In `entra` usa `std::move(c)`.
3. `dynamic_cast<const T*>(c.get()) != nullptr` dice se la creatura è di tipo `T`.

# Soluzione
```cpp
#include <algorithm>
#include <memory>
#include <string>
#include <vector>

class Creatura {
public:
    Creatura(std::string nome, int vita, int forza) : nome(nome), vita(vita), forza(forza) {}
    virtual ~Creatura() = default;
    const std::string& get_nome() const { return nome; }
    int get_vita() const { return vita; }
    bool viva() const { return vita > 0; }
    virtual int attacco() const { return forza; }
    virtual void subisci(int danno) { vita = std::max(0, vita - danno); }
    virtual std::string tipo() const { return "creatura"; }
protected:
    std::string nome;
    int vita;
    int forza;
};

class Guerriero : public Creatura {
public:
    using Creatura::Creatura;
    int attacco() const override { return forza * 2; }
    std::string tipo() const override { return "guerriero"; }
};

class Golem : public Creatura {
public:
    using Creatura::Creatura;
    void subisci(int danno) override { Creatura::subisci(danno / 2); }
    std::string tipo() const override { return "golem"; }
};

class Arena {
public:
    void entra(std::unique_ptr<Creatura> c) { creature.push_back(std::move(c)); }

    int vive() const {
        return (int)std::count_if(creature.begin(), creature.end(), [](const auto& c) { return c->viva(); });
    }

    void round() {
        int n = (int)creature.size();
        for (int i = 0; i < n; i++) {
            if (!creature[i]->viva()) continue;
            for (int k = 1; k < n; k++) {
                int j = (i + k) % n;
                if (creature[j]->viva()) {
                    creature[j]->subisci(creature[i]->attacco());
                    break;
                }
            }
        }
    }

    std::string campione() const {
        const Creatura* best = nullptr;
        for (const auto& c : creature) {
            if (c->viva() && (!best || c->get_vita() > best->get_vita())) best = c.get();
        }
        return best ? best->get_nome() : "";
    }

    const std::vector<std::unique_ptr<Creatura>>& tutte() const { return creature; }

private:
    std::vector<std::unique_ptr<Creatura>> creature;
};

template <typename T>
int conta_tipo(const Arena& a) {
    int n = 0;
    for (const auto& c : a.tutte()) {
        if (dynamic_cast<const T*>(c.get()) != nullptr) n++;
    }
    return n;
}
```
