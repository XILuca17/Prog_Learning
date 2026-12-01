---
title: "Boss finale: il mini framework web"
type: boss
xp: 200
---

# Spiegazione
L'ultimo guardiano del mondo PHP è il **Router delle Mille Pagine**. Per batterlo costruirai il cuore di un framework web: un **router** che abbina gli indirizzi alle funzioni, con **regex, closure, eccezioni, JSON e sicurezza**.

# Esempio
```php
<?php
$rotte = ["/ciao" => fn() => "Ciao!"];
echo $rotte["/ciao"]();
```

# Esercizio
La classe `Router` registra le rotte con `aggiungi(metodo, percorso, gestore)` e risponde con `gestisci(metodo, percorso)`, che restituisce un array `["stato" => codice, "corpo" => testo]`.

# Codice
```php
<?php
class NonTrovato extends Exception {}

class Router {
}
```

# Fase 1
Rotte semplici: `aggiungi("GET", "/", fn() => "home")` registra la rotta. `gestisci("GET", "/")` restituisce `["stato" => 200, "corpo" => "home"]`; per una rotta inesistente `["stato" => 404, "corpo" => "Pagina non trovata"]`; se il percorso esiste ma con un altro metodo, `405` e `"Metodo non permesso"`.

# Test 1
```php
$r1 = new Router();
$r1->aggiungi("GET", "/", fn() => "home");
$r1->aggiungi("POST", "/invia", fn() => "inviato");
eq("home", $r1->gestisci("GET", "/"), ["stato" => 200, "corpo" => "home"]);
eq("404", $r1->gestisci("GET", "/boh"), ["stato" => 404, "corpo" => "Pagina non trovata"]);
eq("405", $r1->gestisci("GET", "/invia"), ["stato" => 405, "corpo" => "Metodo non permesso"]);
```

# Fase 2
Parametri: un percorso come `/eroi/{nome}` deve corrispondere a `/eroi/Ada` e passare al gestore l'array dei parametri (`["nome" => "Ada"]`). I parametri contengono lettere, cifre e `-`. Il corpo restituito dal gestore va **protetto** con `htmlspecialchars` se il gestore restituisce una stringa.

# Test 2
```php
$r2 = new Router();
$r2->aggiungi("GET", "/eroi/{nome}", fn($p) => "Eroe: " . $p["nome"]);
$r2->aggiungi("GET", "/mondi/{id}/livelli/{n}", fn($p) => $p["id"] . "#" . $p["n"]);
eq("parametro", $r2->gestisci("GET", "/eroi/Ada")["corpo"], "Eroe: Ada");
eq("due parametri", $r2->gestisci("GET", "/mondi/php/livelli/3")["corpo"], "php#3");
eq("non corrisponde", $r2->gestisci("GET", "/eroi/Ada/extra")["stato"], 404);
$r2->aggiungi("GET", "/eco/{t}", fn($p) => "<b>" . $p["t"] . "</b>");
eq("protezione html", $r2->gestisci("GET", "/eco/x")["corpo"], "&lt;b&gt;x&lt;/b&gt;");
```

# Fase 3
Risposte speciali: se il gestore restituisce un **array**, il corpo è il suo JSON (non protetto con htmlspecialchars). Se il gestore lancia `NonTrovato`, la risposta è `404` con il messaggio dell'eccezione; qualsiasi altra eccezione diventa `500` con corpo `"Errore interno"`.

# Test 3
```php
$r3 = new Router();
$r3->aggiungi("GET", "/api/eroe/{id}", function ($p) {
    if ($p["id"] === "0") throw new NonTrovato("Eroe inesistente");
    return ["id" => (int) $p["id"], "nome" => "Ada"];
});
$r3->aggiungi("GET", "/rotto", fn() => throw new RuntimeException("boom"));
eq("json", $r3->gestisci("GET", "/api/eroe/7"), ["stato" => 200, "corpo" => '{"id":7,"nome":"Ada"}']);
eq("non trovato", $r3->gestisci("GET", "/api/eroe/0"), ["stato" => 404, "corpo" => "Eroe inesistente"]);
eq("errore interno", $r3->gestisci("GET", "/rotto"), ["stato" => 500, "corpo" => "Errore interno"]);
```

# Suggerimenti
1. Salva le rotte come array di `[metodo, regex, gestore]`. Converti il percorso in regex con `preg_replace('/\{(\w+)\}/', '(?P<$1>[\w-]+)', $percorso)` e racchiudilo tra `#^` e `$#`.
2. In `gestisci` scorri le rotte: se la regex corrisponde ma il metodo è diverso ricordati che esiste (per il 405); se corrispondono entrambi, prendi i gruppi con nome da `$m` (le chiavi stringa) e chiama il gestore.
3. Avvolgi la chiamata in `try { ... } catch (NonTrovato $e) { ... } catch (Throwable $e) { ... }`; usa `is_array($risultato) ? json_encode($risultato) : htmlspecialchars($risultato, ENT_QUOTES)`.

# Soluzione
```php
<?php
class NonTrovato extends Exception {}

class Router {
    private array $rotte = [];

    public function aggiungi(string $metodo, string $percorso, callable $gestore): void {
        $regex = '#^' . preg_replace('/\{(\w+)\}/', '(?P<$1>[\w-]+)', $percorso) . '$#';
        $this->rotte[] = [$metodo, $regex, $gestore];
    }

    public function gestisci(string $metodo, string $percorso): array {
        $percorsoEsiste = false;
        foreach ($this->rotte as [$m, $regex, $gestore]) {
            if (!preg_match($regex, $percorso, $trovati)) continue;
            $percorsoEsiste = true;
            if ($m !== $metodo) continue;
            $parametri = array_filter($trovati, fn($k) => is_string($k), ARRAY_FILTER_USE_KEY);
            try {
                $risultato = $gestore($parametri);
            } catch (NonTrovato $e) {
                return ["stato" => 404, "corpo" => $e->getMessage()];
            } catch (Throwable $e) {
                return ["stato" => 500, "corpo" => "Errore interno"];
            }
            $corpo = is_array($risultato) ? json_encode($risultato) : htmlspecialchars((string) $risultato, ENT_QUOTES);
            return ["stato" => 200, "corpo" => $corpo];
        }
        if ($percorsoEsiste) return ["stato" => 405, "corpo" => "Metodo non permesso"];
        return ["stato" => 404, "corpo" => "Pagina non trovata"];
    }
}
```
