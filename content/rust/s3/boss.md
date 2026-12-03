---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

# Esempio
```rust
fn main() {
    // scrivi qui
}
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```rust
// scrivi qui le funzioni
```

# Fase 1
Scrivi `fattoriale(n: u64) -> u64`.

# Test 1
```rust
eq("5!", fattoriale(5), 120);
eq("0!", fattoriale(0), 1);
eq("15!", fattoriale(15), 1307674368000);
```

# Suggerimenti 1
1. Accumulatore `let mut r = 1;`
2. `for i in 2..=n`

# Fase 2
Aggiungi `scale(piani: i32) -> i32`: quante scale se ognuna sale 3 piani (con `while`).

# Test 2
```rust
eq("10 piani", scale(10), 4);
eq("9 piani", scale(9), 3);
eq("0", scale(0), 0);
```

# Suggerimenti 2
1. Due contatori.
2. `while saliti < piani`

# Fase 3
Aggiungi `primo(n: u32) -> bool`.

# Test 3
```rust
eq("2", primo(2), true);
eq("97", primo(97), true);
eq("91", primo(91), false);
eq("1", primo(1), false);
```

# Suggerimenti 3
1. Minori di 2: falso.
2. Prova i divisori finché `d * d <= n`.

# Suggerimenti
1. Accumulatore `let mut r = 1;`
2. `for i in 2..=n`

# Soluzione
```rust
fn fattoriale(n: u64) -> u64 {
    let mut r = 1;
    for i in 2..=n {
        r *= i;
    }
    r
}

fn scale(piani: i32) -> i32 {
    let mut saliti = 0;
    let mut n = 0;
    while saliti < piani {
        saliti += 3;
        n += 1;
    }
    n
}

fn primo(n: u32) -> bool {
    if n < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= n {
        if n % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}
```
