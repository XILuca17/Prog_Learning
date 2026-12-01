---
title: "Boss: il Robot Compilatore"
type: boss
xp: 170
---

# Spiegazione
Il boss finale di C++: un mini **interprete di comandi** per un robot su una griglia. Metterai insieme `string_view`, `variant`, `optional`, lambda, move e contenitori STL.

# Esempio
```cpp
auto prog = compila("AVANTI 3\nGIRA\nAVANTI 2");
```

# Esercizio
Un programma è un elenco di `Comando`, ognuno è un `variant` fra `Avanti{int passi}`, `Gira{}` (90° a destra) e `Raccogli{}`.

# Codice
```cpp
#include <optional>
#include <string>
#include <string_view>
#include <variant>
#include <vector>
#include <set>
#include <utility>

struct Avanti { int passi; };
struct Gira {};
struct Raccogli {};
using Comando = std::variant<Avanti, Gira, Raccogli>;

std::optional<Comando> leggi_comando(std::string_view riga) { return std::nullopt; }
std::optional<std::vector<Comando>> compila(std::string_view testo) { return std::nullopt; }

class Robot {
public:
    explicit Robot(std::set<std::pair<int, int>> gemme) : gemme(std::move(gemme)) {}
    void esegui(const std::vector<Comando>& prog) {}
    int x() const { return px; }
    int y() const { return py; }
    int raccolte() const { return bottino; }
private:
    std::set<std::pair<int, int>> gemme;
    int px = 0, py = 0, dir = 0;
    int bottino = 0;
};
```

# Fase 1
`leggi_comando` interpreta una riga: `"AVANTI n"` (n intero positivo), `"GIRA"`, `"RACCOGLI"`. Qualsiasi altra cosa (comando sconosciuto, numero mancante o non valido) dà `nullopt`.

# Test 1
```cpp
auto c1 = leggi_comando("AVANTI 3");
check("avanti valido", c1.has_value() && std::holds_alternative<Avanti>(*c1));
eq("passi", std::get<Avanti>(*c1).passi, 3);
check("gira", leggi_comando("GIRA").has_value() && std::holds_alternative<Gira>(*leggi_comando("GIRA")));
check("raccogli", leggi_comando("RACCOGLI").has_value());
check("sconosciuto", !leggi_comando("SALTA").has_value(), "SALTA non esiste");
check("senza numero", !leggi_comando("AVANTI").has_value(), "AVANTI vuole un numero");
check("numero errato", !leggi_comando("AVANTI x2").has_value(), "x2 non è un numero");
```

# Fase 2
`compila` divide il testo in righe (separate da `\n`, ignorando quelle vuote) e restituisce i comandi, oppure `nullopt` se anche una sola riga non è valida.

# Test 2
```cpp
auto p = compila("AVANTI 2\nGIRA\n\nAVANTI 1\nRACCOGLI");
check("compilato", p.has_value());
eq("quattro comandi", (int)p->size(), 4);
check("terzo è avanti", std::holds_alternative<Avanti>((*p)[2]));
check("errore", !compila("GIRA\nVOLA 3").has_value(), "una riga sbagliata invalida il programma");
check("vuoto", compila("").has_value() && compila("")->empty(), "un testo vuoto è un programma vuoto");
```

# Fase 3
`Robot::esegui` parte da (0,0) guardando a **nord** (y cresce verso nord). `Avanti` sposta di n caselle nella direzione attuale; `Gira` ruota di 90° a destra (nord → est → sud → ovest); `Raccogli` prende la gemma nella casella attuale, se c'è (ogni gemma si raccoglie una volta sola).

# Test 3
```cpp
Robot r({{0, 2}, {3, 2}, {5, 5}});
auto prog = compila("AVANTI 2\nRACCOGLI\nRACCOGLI\nGIRA\nAVANTI 3\nRACCOGLI\nGIRA\nGIRA\nGIRA\nGIRA\nGIRA\nAVANTI 4");
r.esegui(*prog);
eq("x", r.x(), 3);
eq("y", r.y(), -2);
eq("gemme", r.raccolte(), 2);
```

# Suggerimenti
1. Confronta `riga == "GIRA"`; per AVANTI controlla `riga.starts_with("AVANTI ")` e poi che il resto sia fatto solo di cifre (e non vuoto), convertendolo a mano o con `std::stoi(std::string(...))`.
2. In `compila` cerca `'\n'` con `find` come in `dividi`; salta le righe vuote e, se `leggi_comando` fallisce, restituisci `std::nullopt`.
3. Tieni la direzione come intero 0..3 e due array `dx[] = {0, 1, 0, -1}`, `dy[] = {1, 0, -1, 0}`. Per Raccogli usa `gemme.erase({px, py})`, che restituisce quante ne ha tolte.

# Soluzione
```cpp
#include <optional>
#include <string>
#include <string_view>
#include <variant>
#include <vector>
#include <set>
#include <utility>

struct Avanti { int passi; };
struct Gira {};
struct Raccogli {};
using Comando = std::variant<Avanti, Gira, Raccogli>;

std::optional<Comando> leggi_comando(std::string_view riga) {
    if (riga == "GIRA") return Gira{};
    if (riga == "RACCOGLI") return Raccogli{};
    constexpr std::string_view pref = "AVANTI ";
    if (!riga.starts_with(pref)) return std::nullopt;
    std::string_view num = riga.substr(pref.size());
    if (num.empty()) return std::nullopt;
    int n = 0;
    for (char c : num) {
        if (c < '0' || c > '9') return std::nullopt;
        n = n * 10 + (c - '0');
    }
    if (n <= 0) return std::nullopt;
    return Avanti{n};
}

std::optional<std::vector<Comando>> compila(std::string_view testo) {
    std::vector<Comando> prog;
    std::size_t inizio = 0;
    while (inizio <= testo.size()) {
        std::size_t pos = testo.find('\n', inizio);
        if (pos == std::string_view::npos) pos = testo.size();
        std::string_view riga = testo.substr(inizio, pos - inizio);
        if (!riga.empty()) {
            auto c = leggi_comando(riga);
            if (!c) return std::nullopt;
            prog.push_back(*c);
        }
        inizio = pos + 1;
    }
    return prog;
}

class Robot {
public:
    explicit Robot(std::set<std::pair<int, int>> gemme) : gemme(std::move(gemme)) {}
    void esegui(const std::vector<Comando>& prog) {
        static const int dx[] = {0, 1, 0, -1};
        static const int dy[] = {1, 0, -1, 0};
        for (const auto& c : prog) {
            if (auto a = std::get_if<Avanti>(&c)) {
                px += dx[dir] * a->passi;
                py += dy[dir] * a->passi;
            } else if (std::holds_alternative<Gira>(c)) {
                dir = (dir + 1) % 4;
            } else {
                bottino += (int)gemme.erase({px, py});
            }
        }
    }
    int x() const { return px; }
    int y() const { return py; }
    int raccolte() const { return bottino; }
private:
    std::set<std::pair<int, int>> gemme;
    int px = 0, py = 0, dir = 0;
    int bottino = 0;
};
```
