---
title: Optional e null
type: bug
xp: 35
---

# Spiegazione
`null` è il "valore che non c'è", ed è la causa della famosa `NullPointerException`. Per i valori che **potrebbero mancare**, Java offre `Optional<T>`:

```java
Optional<String> trova(String id) {
    if (...) return Optional.of(valore);
    return Optional.empty();
}

Optional<String> r = trova("x");
r.isPresent();                       // c'è?
r.orElse("sconosciuto");             // il valore o un ripiego
r.map(String::length);               // trasforma se c'è
r.ifPresent(v -> System.out.println(v));
Optional.ofNullable(forseNull);      // da un valore che può essere null
```

Regole d'oro:

- non restituire mai `null` al posto di un `Optional` (si restituisce `Optional.empty()`)
- `Optional.of(null)` lancia un'eccezione: usa `ofNullable` se il valore può essere null
- `get()` senza controllare è pericoloso come usare `null`

# Esempio
```java
String citta = utente.flatMap(Utente::indirizzo).map(Indirizzo::citta).orElse("?");
```

# Esercizio
`cercaEroe` deve restituire l'eroe con quel nome (o un Optional vuoto); `livelloDi` deve restituire il suo livello o 0; `soprannome` deve restituire il soprannome in maiuscolo, o `"NESSUNO"` se l'eroe non c'è o non ha soprannome (cioè è `null`). Correggi i bug.

# Codice
```java
import java.util.*;

record Eroe(String nome, int livello, String soprannome) {}

class Gilda {
    private final List<Eroe> eroi;

    Gilda(List<Eroe> eroi) { this.eroi = eroi; }

    Optional<Eroe> cercaEroe(String nome) {
        for (Eroe e : eroi) if (e.nome().equals(nome)) return Optional.of(e);
        return null;
    }

    int livelloDi(String nome) {
        return cercaEroe(nome).get().livello();
    }

    String soprannome(String nome) {
        return cercaEroe(nome).map(e -> Optional.of(e.soprannome()))
            .map(s -> s.get().toUpperCase())
            .orElse("NESSUNO");
    }
}
```

# Test
```java
Gilda g = new Gilda(List.of(new Eroe("Ada", 7, "la saggia"), new Eroe("Bob", 3, null)));
check("trovato", g.cercaEroe("Ada").isPresent());
check("vuoto", g.cercaEroe("Zoe") != null && g.cercaEroe("Zoe").isEmpty(), "deve restituire Optional.empty(), non null");
eq("livello", g.livelloDi("Ada"), 7);
eq("livello assente", g.livelloDi("Zoe"), 0);
eq("soprannome", g.soprannome("Ada"), "LA SAGGIA");
eq("senza soprannome", g.soprannome("Bob"), "NESSUNO");
eq("eroe assente", g.soprannome("Zoe"), "NESSUNO");
```

# Suggerimenti
1. Al posto di `null` restituisci `Optional.empty()`.
2. `cercaEroe(nome).map(Eroe::livello).orElse(0)` non lancia mai eccezioni.
3. Il soprannome può essere `null`: usa `.map(Eroe::soprannome)` (che dà un Optional vuoto se il risultato è null) e poi `.map(String::toUpperCase)`.

# Soluzione
```java
import java.util.*;

record Eroe(String nome, int livello, String soprannome) {}

class Gilda {
    private final List<Eroe> eroi;

    Gilda(List<Eroe> eroi) { this.eroi = eroi; }

    Optional<Eroe> cercaEroe(String nome) {
        for (Eroe e : eroi) if (e.nome().equals(nome)) return Optional.of(e);
        return Optional.empty();
    }

    int livelloDi(String nome) {
        return cercaEroe(nome).map(Eroe::livello).orElse(0);
    }

    String soprannome(String nome) {
        return cercaEroe(nome).map(Eroe::soprannome)
            .map(String::toUpperCase)
            .orElse("NESSUNO");
    }
}
```
