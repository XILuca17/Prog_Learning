---
title: "Vero o falso: boolean"
type: code
xp: 25
---

# Spiegazione
I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `boolean`: `true` o `false`.

```java
int vite = 0;
boolean sconfitto = vite == 0;   // true
```

# Esempio
```java
System.out.println(5 > 3);
```

# Esercizio
Nella classe `Regole` completa `sconfitto(int vite)`: vero se le vite sono 0 o meno.

# Codice
```java
class Regole {
    static boolean sconfitto(int vite) {
        // scrivi qui
        return false;
    }
}
```

# Test
```java
eq("0 vite", Regole.sconfitto(0), true);
eq("3 vite", Regole.sconfitto(3), false);
eq("-1", Regole.sconfitto(-1), true);
```

# Suggerimenti
1. `return vite <= 0;`
2. Il confronto è già un `boolean`.

# Soluzione
```java
class Regole {
    static boolean sconfitto(int vite) {
        return vite <= 0;
    }
}
```
