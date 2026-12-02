# Aggiungere contenuti

Livelli, mondi, boss, pet e cosmetici sono **dati**. `npm test` controlla che siano completi e coerenti (`tests/data.test.mjs`), e `npm run validate` esegue davvero la soluzione di ogni livello.

| Cosa | Dove | Note |
|---|---|---|
| **Livello** | `content/<mondo>/sN/NN-nome.md` + elenco in `content/<mondo>/world.json` | Sezioni `# Spiegazione / Esempio / Esercizio / Codice / Test / Suggerimenti / Soluzione`. Tipi: `code`, `fill`, `bug`, `order`, `predict`, `boss`. |
| **Boss di sezione** | `boss` della sezione in `world.json` | `# Fase 1..3` + `# Test 1..3`: tre "vite", il codice iniziale non deve superare la fase 1. |
| **Mondo** | `content/<id>/world.json` + `content/index.json` | `runtime` deve esistere in `src/runtimes/registry.js`. |
| **Pet** | `src/game/config.js` (PETS) + disegno in `src/art/avatar.js` (PET_ART) | Pet passivi: basta un campo (`xpBonus`, `pointsBonus`, `shield`, `revive`, `streak`). Pet con aiuto: una funzione in `PET_HELPS` (`src/engine/pet-help.js`). |
| **Cosmetico** | `SHOP_BASE` in `src/game/rules.js` + disegno in `src/art/avatar.js` | La rarità si ricava dal prezzo; `chestOnly: true` per gli oggetti solo nelle casse. |
| **Aspetto dei boss** | `BOSS_DESIGNS` in `src/art/bosses.js` | 20×18 pixel; il colore dipende dal livello di ostilità. |
| **Bilanciamento** | `src/game/config.js` | PV, danni, probabilità delle casse, boost. |

**Mondo SQL**: i livelli si generano da `scripts/sql-course/course.py` con `npm run build:sql`. Il generatore crea i test dal risultato della soluzione di riferimento e verifica ogni livello con SQLite. Se riordini i livelli, alza `CONTENT_VERSIONS.sql` in `src/game/rules.js`.
