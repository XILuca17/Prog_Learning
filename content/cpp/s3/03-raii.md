---
title: Costruttori, distruttori e RAII
type: predict
xp: 35
---

# Spiegazione
Il **distruttore** (`~NomeClasse()`) viene chiamato automaticamente quando un oggetto finisce la sua vita: per le variabili locali, all'uscita dal blocco `{ }`, in **ordine inverso** rispetto alla creazione.

Su questo si basa l'idea più importante del C++: **RAII** (Resource Acquisition Is Initialization). Una risorsa (memoria, file, lock) si acquisisce nel costruttore e si rilascia nel distruttore, così non si dimentica mai di liberarla.

```cpp
class Torcia {
public:
    Torcia(std::string n) : nome(n) { std::cout << "accendo " << nome << "\n"; }
    ~Torcia() { std::cout << "spengo " << nome << "\n"; }
private:
    std::string nome;
};
```

Altri costruttori speciali: il **costruttore di copia** `Torcia(const Torcia&)` e quello di **spostamento** `Torcia(Torcia&&)`. Se una classe gestisce una risorsa a mano, di solito servono tutti (regola del cinque); se usa membri RAII (string, vector, smart pointer) non ne serve nessuno (regola dello zero).

# Esempio
```cpp
{
    Torcia a("A");
}   // qui stampa "spengo A"
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```cpp
#include <iostream>
#include <string>

class Traccia {
public:
    Traccia(std::string n) : nome(n) { std::cout << "+" << nome << "\n"; }
    Traccia(const Traccia& o) : nome(o.nome + "'") { std::cout << "copia " << nome << "\n"; }
    ~Traccia() { std::cout << "-" << nome << "\n"; }
private:
    std::string nome;
};

void usa(Traccia t) {
    std::cout << "uso\n";
}

int main() {
    Traccia a("A");
    {
        Traccia b("B");
        Traccia c("C");
    }
    usa(a);
    Traccia d("D");
    std::cout << "fine\n";
    return 0;
}
```

# Suggerimenti
1. All'uscita dal blocco interno si distruggono `c` e poi `b` (ordine inverso).
2. `usa` riceve il parametro **per valore**: viene fatta una copia (`A'`), distrutta alla fine della funzione.
3. Alla fine di `main` si distruggono `d` e poi `a`.

# Soluzione
```
+A
+B
+C
-C
-B
copia A'
uso
-A'
+D
fine
-D
-A
```
