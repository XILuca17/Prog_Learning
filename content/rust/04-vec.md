---
title: Vec e iteratori
type: predict
xp: 25
---

# Spiegazione
`Vec<T>` è la lista di Rust:

```rust
let mut v = vec![3, 1, 4];
v.push(1);
v.len();      // 4
```

Gli **iteratori** permettono di trasformare i dati in catena:

```rust
let pari: Vec<i32> = v.iter().filter(|x| *x % 2 == 0).cloned().collect();
let somma: i32 = v.iter().sum();
let doppi: Vec<i32> = v.iter().map(|x| x * 2).collect();
```

`|x| ...` è una **closure** (funzione anonima). `{:?}` in `println!` stampa i vettori.

# Esempio
```rust
let v = vec![1, 2, 3];
println!("{:?}", v.iter().map(|x| x * x).collect::<Vec<i32>>());  // [1, 4, 9]
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```rust
fn main() {
    let mut v = vec![5, 2, 8];
    v.push(1);
    println!("{}", v.len());
    let somma: i32 = v.iter().sum();
    println!("{}", somma);
    v.sort();
    println!("{:?}", v);
    let grandi: Vec<i32> = v.iter().filter(|x| **x > 2).map(|x| x * 10).collect();
    println!("{:?}", grandi);
}
```

# Suggerimenti
1. Dopo `push` il vettore ha 4 elementi; la somma è 5 + 2 + 8 + 1.
2. `sort` ordina dal più piccolo.
3. Restano solo 5 e 8 (maggiori di 2), moltiplicati per 10.

# Soluzione
```
4
16
[1, 2, 5, 8]
[50, 80]
```
