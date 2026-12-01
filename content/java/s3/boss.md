---
title: "Boss: la banca del regno"
type: boss
xp: 150
---

# Spiegazione
Il Golem di Pietra custodisce la banca del regno. Per conquistarla dovrai progettare una piccola gerarchia di conti con **classi astratte, interfacce, eccezioni, enum e record**.

# Esempio
```java
record Movimento(String tipo, int importo) {}
```

# Esercizio
Ogni conto ha un codice, un saldo (in monete intere) e la lista dei movimenti.

# Codice
```java
import java.util.*;

class OperazioneNegata extends Exception {
    OperazioneNegata(String msg) { super(msg); }
}

record Movimento(String tipo, int importo) {}

abstract class Conto {
    protected final String codice;
    protected int saldo;
    protected final List<Movimento> movimenti = new ArrayList<>();

    Conto(String codice) { this.codice = codice; }

    int saldo() { return saldo; }
    List<Movimento> movimenti() { return movimenti; }

    void deposita(int importo) {}
    void preleva(int importo) throws OperazioneNegata {}
}
```

# Fase 1
Completa `Conto`: `deposita` aggiunge al saldo (se l'importo non è positivo lancia `IllegalArgumentException`) e registra `Movimento("deposito", importo)`; `preleva` toglie dal saldo e registra `Movimento("prelievo", importo)`, ma lancia `OperazioneNegata("saldo insufficiente")` se il saldo non basta. Crea `ContoBase extends Conto` (senza aggiunte).

# Test 1
```java
Conto c = new ContoBase("A1");
c.deposita(100);
String err1 = "";
try { c.preleva(30); c.preleva(500); } catch (OperazioneNegata e) { err1 = e.getMessage(); }
eq("saldo", c.saldo(), 70);
eq("errore", err1, "saldo insufficiente");
eq("movimenti", c.movimenti(), List.of(new Movimento("deposito", 100), new Movimento("prelievo", 30)));
boolean neg = false;
try { c.deposita(0); } catch (IllegalArgumentException e) { neg = true; }
eq("deposito nullo", neg, true);
```

# Fase 2
Crea `ContoOro extends Conto`, che può andare **in rosso** fino a un fido (passato al costruttore: `new ContoOro(codice, fido)`), e l'interfaccia `Interessi` con `void applicaInteressi()`. Un `ContoRisparmio extends Conto implements Interessi` aggiunge il 10% del saldo (arrotondato per difetto) come `Movimento("interessi", x)`, ma non permette più di **3 prelievi** in totale (il quarto lancia `OperazioneNegata("troppi prelievi")`).

# Test 2
```java
Conto oro = new ContoOro("O1", 50);
String e2 = "";
try { oro.preleva(40); oro.preleva(10); oro.preleva(1); } catch (OperazioneNegata e) { e2 = e.getMessage(); }
eq("in rosso", oro.saldo(), -50);
eq("oltre il fido", e2, "saldo insufficiente");
ContoRisparmio r = new ContoRisparmio("R1");
r.deposita(205);
r.applicaInteressi();
eq("interessi", r.saldo(), 225);
String e3 = "";
try { for (int i = 0; i < 4; i++) r.preleva(1); } catch (OperazioneNegata e) { e3 = e.getMessage(); }
eq("limite prelievi", e3, "troppi prelievi");
eq("dopo i prelievi", r.saldo(), 222);
```

# Fase 3
Crea la classe `Banca` con `void apri(Conto c)`, `Conto conto(String codice)` (o `null`), `void bonifico(String da, String a, int importo) throws OperazioneNegata` (se un conto non esiste: `OperazioneNegata("conto inesistente")`; se il prelievo fallisce, nessun soldo deve muoversi) e `int totale()` (somma dei saldi).

# Test 3
```java
Banca b = new Banca();
b.apri(new ContoBase("X"));
b.apri(new ContoOro("Y", 100));
b.conto("X").deposita(60);
String e4 = "";
try { b.bonifico("X", "Y", 40); b.bonifico("X", "Y", 40); } catch (OperazioneNegata e) { e4 = e.getMessage(); }
eq("bonifico fallito", e4, "saldo insufficiente");
eq("saldo X", b.conto("X").saldo(), 20);
eq("saldo Y", b.conto("Y").saldo(), 40);
String e5 = "";
try { b.bonifico("Y", "Z", 1); } catch (OperazioneNegata e) { e5 = e.getMessage(); }
eq("conto inesistente", e5, "conto inesistente");
eq("nulla si è mosso", b.conto("Y").saldo(), 40);
eq("totale", b.totale(), 60);
```

# Suggerimenti
1. In `preleva` controlla `if (saldo - importo < limite())` con un metodo `protected int limite() { return 0; }` che le sottoclassi possono ridefinire.
2. `ContoOro` ridefinisce `limite()` restituendo `-fido`. `ContoRisparmio` conta i prelievi in un campo e ridefinisce `preleva` chiamando `super.preleva(importo)` solo se il limite non è superato.
3. In `bonifico` cerca entrambi i conti **prima** di muovere soldi, poi `preleva` (che può lanciare) e solo dopo `deposita`. Usa una `HashMap<String, Conto>`.

# Soluzione
```java
import java.util.*;

class OperazioneNegata extends Exception {
    OperazioneNegata(String msg) { super(msg); }
}

record Movimento(String tipo, int importo) {}

abstract class Conto {
    protected final String codice;
    protected int saldo;
    protected final List<Movimento> movimenti = new ArrayList<>();

    Conto(String codice) { this.codice = codice; }

    int saldo() { return saldo; }
    List<Movimento> movimenti() { return movimenti; }

    protected int limite() { return 0; }

    void deposita(int importo) {
        if (importo <= 0) throw new IllegalArgumentException("importo non valido");
        saldo += importo;
        movimenti.add(new Movimento("deposito", importo));
    }

    void preleva(int importo) throws OperazioneNegata {
        if (importo <= 0) throw new IllegalArgumentException("importo non valido");
        if (saldo - importo < limite()) throw new OperazioneNegata("saldo insufficiente");
        saldo -= importo;
        movimenti.add(new Movimento("prelievo", importo));
    }
}

class ContoBase extends Conto {
    ContoBase(String codice) { super(codice); }
}

class ContoOro extends Conto {
    private final int fido;

    ContoOro(String codice, int fido) {
        super(codice);
        this.fido = fido;
    }

    @Override
    protected int limite() { return -fido; }
}

interface Interessi {
    void applicaInteressi();
}

class ContoRisparmio extends Conto implements Interessi {
    private int prelievi = 0;

    ContoRisparmio(String codice) { super(codice); }

    @Override
    void preleva(int importo) throws OperazioneNegata {
        if (prelievi >= 3) throw new OperazioneNegata("troppi prelievi");
        super.preleva(importo);
        prelievi++;
    }

    public void applicaInteressi() {
        int x = saldo / 10;
        if (x > 0) {
            saldo += x;
            movimenti.add(new Movimento("interessi", x));
        }
    }
}

class Banca {
    private final Map<String, Conto> conti = new HashMap<>();

    void apri(Conto c) { conti.put(c.codice, c); }

    Conto conto(String codice) { return conti.get(codice); }

    void bonifico(String da, String a, int importo) throws OperazioneNegata {
        Conto x = conti.get(da), y = conti.get(a);
        if (x == null || y == null) throw new OperazioneNegata("conto inesistente");
        x.preleva(importo);
        y.deposita(importo);
    }

    int totale() {
        int t = 0;
        for (Conto c : conti.values()) t += c.saldo();
        return t;
    }
}
```
