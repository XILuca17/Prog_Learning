---
title: "Valori predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un **valore predefinito**, usato se chi chiama non lo passa:

```javascript
function saluta(nome, saluto = "Ciao") {
  return `${saluto} ${nome}`;
}
saluta("Ada");          // "Ciao Ada"
saluta("Ada", "Ehi");   // "Ehi Ada"
```

# Esempio
```javascript
function potenza(base, esp = 2) {
  return base ** esp;
}
console.log(potenza(3), potenza(2, 5));
```

# Esercizio
Definisci `prezzoFinale(prezzo, sconto = 0)`: il prezzo scontato della percentuale `sconto` (20 = 20%).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("senza sconto", prezzoFinale(50), 50);
eq("20%", prezzoFinale(50, 20), 40);
```

# Suggerimenti
1. `sconto = 0` tra i parametri.
2. `return prezzo * (100 - sconto) / 100;`

# Soluzione
```javascript
function prezzoFinale(prezzo, sconto = 0) {
  return prezzo * (100 - sconto) / 100;
}
```
