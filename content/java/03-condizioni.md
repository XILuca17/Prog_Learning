---
title: Metodi e condizioni
type: bug
xp: 25
---

# Spiegazione
Un **metodo statico** è una funzione che appartiene alla classe:

```java
static int massimo(int a, int b) {
    if (a > b) {
        return a;
    }
    return b;
}
```

Per confrontare le **stringhe** in Java **non** si usa `==` (confronta se sono lo stesso oggetto in memoria), ma `.equals(...)`:

```java
if (parola.equals("ciao")) { ... }
```

Gli operatori logici sono `&&` (e), `||` (o), `!` (non).

# Esempio
```java
static String segno(int n) {
    if (n > 0) return "positivo";
    else if (n < 0) return "negativo";
    else return "zero";
}
```

# Esercizio
Il metodo `accesso(utente, password)` deve restituire `true` **solo** se l'utente è `"admin"` e la password è `"pixel123"`. In tutti gli altri casi `false`. Correggi i bug.

# Codice
```java
public class Login {
    static boolean accesso(String utente, String password) {
        if (utente == "admin" || password.equals("pixel123")) {
            return true;
        }
        return false;
    }
}
```

# Test
```java
eq("credenziali giuste", Login.accesso(new String("admin"), "pixel123"), true);
eq("password sbagliata", Login.accesso("admin", "1234"), false);
eq("utente sbagliato", Login.accesso("ospite", "pixel123"), false);
eq("tutto sbagliato", Login.accesso("x", "y"), false);
```

# Suggerimenti
1. Le stringhe si confrontano con `.equals`, non con `==`.
2. Servono **entrambe** le condizioni: l'operatore giusto è `&&`.

# Soluzione
```java
public class Login {
    static boolean accesso(String utente, String password) {
        if (utente.equals("admin") && password.equals("pixel123")) {
            return true;
        }
        return false;
    }
}
```
