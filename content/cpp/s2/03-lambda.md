---
title: Lambda e <algorithm>
type: code
xp: 35
---

# Spiegazione
Una **lambda** è una funzione senza nome scritta al volo:

```cpp
auto doppio = [](int x) { return x * 2; };
doppio(4);   // 8

int soglia = 10;
auto grande = [soglia](int x) { return x > soglia; };   // cattura soglia per copia
int totale = 0;
auto accumula = [&totale](int x) { totale += x; };      // cattura per riferimento
```

Le lambda sono perfette con gli algoritmi di `<algorithm>` e `<numeric>`:

```cpp
std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });   // decrescente
std::count_if(v.begin(), v.end(), [](int x) { return x % 2 == 0; });
std::find_if(v.begin(), v.end(), pred)        // iteratore al primo che soddisfa
std::any_of / std::all_of / std::none_of
std::transform(v.begin(), v.end(), out.begin(), f)
std::accumulate(v.begin(), v.end(), 0)        // somma (in <numeric>)
```

# Esempio
```cpp
std::vector<std::string> nomi = {"Zoe", "ada", "Bob"};
std::sort(nomi.begin(), nomi.end(), [](const std::string& a, const std::string& b) {
    return a.size() < b.size();
});
```

# Esercizio
Con lo struct `Mostro {std::string nome; int livello;}` scrivi, usando gli algoritmi:

1. `int quanti_forti(const std::vector<Mostro>& v, int soglia)` → quanti hanno livello ≥ soglia (`count_if`)
2. `int somma_livelli(const std::vector<Mostro>& v)` (`accumulate`)
3. `void ordina(std::vector<Mostro>& v)` → per livello decrescente, a parità per nome crescente
4. `std::string primo_con(const std::vector<Mostro>& v, char iniziale)` → il nome del primo mostro con quell'iniziale, `""` se nessuno (`find_if`)

# Codice
```cpp
#include <algorithm>
#include <numeric>
#include <string>
#include <vector>

struct Mostro {
    std::string nome;
    int livello;
};

// scrivi qui

```

# Test
```cpp
std::vector<Mostro> m = {{"Slime", 2}, {"Orco", 7}, {"Drago", 9}, {"Golem", 7}, {"Ombra", 4}};
eq("forti", quanti_forti(m, 7), 3);
eq("somma", somma_livelli(m), 29);
eq("primo con O", primo_con(m, 'O'), std::string("Orco"));
eq("nessuno", primo_con(m, 'Z'), std::string(""));
ordina(m);
eq("primo", m[0].nome, std::string("Drago"));
eq("parità", m[1].nome, std::string("Golem"));
eq("ultimo", m[4].nome, std::string("Slime"));
```

# Suggerimenti
1. `std::count_if(v.begin(), v.end(), [soglia](const Mostro& x) { return x.livello >= soglia; })`
2. `accumulate` con una lambda: `std::accumulate(v.begin(), v.end(), 0, [](int s, const Mostro& x) { return s + x.livello; })`
3. `find_if` restituisce `v.end()` se non trova nulla.

# Soluzione
```cpp
#include <algorithm>
#include <numeric>
#include <string>
#include <vector>

struct Mostro {
    std::string nome;
    int livello;
};

int quanti_forti(const std::vector<Mostro>& v, int soglia) {
    return (int)std::count_if(v.begin(), v.end(), [soglia](const Mostro& x) { return x.livello >= soglia; });
}

int somma_livelli(const std::vector<Mostro>& v) {
    return std::accumulate(v.begin(), v.end(), 0, [](int s, const Mostro& x) { return s + x.livello; });
}

void ordina(std::vector<Mostro>& v) {
    std::sort(v.begin(), v.end(), [](const Mostro& a, const Mostro& b) {
        if (a.livello != b.livello) return a.livello > b.livello;
        return a.nome < b.nome;
    });
}

std::string primo_con(const std::vector<Mostro>& v, char iniziale) {
    auto it = std::find_if(v.begin(), v.end(), [iniziale](const Mostro& x) { return !x.nome.empty() && x.nome[0] == iniziale; });
    return it == v.end() ? "" : it->nome;
}
```
