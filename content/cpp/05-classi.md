---
title: Classi
type: order
xp: 30
---

# Spiegazione
Una **classe** unisce dati e funzioni (metodi). Le parti `private` sono nascoste, quelle `public` si possono usare da fuori:

```cpp
class Lampada {
public:
    void accendi() { accesa = true; }
    bool stato() const { return accesa; }
private:
    bool accesa = false;
};
```

- il **costruttore** ha lo stesso nome della classe e prepara l'oggetto
- `const` dopo un metodo promette che non modifica l'oggetto
- la classe finisce con `};` (punto e virgola!)

# Esempio
```cpp
class Punto {
public:
    Punto(int x, int y) : x(x), y(y) {}
    int somma() const { return x + y; }
private:
    int x, y;
};
```

# Esercizio
Riordina le righe della classe `Timer`: il costruttore riceve i secondi iniziali, `tick()` toglie un secondo (senza scendere sotto zero) e `finito()` dice se il tempo è a zero.

# Codice
```cpp
class Timer {
public:
    Timer(int secondi) : rimasti(secondi) {}
    void tick() {
        if (rimasti > 0) rimasti--;
    }
    bool finito() const { return rimasti == 0; }
private:
    int rimasti;
};
```

# Test
```cpp
Timer t(2);
check("non finito all'inizio", !t.finito());
t.tick();
check("ancora un secondo", !t.finito());
t.tick();
check("finito", t.finito());
t.tick();
check("resta finito", t.finito());
```

# Suggerimenti
1. Dopo `class Timer {` viene la sezione `public:` e alla fine la sezione `private:` con il dato.
2. Il metodo `tick` occupa tre righe: apertura, `if`, chiusura.
3. L'ultima riga è `};`.

# Soluzione
```cpp
class Timer {
public:
    Timer(int secondi) : rimasti(secondi) {}
    void tick() {
        if (rimasti > 0) rimasti--;
    }
    bool finito() const { return rimasti == 0; }
private:
    int rimasti;
};
```
