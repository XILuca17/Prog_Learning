---
title: "Boss: l'e-commerce del regno"
type: boss
xp: 140
---

# Spiegazione
Il Mercante Supremo vuole un negozio online scritto in PHP moderno: **enum, classi readonly, interfacce, trait e metodi statici**.

# Esempio
```php
<?php
enum Valuta: string { case Euro = "EUR"; }
```

# Esercizio
Costruisci il modello di un carrello con prodotti, sconti e stati dell'ordine.

# Codice
```php
<?php
enum StatoOrdine: string {
    case Aperto = "aperto";
    case Pagato = "pagato";
    case Spedito = "spedito";
}

final class Prodotto {
}

interface Sconto {
    public function applica(int $centesimi): int;
}

class Ordine {
}
```

# Fase 1
`Prodotto` è immutabile: `new Prodotto(string $nome, int $centesimi)` con proprietà `readonly` e il metodo `prezzo()` che restituisce ad esempio `"12,50 €"` per 1250 centesimi.

# Test 1
```php
$p = new Prodotto("Spada", 1250);
eq("nome", $p->nome, "Spada");
eq("prezzo formattato", $p->prezzo(), "12,50 €");
eq("centesimi", (new Prodotto("Pane", 5))->prezzo(), "0,05 €");
```

# Fase 2
Crea due sconti che implementano `Sconto`: `ScontoPercentuale(int $percento)` e `ScontoFisso(int $centesimi)` (il totale non scende mai sotto zero). Poi `Ordine`: `aggiungi(Prodotto $p, int $quantita = 1): static` (restituisce `$this` per concatenare), `applicaSconto(Sconto $s): static` e `totale(): int` in centesimi (sconti applicati in ordine).

# Test 2
```php
$o = (new Ordine())->aggiungi(new Prodotto("Spada", 1000), 2)->aggiungi(new Prodotto("Pane", 500));
eq("totale", $o->totale(), 2500);
$o->applicaSconto(new ScontoPercentuale(10))->applicaSconto(new ScontoFisso(250));
eq("con sconti", $o->totale(), 2000);
eq("mai negativo", (new Ordine())->aggiungi(new Prodotto("X", 100))->applicaSconto(new ScontoFisso(999))->totale(), 0);
```

# Fase 3
Gli stati: un ordine nasce `Aperto`. `paga()` lo porta a `Pagato` (solo se è aperto e ha almeno un prodotto), `spedisci()` a `Spedito` (solo se pagato); le transizioni non valide lanciano `LogicException`. Dopo il pagamento non si possono più aggiungere prodotti (`LogicException`). Il metodo `stato(): StatoOrdine` restituisce lo stato.

# Test 3
```php
$o = (new Ordine())->aggiungi(new Prodotto("Elmo", 300));
eq("aperto", $o->stato(), StatoOrdine::Aperto);
$errori = 0;
try { (new Ordine())->paga(); } catch (LogicException $e) { $errori++; }
try { $o->spedisci(); } catch (LogicException $e) { $errori++; }
$o->paga();
try { $o->aggiungi(new Prodotto("Y", 1)); } catch (LogicException $e) { $errori++; }
$o->spedisci();
eq("spedito", $o->stato()->value, "spedito");
eq("tre errori", $errori, 3);
```

# Suggerimenti
1. `public function __construct(public readonly string $nome, public readonly int $centesimi) {}` e per il prezzo `number_format($this->centesimi / 100, 2, ",", ".") . " €"`.
2. In `Ordine` tieni un array di righe `[Prodotto, quantità]` e uno di sconti; `totale()` somma e poi applica gli sconti uno dopo l'altro con `$s->applica($totale)`.
3. Tieni `private StatoOrdine $stato = StatoOrdine::Aperto;` e in ogni metodo controlla lo stato prima di cambiarlo (`throw new LogicException("...")`).

# Soluzione
```php
<?php
enum StatoOrdine: string {
    case Aperto = "aperto";
    case Pagato = "pagato";
    case Spedito = "spedito";
}

final class Prodotto {
    public function __construct(public readonly string $nome, public readonly int $centesimi) {}

    public function prezzo(): string {
        return number_format($this->centesimi / 100, 2, ",", ".") . " €";
    }
}

interface Sconto {
    public function applica(int $centesimi): int;
}

class ScontoPercentuale implements Sconto {
    public function __construct(private int $percento) {}
    public function applica(int $centesimi): int {
        return (int) round($centesimi * (100 - $this->percento) / 100);
    }
}

class ScontoFisso implements Sconto {
    public function __construct(private int $centesimi) {}
    public function applica(int $centesimi): int {
        return max(0, $centesimi - $this->centesimi);
    }
}

class Ordine {
    private array $righe = [];
    private array $sconti = [];
    private StatoOrdine $stato = StatoOrdine::Aperto;

    public function aggiungi(Prodotto $p, int $quantita = 1): static {
        if ($this->stato !== StatoOrdine::Aperto) throw new LogicException("ordine chiuso");
        $this->righe[] = [$p, $quantita];
        return $this;
    }

    public function applicaSconto(Sconto $s): static {
        $this->sconti[] = $s;
        return $this;
    }

    public function totale(): int {
        $t = 0;
        foreach ($this->righe as [$p, $q]) $t += $p->centesimi * $q;
        foreach ($this->sconti as $s) $t = $s->applica($t);
        return $t;
    }

    public function stato(): StatoOrdine {
        return $this->stato;
    }

    public function paga(): void {
        if ($this->stato !== StatoOrdine::Aperto || count($this->righe) === 0) throw new LogicException("impossibile pagare");
        $this->stato = StatoOrdine::Pagato;
    }

    public function spedisci(): void {
        if ($this->stato !== StatoOrdine::Pagato) throw new LogicException("non ancora pagato");
        $this->stato = StatoOrdine::Spedito;
    }
}
```
