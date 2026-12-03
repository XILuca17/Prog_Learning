---
title: "Dizionari: chiave → valore"
type: code
xp: 25
---

# Spiegazione
Un **dizionario** associa delle **chiavi** a dei **valori**, tra graffe:

```python
eroe = {"nome": "Ada", "livello": 7}
eroe["nome"]          # 'Ada'
eroe["oro"] = 50      # aggiunge una chiave
eroe["livello"] += 1  # modifica
```

# Esempio
```python
capitali = {"Italia": "Roma", "Francia": "Parigi"}
print(capitali["Francia"])
```

# Esercizio
Crea il dizionario `drago` con `"nome": "Fiamma"` e `"vita": 100`, poi aggiungi la chiave `"elemento"` con valore `"fuoco"` e togli 30 alla vita.

# Codice
```python
# scrivi qui
```

# Test
```python
eq("drago", drago, {"nome": "Fiamma", "vita": 70, "elemento": "fuoco"})
```

# Suggerimenti
1. Crea il dizionario con le graffe.
2. Poi `drago["elemento"] = "fuoco"` e `drago["vita"] -= 30`.

# Soluzione
```python
drago = {"nome": "Fiamma", "vita": 100}
drago["elemento"] = "fuoco"
drago["vita"] -= 30
```
