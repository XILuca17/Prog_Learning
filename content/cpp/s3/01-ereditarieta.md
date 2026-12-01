---
title: Ereditarietà e virtual
type: code
xp: 35
---

# Spiegazione
Una classe può **ereditare** da un'altra e ridefinirne il comportamento:

```cpp
class Entita {
public:
    Entita(std::string nome) : nome(std::move(nome)) {}
    virtual ~Entita() = default;              // distruttore virtuale: sempre, nelle basi!
    virtual std::string verso() const { return "..."; }
    const std::string& get_nome() const { return nome; }
protected:                                     // visibile alle sottoclassi
    std::string nome;
};

class Gatto : public Entita {
public:
    using Entita::Entita;                      // eredita il costruttore
    std::string verso() const override { return "miao"; }
};
```

- `virtual` permette il **polimorfismo**: chiamando `verso()` tramite un `Entita&` o `Entita*` si esegue la versione del tipo reale
- `override` chiede al compilatore di controllare che stai davvero ridefinendo un metodo
- un metodo `= 0` è **puro**: la classe diventa astratta e non si può istanziare

# Esempio
```cpp
void presenta(const Entita& e) {
    std::cout << e.get_nome() << ": " << e.verso() << "\n";
}
```

# Esercizio
Crea la classe astratta `Forma` con `virtual double area() const = 0;` e `virtual std::string nome() const = 0;` (e distruttore virtuale). Poi le sottoclassi:

- `Rettangolo(double b, double h)` → nome `"rettangolo"`
- `Cerchio(double r)` → nome `"cerchio"`, area `3.14159 * r * r`
- `Quadrato(double lato)` che **eredita da Rettangolo** → nome `"quadrato"`

Infine `double area_totale(const std::vector<Forma*>& forme)`.

# Codice
```cpp
#include <string>
#include <vector>

// scrivi qui

```

# Test
```cpp
Rettangolo r(2, 3);
Cerchio c(1);
Quadrato q(4);
eq("area rettangolo", r.area(), 6.0);
eq("area cerchio", c.area(), 3.14159);
eq("area quadrato", q.area(), 16.0);
const Forma& f = q;
eq("nome tramite base", f.nome(), std::string("quadrato"));
const Rettangolo& rr = q;
eq("quadrato è un rettangolo", rr.area(), 16.0);
std::vector<Forma*> tutte = {&r, &c, &q};
eq("totale", area_totale(tutte), 25.14159);
```

# Suggerimenti
1. `class Forma { public: virtual ~Forma() = default; virtual double area() const = 0; virtual std::string nome() const = 0; };`
2. `class Quadrato : public Rettangolo { public: Quadrato(double l) : Rettangolo(l, l) {} std::string nome() const override { return "quadrato"; } };`
3. Nel totale: `for (const Forma* f : forme) s += f->area();`

# Soluzione
```cpp
#include <string>
#include <vector>

class Forma {
public:
    virtual ~Forma() = default;
    virtual double area() const = 0;
    virtual std::string nome() const = 0;
};

class Rettangolo : public Forma {
public:
    Rettangolo(double b, double h) : b(b), h(h) {}
    double area() const override { return b * h; }
    std::string nome() const override { return "rettangolo"; }
private:
    double b, h;
};

class Cerchio : public Forma {
public:
    Cerchio(double r) : r(r) {}
    double area() const override { return 3.14159 * r * r; }
    std::string nome() const override { return "cerchio"; }
private:
    double r;
};

class Quadrato : public Rettangolo {
public:
    Quadrato(double lato) : Rettangolo(lato, lato) {}
    std::string nome() const override { return "quadrato"; }
};

double area_totale(const std::vector<Forma*>& forme) {
    double s = 0;
    for (const Forma* f : forme) s += f->area();
    return s;
}
```
