---
title: Array e cicli
type: fill
xp: 25
---

# Spiegazione
Un array Java ha una lunghezza fissa e un tipo:

```java
int[] numeri = {4, 8, 15};
numeri.length;   // 3 (senza parentesi!)
numeri[0];       // 4
```

Si scorre con il `for` classico o con il **for-each**:

```java
for (int i = 0; i < numeri.length; i++) { ... }
for (int n : numeri) { ... }
```

Per liste che crescono si usa `ArrayList<Integer>` (lo vedrai nel boss).

# Esempio
```java
static int somma(int[] v) {
    int s = 0;
    for (int x : v) s += x;
    return s;
}
```

# Esercizio
Completa `media(voti)`, che restituisce la media dei voti come `double` (l'array non è mai vuoto).

# Codice
```java
public class Voti {
    static double media(int[] voti) {
        int somma = 0;
        for (int v ___ voti) {
            somma ___ v;
        }
        return (___) somma / voti.___;
    }
}
```

# Test
```java
eq("media 6 e 8", Voti.media(new int[]{6, 8}), 7.0);
eq("media con decimali", Voti.media(new int[]{7, 8, 8}), 23 / 3.0);
eq("un voto", Voti.media(new int[]{10}), 10.0);
```

# Suggerimenti
1. Il for-each si scrive `for (int v : voti)`.
2. Per aggiungere alla somma usa `+=`.
3. Per avere i decimali converti la somma in `double` prima di dividere per `voti.length`.

# Soluzione
```java
public class Voti {
    static double media(int[] voti) {
        int somma = 0;
        for (int v : voti) {
            somma += v;
        }
        return (double) somma / voti.length;
    }
}
```
