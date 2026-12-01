---
title: "Boss: il torneo dei campioni"
type: boss
xp: 140
---

# Spiegazione
Il Re Slime organizza un torneo e tiene i punteggi in un caos di numeri. Usa **map, vector, lambda, algoritmi e optional** per gestire la classifica.

# Esempio
```cpp
std::map<std::string, int> punti;
```

# Esercizio
Implementa la classe `Torneo`.

# Codice
```cpp
#include <algorithm>
#include <map>
#include <optional>
#include <string>
#include <utility>
#include <vector>

class Torneo {
public:
    void partita(const std::string& a, const std::string& b, int gol_a, int gol_b) {}
    int punti(const std::string& squadra) const { return -1; }
    std::vector<std::string> classifica() const { return {}; }
    std::optional<std::string> capocannoniere() const { return std::nullopt; }
    std::vector<std::pair<std::string, int>> sopra(int soglia) const { return {}; }
};
```

# Fase 1
`partita` registra un incontro: chi vince prende 3 punti, il pareggio dà 1 punto a testa, chi perde 0. `punti` restituisce i punti di una squadra (0 se non ha mai giocato).

# Test 1
```cpp
Torneo t;
t.partita("Draghi", "Elfi", 2, 1);
t.partita("Nani", "Draghi", 0, 0);
t.partita("Elfi", "Nani", 3, 1);
eq("Draghi", t.punti("Draghi"), 4);
eq("Elfi", t.punti("Elfi"), 3);
eq("Nani", t.punti("Nani"), 1);
eq("sconosciuta", t.punti("Orchi"), 0);
```

# Fase 2
`classifica` restituisce i nomi ordinati per punti decrescenti; a parità di punti vince la **differenza reti** (gol fatti − subiti) maggiore, poi l'ordine alfabetico.

# Test 2
```cpp
Torneo t2;
t2.partita("A", "B", 1, 0);
t2.partita("C", "D", 4, 0);
t2.partita("B", "D", 2, 2);
t2.partita("E", "F", 1, 1);
eq("classifica", t2.classifica(), std::vector<std::string>{"C", "A", "E", "F", "B", "D"});
```

# Fase 3
`capocannoniere` restituisce la squadra con più gol segnati (a parità la prima in ordine alfabetico), o `nullopt` se non ci sono partite. `sopra(soglia)` restituisce le coppie (squadra, punti) con punti **≥ soglia**, in ordine alfabetico.

# Test 3
```cpp
Torneo vuoto;
check("nessun capocannoniere", !vuoto.capocannoniere().has_value());
Torneo t3;
t3.partita("Lupi", "Orsi", 3, 2);
t3.partita("Orsi", "Volpi", 2, 0);
t3.partita("Volpi", "Lupi", 1, 1);
eq("capocannoniere", t3.capocannoniere().value_or("?"), std::string("Lupi"));
auto s = t3.sopra(3);
eq("quante sopra", (int)s.size(), 2);
eq("prima", s[0].first, std::string("Lupi"));
eq("punti prima", s[0].second, 4);
eq("seconda", s[1].first, std::string("Orsi"));
```

# Suggerimenti
1. Tieni dei membri privati, per esempio `std::map<std::string, int> pt, fatti, subiti;`. In `punti` usa `find` perché il metodo è `const` (non puoi usare `[]`).
2. Raccogli i nomi in un vector e ordinalo con `std::sort` e una lambda che confronta punti, poi differenza reti, poi nome.
3. La map è già in ordine alfabetico: scorrendola trovi facilmente il capocannoniere (usa `>` stretto) e le squadre sopra la soglia.

# Soluzione
```cpp
#include <algorithm>
#include <map>
#include <optional>
#include <string>
#include <utility>
#include <vector>

class Torneo {
public:
    void partita(const std::string& a, const std::string& b, int gol_a, int gol_b) {
        fatti[a] += gol_a; subiti[a] += gol_b;
        fatti[b] += gol_b; subiti[b] += gol_a;
        pt[a] += gol_a > gol_b ? 3 : gol_a == gol_b ? 1 : 0;
        pt[b] += gol_b > gol_a ? 3 : gol_a == gol_b ? 1 : 0;
    }

    int punti(const std::string& squadra) const {
        auto it = pt.find(squadra);
        return it == pt.end() ? 0 : it->second;
    }

    std::vector<std::string> classifica() const {
        std::vector<std::string> nomi;
        for (const auto& [n, p] : pt) nomi.push_back(n);
        std::sort(nomi.begin(), nomi.end(), [this](const std::string& x, const std::string& y) {
            if (punti(x) != punti(y)) return punti(x) > punti(y);
            if (diff(x) != diff(y)) return diff(x) > diff(y);
            return x < y;
        });
        return nomi;
    }

    std::optional<std::string> capocannoniere() const {
        std::optional<std::string> best;
        int max = -1;
        for (const auto& [n, g] : fatti) {
            if (g > max) { max = g; best = n; }
        }
        return best;
    }

    std::vector<std::pair<std::string, int>> sopra(int soglia) const {
        std::vector<std::pair<std::string, int>> r;
        for (const auto& [n, p] : pt) if (p >= soglia) r.push_back({n, p});
        return r;
    }

private:
    std::map<std::string, int> pt, fatti, subiti;
    int diff(const std::string& s) const { return fatti.at(s) - subiti.at(s); }
};
```
