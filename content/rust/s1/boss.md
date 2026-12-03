---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti.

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
Scrivi `totale(prezzo: i32, quantita: i32) -> i32`.

# Test 1
```rust
eq("totale", totale(12, 5), 60);
```

# Suggerimenti 1
1. `prezzo * quantita` senza `;`.
2. Il tipo restituito dopo `->`.

# Fase 2
Aggiungi `scontato(prezzo: i32, sconto: i32) -> f64` (sconto in percentuale).

# Test 2
```rust
eq("20%", scontato(50, 20), 40.0);
eq("15%", scontato(10, 15), 8.5);
```

# Suggerimenti 2
1. `(prezzo * (100 - sconto)) as f64 / 100.0`
2. Converti con `as f64`.

# Fase 3
Aggiungi `scontrino(quantita: i32, prezzo: i32) -> String` → `"5 pozioni x 12 = 60"`.

# Test 3
```rust
eq("scontrino", scontrino(5, 12), "5 pozioni x 12 = 60".to_string());
```

# Suggerimenti 3
1. Usa `format!`.
2. Riusa `totale`.

# Suggerimenti
1. `prezzo * quantita` senza `;`.
2. Il tipo restituito dopo `->`.

# Soluzione
```rust
fn totale(prezzo: i32, quantita: i32) -> i32 {
    prezzo * quantita
}

fn scontato(prezzo: i32, sconto: i32) -> f64 {
    (prezzo * (100 - sconto)) as f64 / 100.0
}

fn scontrino(quantita: i32, prezzo: i32) -> String {
    format!("{} pozioni x {} = {}", quantita, prezzo, totale(prezzo, quantita))
}
```
