---
title: variant e visit
type: code
xp: 40
---

# Spiegazione
`std::variant<A, B, C>` contiene **uno** fra più tipi possibili (è la "tagged union" sicura del C++):

```cpp
#include <variant>

std::variant<int, double, std::string> v = 3;
v = "ciao";                                   // ora contiene una string
std::holds_alternative<std::string>(v)        // true
std::get<std::string>(v)                      // "ciao"
std::get_if<int>(&v)                          // puntatore o nullptr
v.index()                                     // 2: la posizione del tipo attuale
```

`std::visit` chiama la funzione giusta in base al tipo contenuto. Con una lambda generica (`auto`) e `if constexpr` si gestiscono tutti i casi:

```cpp
std::visit([](const auto& x) {
    using T = std::decay_t<decltype(x)>;
    if constexpr (std::is_same_v<T, int>) { ... }
    else if constexpr (std::is_same_v<T, std::string>) { ... }
}, v);
```

# Esempio
```cpp
using Valore = std::variant<int, std::string>;
std::vector<Valore> riga = {1, "due", 3};
```

# Esercizio
Un `Evento` di gioco è uno fra `Danno{int punti}`, `Cura{int punti}` e `Messaggio{std::string testo}`. Scrivi:

1. `int applica(int vita, const Evento& e)` → la nuova vita (Danno toglie, Cura aggiunge ma non oltre 100, Messaggio non cambia nulla; la vita non scende sotto 0)
2. `std::string descrivi(const Evento& e)` → `"-5"`, `"+10"` oppure il testo del messaggio
3. `int conta_messaggi(const std::vector<Evento>& v)`

# Codice
```cpp
#include <string>
#include <variant>
#include <vector>
#include <algorithm>

struct Danno { int punti; };
struct Cura { int punti; };
struct Messaggio { std::string testo; };
using Evento = std::variant<Danno, Cura, Messaggio>;

// scrivi qui

```

# Test
```cpp
eq("danno", applica(50, Danno{20}), 30);
eq("cura limitata", applica(95, Cura{20}), 100);
eq("messaggio", applica(40, Messaggio{"ciao"}), 40);
eq("non sotto zero", applica(5, Danno{9}), 0);
eq("descrivi danno", descrivi(Danno{5}), std::string("-5"));
eq("descrivi cura", descrivi(Cura{10}), std::string("+10"));
eq("descrivi messaggio", descrivi(Messaggio{"Livello su!"}), std::string("Livello su!"));
std::vector<Evento> log = {Danno{1}, Messaggio{"a"}, Cura{2}, Messaggio{"b"}};
eq("messaggi", conta_messaggi(log), 2);
```

# Suggerimenti
1. Con `std::get_if`: `if (auto d = std::get_if<Danno>(&e)) return std::max(0, vita - d->punti);`
2. Oppure `std::visit` con una lambda `auto` e `if constexpr (std::is_same_v<T, Danno>)`.
3. Per contare: `std::holds_alternative<Messaggio>(x)` dentro un ciclo o `count_if`.

# Soluzione
```cpp
#include <string>
#include <variant>
#include <vector>
#include <algorithm>

struct Danno { int punti; };
struct Cura { int punti; };
struct Messaggio { std::string testo; };
using Evento = std::variant<Danno, Cura, Messaggio>;

int applica(int vita, const Evento& e) {
    if (auto d = std::get_if<Danno>(&e)) return std::max(0, vita - d->punti);
    if (auto c = std::get_if<Cura>(&e)) return std::min(100, vita + c->punti);
    return vita;
}

std::string descrivi(const Evento& e) {
    return std::visit([](const auto& x) -> std::string {
        using T = std::decay_t<decltype(x)>;
        if constexpr (std::is_same_v<T, Danno>) return "-" + std::to_string(x.punti);
        else if constexpr (std::is_same_v<T, Cura>) return "+" + std::to_string(x.punti);
        else return x.testo;
    }, e);
}

int conta_messaggi(const std::vector<Evento>& v) {
    return (int)std::count_if(v.begin(), v.end(), [](const Evento& e) { return std::holds_alternative<Messaggio>(e); });
}
```
