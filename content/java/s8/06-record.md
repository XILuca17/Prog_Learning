---
title: "Classi di soli dati: record"
type: code
xp: 25
---

# Spiegazione
Un **record** crea in una riga una classe immutabile con costruttore, getter, `equals`, `hashCode` e `toString`:

```java
record Punto(int x, int y) {
    int somma() { return x + y; }   // si possono aggiungere metodi
}
Punto p = new Punto(3, 4);
p.x()                        // 3 (getter con le parentesi)
p.equals(new Punto(3, 4))    // true
```

# Esempio
```java
record Gemma(String colore, int valore) {}
System.out.println(new Gemma("rubino", 50));
```

# Esercizio
Crea il record `Oggetto(String nome, int prezzo, int quantita)` con il metodo `totale()`.

# Codice
```java
// scrivi qui il record Oggetto
```

# Test
```java
Oggetto o = new Oggetto("pozione", 5, 3);
eq("totale", o.totale(), 15);
eq("getter", o.nome(), "pozione");
check("uguaglianza", o.equals(new Oggetto("pozione", 5, 3)), "due record con gli stessi valori sono uguali");
```

# Suggerimenti
1. `record Oggetto(String nome, int prezzo, int quantita) { ... }`
2. Dentro, `prezzo` e `quantita` si usano direttamente.

# Soluzione
```java
record Oggetto(String nome, int prezzo, int quantita) {
    int totale() {
        return prezzo * quantita;
    }
}
```
