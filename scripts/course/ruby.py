# Corso di Ruby: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'ruby'
COMMENT = '# scrivi qui'
S = []


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start=None):
    d = dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol)
    if start:
        d['start'] = start
    return d


def M(sig):
    """Codice iniziale: un metodo vuoto da completare."""
    return f'def {sig}\n  # scrivi qui\nend\n'


# ------------------------------------------------------------ 1
sec('Primi passi', 'puts, testo e numeri, variabili, operazioni, interpolazione', [
 L('01-puts', 'Stampare con puts',
   """`puts` stampa un valore e va a capo. Il testo va tra virgolette:

```ruby
puts "Ciao!"
```

In Ruby non servono punti e virgola né parentesi.""",
   'puts "Benvenuto in PixelCode"',
   'Stampa esattamente la riga `Ciao, mondo!`',
   'puts "Ciao, mondo!"',
   'check("stampa Ciao, mondo!", OUTPUT.strip == "Ciao, mondo!", "atteso: Ciao, mondo!")',
   ['`puts "Ciao, mondo!"`', 'Attenzione a maiuscole e punteggiatura.']),
 L('02-numeri', 'Testo e numeri',
   """I numeri si scrivono senza virgolette e si possono calcolare. Per unire testo e numeri si usa `to_s` (che trasforma in testo) oppure l'interpolazione (prossimi livelli):

```ruby
puts 7 + 3            # 10
puts "Punti: " + 42.to_s
```""",
   'puts "Oro: " + (25 * 2).to_s',
   'Stampa `Risultato: 96` unendo il testo con il **calcolo** di `12 * 8` (usa `to_s`).',
   'puts "Risultato: " + (12 * 8).to_s',
   'check("stampa Risultato: 96", OUTPUT.strip == "Risultato: 96", "atteso: Risultato: 96")',
   ['`"Risultato: " + (12 * 8).to_s`', 'Senza `to_s` Ruby non unisce testo e numeri.']),
 L('03-variabili', 'Variabili',
   """Una variabile si crea assegnandole un valore. I nomi sono in minuscolo con il trattino basso (`punti_totali`):

```ruby
vite = 3
vite -= 1      # 2
vite += 5      # 7
```""",
   'oro = 50\noro += 10\nputs oro',
   'Crea `monete = 20`, poi **aggiungi 15** e infine **raddoppia**, aggiornando sempre la stessa variabile.',
   'monete = 20\nmonete += 15\nmonete *= 2',
   'eq("monete finali", monete, 70)',
   ['`monete += 15` e poi `monete *= 2`.', 'Alla fine vale 70.']),
 L('04-operatori', 'Divisione intera e resto',
   """Attenzione: tra due **interi** `/` fa la divisione **intera** (`7 / 2` → `3`). Per avere la virgola serve un decimale: `7 / 2.0` → `3.5`.

| | |
|---|---|
| `%` | resto: `17 % 5` → `2` |
| `**` | potenza: `2 ** 3` → `8` |""",
   'puts 17 / 5\nputs 17 % 5\nputs 17 / 5.0',
   '`totale = 100` minuti: calcola le ore piene in `ore` e i minuti avanzati in `minuti`.',
   'totale = 100\nore = totale / 60\nminuti = totale % 60',
   'eq("ore", ore, 1)\neq("minuti", minuti, 40)',
   ['Un\'ora ha 60 minuti; tra interi `/` è già intera.', '`totale / 60` e `totale % 60`.']),
 L('05-interpolazione', 'Valori nel testo: #{}',
   """Dentro le virgolette **doppie**, `#{...}` inserisce il valore di un'espressione:

```ruby
nome = "Ada"
livello = 7
puts "#{nome} è al livello #{livello + 1}"
```

Con le virgolette singole non succede.""",
   'oro = 30\nputs "Hai #{oro} monete, il doppio è #{oro * 2}"',
   'Con `eroe = "Luna"` e `livello = 4`, stampa `Luna è al livello 4, prossimo: 5` usando l\'interpolazione.',
   'eroe = "Luna"\nlivello = 4\nputs "#{eroe} è al livello #{livello}, prossimo: #{livello + 1}"',
   'check("frase giusta", OUTPUT.strip == "Luna è al livello 4, prossimo: 5", "atteso: Luna è al livello 4, prossimo: 5")',
   ['Virgolette doppie e `#{...}`.', 'Il prossimo livello è `#{livello + 1}`.']),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera, `puts` va a capo, `print` no, e `p` stampa la forma "da programmatore" (le stringhe con le virgolette).',
   'print "a"\nprint "b"\nputs',
   'x = 7\ny = 2\nputs x / y\nputs x / y.to_f\nprint "x", "y"\nputs\np "ciao"\nputs "#{x}#{y}"',
   ['`x / y.to_f` divide per 2.0.', '`p` mostra le virgolette, `puts` no.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Crea `prezzo = 12` e `quantita = 5`, poi `totale` con il loro prodotto.', 'eq("totale", totale, 60)', ['`totale = prezzo * quantita`', 'Definisci prima le variabili.']),
   ('Il cliente paga `pagato = 100`. Calcola `resto`, le monete da 20 (`monete20`) e l\'`avanzo`.', 'eq("resto", resto, 40)\neq("monete da 20", monete20, 2)\neq("avanzo", avanzo, 0)', ['`resto / 20` è già intera.', '`resto % 20`']),
   ('Stampa `5 pozioni x 12 = 60, resto 40` con l\'interpolazione.', 'check("scontrino", OUTPUT.include?("5 pozioni x 12 = 60, resto 40"), "atteso: 5 pozioni x 12 = 60, resto 40")', ['`puts "#{quantita} pozioni x #{prezzo} = #{totale}, resto #{resto}"`', 'Controlla spazi e virgola.']),
 ], 'prezzo = 12\nquantita = 5\ntotale = prezzo * quantita\npagato = 100\nresto = pagato - totale\nmonete20 = resto / 20\navanzo = resto % 20\nputs "#{quantita} pozioni x #{prezzo} = #{totale}, resto #{resto}"'))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'confronti, if, else, elsif, && || !, unless, case', [
 L('01-confronti', 'Vero o falso',
   """I confronti danno `true` o `false`: `==`, `!=`, `<`, `>`, `<=`, `>=`.

```ruby
puts 5 > 3       # true
puts 2 == 3      # false
```""",
   'p 5 > 3\np "a" == "a"',
   'Con `vite = 0`, crea `sconfitto` che vale `true` se le vite sono 0 (usa un confronto).',
   'vite = 0\nsconfitto = vite == 0',
   'eq("sconfitto", sconfitto, true)',
   ['Il confronto è `==`.', '`sconfitto = vite == 0`']),
 L('02-if', 'Se... allora: if',
   """`if` esegue il codice fino a `end` solo se la condizione è vera:

```ruby
if oro >= 100
  puts "Sei ricco!"
end
```""",
   'vita = 5\nif vita < 10\n  puts "Attento!"\nend',
   'Con `punti = 120`, stampa `Livello superato!` **solo se** i punti sono almeno 100.',
   'punti = 120\nif punti >= 100\n  puts "Livello superato!"\nend',
   'check("stampa il messaggio", OUTPUT.include?("Livello superato!"))',
   ['La condizione è `punti >= 100`.', 'Il blocco finisce con `end`.']),
 L('03-else', 'Altrimenti: else',
   """`else` dice cosa fare se la condizione è falsa. In Ruby un metodo restituisce l'**ultimo valore** calcolato, quindi spesso non serve `return`:

```ruby
def parita(n)
  if n % 2 == 0
    "pari"
  else
    "dispari"
  end
end
```

(I metodi `def` li vedrai bene più avanti.)""",
   'eta = 15\nif eta >= 18\n  puts "maggiorenne"\nelse\n  puts "minorenne"\nend',
   'Completa `segno(n)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   'def segno(n)\n  if n > 0\n    "positivo"\n  else\n    "non positivo"\n  end\nend',
   'eq("5", segno(5), "positivo")\neq("-2", segno(-2), "non positivo")\neq("0", segno(0), "non positivo")',
   ['La condizione è `n > 0`.', 'Le due stringhe nei due rami, senza `return`.'], start=M('segno(n)')),
 L('04-elsif', 'Più casi: elsif',
   """`elsif` aggiunge altri casi, controllati in ordine:

```ruby
if voto >= 9
  "ottimo"
elsif voto >= 6
  "sufficiente"
else
  "insufficiente"
end
```""",
   't = 18\nif t > 25\n  puts "caldo"\nelsif t > 15\n  puts "mite"\nelse\n  puts "freddo"\nend',
   'Completa `rango(punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   'def rango(punti)\n  if punti >= 90\n    "oro"\n  elsif punti >= 70\n    "argento"\n  elsif punti >= 50\n    "bronzo"\n  else\n    "nessuno"\n  end\nend',
   'eq("95", rango(95), "oro")\neq("70", rango(70), "argento")\neq("55", rango(55), "bronzo")\neq("10", rango(10), "nessuno")',
   ['Parti dalla soglia più alta.', 'Si scrive `elsif` (senza la e).'], start=M('rango(punti)')),
 L('05-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non). Ruby ha anche `unless` ("se non") e le condizioni **in fondo alla riga**:

```ruby
puts "Attento" if vita < 10
puts "Tutto ok" unless vita < 10
```""",
   'pioggia = false\nputs "Esco" unless pioggia\nputs "Ombrello!" if pioggia || false',
   'Completa `puo_entrare(eta, biglietto)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   'def puo_entrare(eta, biglietto)\n  (eta >= 12 && biglietto) || eta >= 65\nend',
   'eq("ragazzo con biglietto", puo_entrare(14, true), true)\neq("ragazzo senza", puo_entrare(14, false), false)\neq("bambino", puo_entrare(8, true), false)\neq("anziano", puo_entrare(70, false), true)',
   ['Due casi uniti da `||`.', 'L\'espressione stessa è il valore restituito.'], start=M('puo_entrare(eta, biglietto)')),
 L('06-case', 'Scegliere tra tanti: case',
   """`case ... when` confronta un valore con vari casi. Funziona anche con gli intervalli (`1..5`):

```ruby
nome = case giorno
       when 1 then "lunedì"
       when 6, 7 then "weekend"
       else "altro"
       end
```""",
   'voto = 7\nputs(case voto\n     when 9..10 then "ottimo"\n     when 6..8 then "buono"\n     else "da rifare"\n     end)',
   'Completa `valore(rarita)` con `case`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   'def valore(rarita)\n  case rarita\n  when "comune" then 1\n  when "raro" then 5\n  when "epico", "leggendario" then 20\n  else 0\n  end\nend',
   'eq("comune", valore("comune"), 1)\neq("raro", valore("raro"), 5)\neq("leggendario", valore("leggendario"), 20)\neq("altro", valore("boh"), 0)',
   ['`case rarita` poi i `when`.', 'Due valori nello stesso `when` separati da virgola.'], start=M('valore(rarita)')),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `pedaggio(eta)` con `case` e intervalli: 0 sotto i 10 anni, 5 dai 10 ai 64, 2 dai 65 in su.', 'eq("bambino", pedaggio(6), 0)\neq("adulto", pedaggio(30), 5)\neq("10 anni", pedaggio(10), 5)\neq("anziano", pedaggio(70), 2)', ['`when 0..9 then 0`', '`when 10..64 then 5`, `else 2`.']),
   ('Scrivi `puo_passare?(eta, monete)`: vero se le monete bastano. (In Ruby i metodi che rispondono sì/no finiscono con `?`.)', 'eq("bastano", puo_passare?(30, 5), true)\neq("non bastano", puo_passare?(30, 4), false)', ['`monete >= pedaggio(eta)`', 'Il `?` fa parte del nome.']),
   ('Scrivi `messaggio(eta, monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), "Passa pure")\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete")', ['Usa `puo_passare?`.', '`"Ti mancano #{pedaggio(eta) - monete} monete"`']),
 ], 'def pedaggio(eta)\n  case eta\n  when 0..9 then 0\n  when 10..64 then 5\n  else 2\n  end\nend\n\ndef puo_passare?(eta, monete)\n  monete >= pedaggio(eta)\nend\n\ndef messaggio(eta, monete)\n  puo_passare?(eta, monete) ? "Passa pure" : "Ti mancano #{pedaggio(eta) - monete} monete"\nend'))

# ------------------------------------------------------------ 3
sec('Ripetere', 'times, intervalli ed each, while, step, break e next, accumulatori', [
 L('01-times', 'Ripetere N volte: times',
   """In Ruby i numeri sanno ripetersi! `n.times` esegue il **blocco** (tra `do ... end` o tra graffe) n volte; `|i|` riceve il numero del giro, da 0:

```ruby
3.times do |i|
  puts "giro #{i}"
end
```""",
   '3.times { puts "eco" }',
   'Stampa i numeri da 0 a 4, uno per riga, con `times`.',
   '5.times do |i|\n  puts i\nend',
   'eq("da 0 a 4", OUTPUT.split, %w[0 1 2 3 4])',
   ['`5.times do |i| ... end`', 'Nel blocco `puts i`.']),
 L('02-range', 'Intervalli ed each',
   """Un **intervallo** `1..5` va da 1 a 5 compreso; `1...5` esclude il 5. Con `each` si scorre:

```ruby
(1..3).each do |n|
  puts n * 10
end
```""",
   '(1..4).each { |n| puts "*" * n }',
   'Completa `somma_fino(n)`: la somma da 1 a n con un intervallo, `each` e un accumulatore.',
   'def somma_fino(n)\n  totale = 0\n  (1..n).each do |i|\n    totale += i\n  end\n  totale\nend',
   'eq("fino a 4", somma_fino(4), 10)\neq("fino a 100", somma_fino(100), 5050)\neq("fino a 0", somma_fino(0), 0)',
   ['Parti da `totale = 0`.', 'Alla fine scrivi `totale` da solo: è il valore restituito.'], start=M('somma_fino(n)')),
 L('03-step', 'Saltare e scendere',
   """- `1.step(10, 3)` → 1, 4, 7, 10
- `10.downto(1)` → da 10 a 1
- `(0..10).step(2)` → 0, 2, 4, …""",
   '10.downto(8) { |n| puts n }',
   'Stampa il conto alla rovescia `10 8 6 4 2`, un numero per riga.',
   '10.step(2, -2) { |n| puts n }',
   'eq("10 8 6 4 2", OUTPUT.split, %w[10 8 6 4 2])',
   ['`10.step(2, -2)` scende di 2 fino a 2.', 'Oppure `10.downto(1)` con un `if n.even?`.']),
 L('04-while', 'Finché è vero: while',
   """`while condizione ... end` ripete finché la condizione è vera (`until` è il contrario: finché è falsa):

```ruby
vite = 3
while vite > 0
  vite -= 1
end
```""",
   'n = 1\nwhile n < 100\n  n *= 2\nend\nputs n',
   'Completa `anni_per_raddoppio(soldi)`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   'def anni_per_raddoppio(soldi)\n  obiettivo = soldi * 2\n  anni = 0\n  while soldi < obiettivo\n    soldi *= 1.1\n    anni += 1\n  end\n  anni\nend',
   'eq("da 100", anni_per_raddoppio(100), 8)\neq("da 1", anni_per_raddoppio(1), 8)',
   ['Salva l\'obiettivo prima del ciclo.', 'In Ruby non esiste `++`: usa `anni += 1`.'], start=M('anni_per_raddoppio(soldi)')),
 L('05-break-next', 'Uscire o saltare: break e next',
   """- `break` esce dal ciclo (e può restituire un valore: `break n`)
- `next` passa al giro successivo""",
   '(1..10).each do |n|\n  break if n == 5\n  next if n.even?\n  puts n\nend',
   'Completa `primo_multiplo(numeri, k)`: il primo numero multiplo di k, oppure `nil`. Usa `each` e fermati appena lo trovi.',
   'def primo_multiplo(numeri, k)\n  trovato = nil\n  numeri.each do |n|\n    if n % k == 0\n      trovato = n\n      break\n    end\n  end\n  trovato\nend',
   'eq("multiplo di 7", primo_multiplo([3, 14, 21], 7), 14)\neq("nessuno", primo_multiplo([1, 2, 4], 3), nil)',
   ['Salva il numero e poi `break`.', 'Alla fine restituisci `trovato`.'], start=M('primo_multiplo(numeri, k)')),
 L('06-annidati', 'Cicli annidati',
   """Per ogni giro del ciclo esterno, quello interno fa tutti i suoi giri. Per aggiungere a un array: `lista << valore`.

```ruby
(1..2).each do |r|
  (1..3).each do |c|
    puts "#{r},#{c}"
  end
end
```""",
   '(1..2).each { |i| (1..2).each { |j| print i * j, " " } }\nputs',
   'Completa `tabellina(n)`: un array con i prodotti `i * j` per i e j da 1 a n (prima quelli con i = 1…).',
   'def tabellina(n)\n  risultati = []\n  (1..n).each do |i|\n    (1..n).each do |j|\n      risultati << i * j\n    end\n  end\n  risultati\nend',
   'eq("n = 2", tabellina(2), [1, 2, 2, 4])\neq("n = 3", tabellina(3).size, 9)',
   ['Parti da `risultati = []`.', 'Due `each` annidati con `risultati << i * j`.'], start=M('tabellina(n)')),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `pari_fino(n)`: l\'array dei pari da 2 a n.', 'eq("fino a 10", pari_fino(10), [2, 4, 6, 8, 10])\neq("fino a 1", pari_fino(1), [])', ['`2.step(n, 2)` e `<<`.', 'Oppure `(2..n).step(2).to_a`.']),
   ('Scrivi `scale(piani)`: quante scale servono se ognuna sale 3 piani. Usa un `while`.', 'eq("10 piani", scale(10), 4)\neq("9 piani", scale(9), 3)\neq("0", scale(0), 0)', ['`saliti = 0`, `n = 0`.', '`while saliti < piani`']),
   ('Scrivi `quadrato(n)`: una stringa di n righe con n `#`, separate da `"\\n"`.', 'eq("2", quadrato(2), "##\\n##")\neq("3", quadrato(3).count("#"), 9)', ['Raccogli le righe in un array.', '`righe.join("\\n")`']),
 ], 'def pari_fino(n)\n  r = []\n  2.step(n, 2) { |i| r << i }\n  r\nend\n\ndef scale(piani)\n  saliti = 0\n  n = 0\n  while saliti < piani\n    saliti += 3\n    n += 1\n  end\n  n\nend\n\ndef quadrato(n)\n  righe = []\n  n.times { righe << "#" * n }\n  righe.join("\\n")\nend'))

# ------------------------------------------------------------ 4
sec('Metodi', 'def, ritorno implicito, valori predefiniti, parametri con nome, metodi ? e !', [
 L('01-def', 'Definire un metodo',
   """Un metodo si definisce con `def` e finisce con `end`. Restituisce l'**ultimo valore** calcolato (o quello di `return`):

```ruby
def doppio(n)
  n * 2
end
puts doppio(5)   # 10
```""",
   'def area(b, h)\n  b * h\nend\nputs area(3, 4)',
   'Definisci `media(a, b)` che restituisce la media (con la virgola: usa `/ 2.0`).',
   'def media(a, b)\n  (a + b) / 2.0\nend',
   'eq("4 e 6", media(4, 6), 5)\neq("1 e 2", media(1, 2), 1.5)',
   ['Dividi per `2.0`, non per `2`.', '`(a + b) / 2.0`']),
 L('02-return', 'Uscire prima: return',
   """`return` esce subito dal metodo. È utile per gestire i casi particolari all'inizio (*guard clause*):

```ruby
def inverso(x)
  return nil if x == 0
  1.0 / x
end
```""",
   'def iniziale(nome)\n  return "?" if nome.empty?\n  nome[0]\nend\nputs iniziale("Ada")',
   'Definisci `sconto(prezzo, eta)`: se l\'età è sotto i 12 restituisci subito 0 (gratis), altrimenti il prezzo pieno; se l\'età è almeno 65, metà prezzo.',
   'def sconto(prezzo, eta)\n  return 0 if eta < 12\n  return prezzo / 2.0 if eta >= 65\n  prezzo\nend',
   'eq("bambino", sconto(10, 8), 0)\neq("adulto", sconto(10, 30), 10)\neq("anziano", sconto(10, 70), 5)',
   ['`return 0 if eta < 12`', 'L\'ultima riga è il prezzo pieno.']),
 L('03-default', 'Valori predefiniti',
   """Un parametro può avere un valore predefinito:

```ruby
def saluta(nome, saluto = "Ciao")
  "#{saluto} #{nome}"
end
saluta("Ada")          # "Ciao Ada"
saluta("Ada", "Ehi")   # "Ehi Ada"
```""",
   'def potenza(b, e = 2)\n  b ** e\nend\nputs potenza(3), potenza(2, 5)',
   'Definisci `prezzo_finale(prezzo, sconto = 0)` (sconto in percentuale).',
   'def prezzo_finale(prezzo, sconto = 0)\n  prezzo * (100 - sconto) / 100.0\nend',
   'eq("senza sconto", prezzo_finale(50), 50)\neq("20%", prezzo_finale(50, 20), 40)',
   ['`sconto = 0` tra i parametri.', 'Dividi per `100.0`.']),
 L('04-keyword', 'Parametri con nome',
   """I **parametri con nome** (*keyword arguments*) si passano scrivendo il nome: più chiari e in qualsiasi ordine.

```ruby
def crea_eroe(nome:, classe: "guerriero")
  "#{nome} il #{classe}"
end
crea_eroe(nome: "Ada", classe: "mago")
crea_eroe(nome: "Bob")
```""",
   'def rettangolo(base:, altezza:)\n  base * altezza\nend\nputs rettangolo(altezza: 2, base: 5)',
   'Definisci `firma(nome:, ruolo: nil)`: restituisce `"Ada"` oppure `"Ada, maga"` se il ruolo c\'è.',
   'def firma(nome:, ruolo: nil)\n  ruolo ? "#{nome}, #{ruolo}" : nome\nend',
   'eq("senza ruolo", firma(nome: "Ada"), "Ada")\neq("con ruolo", firma(ruolo: "maga", nome: "Ada"), "Ada, maga")',
   ['`def firma(nome:, ruolo: nil)`', 'Un ternario su `ruolo`.']),
 L('05-predicati', 'Metodi con ? e !',
   """Convenzioni dei nomi in Ruby:

- `?` alla fine: il metodo risponde **sì/no** (`vuoto?`, `even?`, `include?`)
- `!` alla fine: versione "pericolosa", di solito **modifica** l'oggetto stesso (`upcase!`, `sort!`)

```ruby
4.even?             # true
s = "ciao"
s.upcase!           # ora s è "CIAO"
```""",
   'puts 7.odd?\nnomi = ["b", "a"]\nnomi.sort!\np nomi',
   'Definisci `bisestile?(anno)`: divisibile per 4 ma non per 100, oppure divisibile per 400.',
   'def bisestile?(anno)\n  (anno % 4 == 0 && anno % 100 != 0) || anno % 400 == 0\nend',
   'eq("2024", bisestile?(2024), true)\neq("1900", bisestile?(1900), false)\neq("2000", bisestile?(2000), true)\neq("2023", bisestile?(2023), false)',
   ['Il `?` fa parte del nome: `def bisestile?(anno)`.', '`(anno % 4 == 0 && anno % 100 != 0) || anno % 400 == 0`']),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per metodi.', [
   ('Scrivi `celsius_a_fahrenheit(c)` (F = C × 9 / 5 + 32, con la virgola).', 'eq("0", celsius_a_fahrenheit(0), 32)\neq("37", celsius_a_fahrenheit(37), 98.6)', ['`c * 9 / 5.0 + 32`', 'Usa un decimale per non perdere la virgola.']),
   ('Scrivi `descrivi(c, unita: "C")` → `"20 C"` o, con `unita: "F"`, `"68.0 F"`.', 'eq("celsius", descrivi(20), "20 C")\neq("fahrenheit", descrivi(20, unita: "F"), "68.0 F")', ['Parametro con nome `unita: "C"`.', 'Se `unita == "F"` converti.']),
   ('Scrivi `gelo?(c)`: vero se la temperatura è sotto lo zero.', 'eq("gelo", gelo?(-3), true)\neq("no", gelo?(5), false)\neq("zero", gelo?(0), false)', ['`c < 0`', 'Il nome finisce con `?`.']),
 ], 'def celsius_a_fahrenheit(c)\n  c * 9 / 5.0 + 32\nend\n\ndef descrivi(c, unita: "C")\n  return "#{celsius_a_fahrenheit(c)} F" if unita == "F"\n  "#{c} C"\nend\n\ndef gelo?(c)\n  c < 0\nend'))

# ------------------------------------------------------------ 5
sec('Stringhe', 'indici e lunghezza, maiuscole e spazi, split e join, cercare, gsub', [
 L('01-indici', 'Lettere e posizioni',
   """```ruby
parola = "pixel"
parola[0]       # "p"
parola[-1]      # "l" (l'ultimo)
parola[1..3]    # "ixe"
parola.length   # 5
```""",
   'nome = "Ada"\nputs nome[1], nome.length',
   'Definisci `codice(nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   'def codice(nome)\n  nome[0, 3] + nome[-2..]\nend',
   'eq("Leonardo", codice("Leonardo"), "Leodo")\neq("Pixel", codice("Pixel"), "Pixel")',
   ['Le prime 3: `nome[0, 3]` (da 0, lunghe 3).', 'Le ultime 2: `nome[-2..]`.']),
 L('02-metodi', 'Maiuscole e spazi',
   """```ruby
"  Ciao  ".strip      # "Ciao"
"ciao".upcase         # "CIAO"
"CIAO".downcase       # "ciao"
"ada".capitalize      # "Ada"
"ah" * 3              # "ahahah"
```""",
   'puts "  drago rosso ".strip.upcase',
   'Definisci `pulisci(nome)`: toglie gli spazi ai lati e mette la maiuscola solo all\'inizio (`"  aDA "` → `"Ada"`).',
   'def pulisci(nome)\n  nome.strip.capitalize\nend',
   'eq("aDA", pulisci("  aDA "), "Ada")\neq("bob", pulisci("bob"), "Bob")',
   ['I metodi si concatenano con il punto.', '`nome.strip.capitalize`']),
 L('03-split-join', 'Spezzare e unire',
   """- `testo.split` spezza sugli spazi in un **array** (`split(",")` su un altro separatore)
- `array.join("-")` unisce

```ruby
"a b c".split          # ["a", "b", "c"]
["x", "y"].join(", ")  # "x, y"
```""",
   'p "il gatto nero".split\nputs %w[a b c].join("-")',
   'Definisci `slug(titolo)`: minuscolo e parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).',
   'def slug(titolo)\n  titolo.downcase.split.join("-")\nend',
   'eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso")\neq("spazi doppi", slug("  Bit  Farm "), "bit-farm")',
   ['`split` senza argomenti ignora gli spazi in più.', '`titolo.downcase.split.join("-")`']),
 L('04-cercare', 'Cercare e contare',
   """```ruby
"banana".include?("nan")     # true
"banana".start_with?("ba")   # true
"banana".count("a")          # 3
"banana".index("n")          # 2
```""",
   'f = "banana"\nputs f.include?("nan"), f.count("a")',
   'Definisci `vocali(testo)`: quante vocali (maiuscole o minuscole) contiene. (`count("aeiou")` conta tutte quelle lettere.)',
   'def vocali(testo)\n  testo.downcase.count("aeiou")\nend',
   'eq("Pixel", vocali("Pixel"), 2)\neq("AEIOU", vocali("AEIOU"), 5)\neq("nessuna", vocali("brr"), 0)',
   ['Prima `downcase`.', '`count("aeiou")` conta ognuna di quelle lettere.']),
 L('05-gsub', 'Sostituire: sub e gsub',
   """- `sub(a, b)` sostituisce la **prima** occorrenza
- `gsub(a, b)` le sostituisce **tutte** (g = globale)

```ruby
"ciao ciao".gsub("ciao", "hey")   # "hey hey"
```""",
   'puts "1.000.000".gsub(".", "")',
   'Definisci `censura(frase, parola)`: ogni occorrenza della parola diventa tanti `*` quante sono le sue lettere.',
   'def censura(frase, parola)\n  frase.gsub(parola, "*" * parola.length)\nend',
   'eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")\neq("niente", censura("tutto ok", "bug"), "tutto ok")',
   ['`"*" * parola.length`', '`frase.gsub(parola, ...)`']),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `acronimo(frase)`: le iniziali maiuscole delle parole.', 'eq("PNG", acronimo("portable network graphics"), "PNG")\neq("spazi", acronimo("  ciao  mondo "), "CM")', ['`frase.split` e la prima lettera di ognuna.', 'Unisci e poi `upcase`.']),
   ('Scrivi `palindroma?(s)`: vera se, senza spazi e in minuscolo, si legge uguale al contrario (`reverse`).', 'eq("anna", palindroma?("Anna"), true)\neq("frase", palindroma?("I topi non avevano nipoti"), true)\neq("no", palindroma?("pixel"), false)', ['`p = s.delete(" ").downcase`', '`p == p.reverse`']),
   ('Scrivi `parola_piu_lunga(frase)` (a parità, la prima).', 'eq("lunga", parola_piu_lunga("il drago dormiva sereno"), "dormiva")\neq("parità", parola_piu_lunga("re su"), "re")', ['Scorri le parole tenendo la migliore.', 'Aggiorna solo se strettamente più lunga.']),
 ], 'def acronimo(frase)\n  r = ""\n  frase.split.each { |p| r += p[0] }\n  r.upcase\nend\n\ndef palindroma?(s)\n  p = s.delete(" ").downcase\n  p == p.reverse\nend\n\ndef parola_piu_lunga(frase)\n  migliore = ""\n  frase.split.each { |p| migliore = p if p.length > migliore.length }\n  migliore\nend'))

# ------------------------------------------------------------ 6
sec('Array', 'creare, aggiungere e togliere, map, select, sort_by, sum e max', [
 L('01-array', 'Creare un array',
   """```ruby
zaino = ["spada", "pozione", "mappa"]
zaino[0]        # "spada"
zaino.last      # "mappa"
zaino.size      # 3
%w[a b c]       # scorciatoia per ["a", "b", "c"]
```""",
   'n = [4, 8, 15]\nputs n[1], n.size, n.first',
   'Crea l\'array `pianeti` con `"Mercurio"`, `"Venere"`, `"Terra"` e la variabile `ultimo` con l\'ultimo elemento (usa un metodo o un indice, non il nome).',
   'pianeti = ["Mercurio", "Venere", "Terra"]\nultimo = pianeti.last',
   'eq("pianeti", pianeti, ["Mercurio", "Venere", "Terra"])\neq("ultimo", ultimo, "Terra")',
   ['Gli elementi tra `[ ]`.', '`pianeti.last` oppure `pianeti[-1]`.']),
 L('02-aggiungere', 'Aggiungere e togliere',
   """- `a << x` o `a.push(x)`: aggiunge in fondo
- `a.pop`: toglie l'ultimo
- `a.shift`: toglie il primo
- `a.delete(x)`: toglie tutti gli `x`""",
   'p = [1, 2]\np << 3\nputs p.pop, p.size',
   'Definisci `turno(coda, nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce (la coda viene modificata).',
   'def turno(coda, nuovo)\n  coda << nuovo\n  coda.shift\nend',
   'c = ["Ada", "Bob"]\neq("esce il primo", turno(c, "Cid"), "Ada")\neq("coda aggiornata", c, ["Bob", "Cid"])',
   ['`coda << nuovo`', 'L\'ultima riga `coda.shift` è il valore restituito.'], start=M('turno(coda, nuovo)')),
 L('03-map', 'Trasformare: map',
   """`map` crea un nuovo array applicando il blocco a ogni elemento:

```ruby
[1, 2, 3].map { |n| n * 10 }    # [10, 20, 30]
%w[a b].map(&:upcase)           # ["A", "B"]  (scorciatoia)
```""",
   'p [10, 20].map { |x| x * 2 }',
   'Definisci `lunghezze(parole)` con `map`.',
   'def lunghezze(parole)\n  parole.map { |p| p.length }\nend',
   'eq("lunghezze", lunghezze(%w[re drago elfo]), [2, 5, 4])',
   ['`parole.map { |p| p.length }`', 'Oppure `parole.map(&:length)`.'], start=M('lunghezze(parole)')),
 L('04-select', 'Selezionare: select e reject',
   """- `select` tiene gli elementi per cui il blocco è vero
- `reject` li scarta
- `find` restituisce il primo che va bene

```ruby
[1, 2, 3, 4].select(&:even?)        # [2, 4]
[3, 8, 12].find { |n| n > 5 }       # 8
```""",
   'p [4, 7, 9].select { |v| v >= 6 }',
   'Definisci `sopra_media(numeri)`: i numeri maggiori della media (`sum` somma un array).',
   'def sopra_media(numeri)\n  media = numeri.sum / numeri.size.to_f\n  numeri.select { |n| n > media }\nend',
   'eq("sopra", sopra_media([1, 5, 9, 3]), [5, 9])',
   ['La media con la virgola: `numeri.sum / numeri.size.to_f`.', 'Poi `select`.'], start=M('sopra_media(numeri)')),
 L('05-sort', 'Ordinare: sort e sort_by',
   """- `sort` ordina (crescente)
- `sort_by { |x| criterio }` ordina secondo un criterio
- `reverse` rovescia; `max_by`, `min_by` trovano il massimo/minimo secondo un criterio

```ruby
%w[kiwi banana fico].sort_by(&:length)   # ["fico", "kiwi", "banana"]
```""",
   'p [5, 20, 3].sort\np [5, 20, 3].sort.reverse',
   'Definisci `podio(punteggi)`: i 3 punteggi più alti, dal più alto (`first(3)` prende i primi 3).',
   'def podio(punteggi)\n  punteggi.sort.reverse.first(3)\nend',
   'p = [40, 90, 10, 70, 85]\neq("podio", podio(p), [90, 85, 70])\neq("originale intatto", p, [40, 90, 10, 70, 85])',
   ['`sort` restituisce un nuovo array.', '`.sort.reverse.first(3)`'], start=M('podio(punteggi)')),
 L('06-somme', 'Somme, massimi e conteggi',
   """```ruby
[1, 2, 3].sum              # 6
[3, 9, 1].max              # 9
[1, 2, 3].count(&:odd?)    # 2
[1, 1, 2].uniq             # [1, 2]
[[1, 2], [3]].flatten      # [1, 2, 3]
```""",
   'v = [7, 9, 6]\nputs v.sum, v.max, v.count { |x| x > 6 }',
   'Definisci `media_senza_estremi(voti)`: la media dopo aver tolto un minimo e un massimo (almeno 3 voti).',
   'def media_senza_estremi(voti)\n  (voti.sum - voti.min - voti.max) / (voti.size - 2).to_f\nend',
   'eq("4 voti", media_senza_estremi([5, 8, 7, 10]), 7.5)\neq("3 voti", media_senza_estremi([1, 6, 9]), 6)',
   ['`voti.sum - voti.min - voti.max`', 'Dividi per `(voti.size - 2).to_f`.'], start=M('media_senza_estremi(voti)')),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `aggiungi_unico(lista, oggetto)`: aggiunge l\'oggetto solo se non c\'è già e restituisce la lista.', 'eq("aggiunto", aggiungi_unico(["a"], "b"), ["a", "b"])\neq("doppione", aggiungi_unico(["a"], "a"), ["a"])', ['`lista << oggetto unless lista.include?(oggetto)`', 'Poi restituisci `lista`.']),
   ('Scrivi `nomi_costosi(oggetti, soglia)`: riceve array `[nome, prezzo]` e restituisce i nomi con prezzo almeno uguale alla soglia, in ordine alfabetico.', 'eq("costosi", nomi_costosi([["spada", 50], ["arco", 70], ["mela", 1]], 50), ["arco", "spada"])', ['`select { |nome, prezzo| prezzo >= soglia }` (le coppie si "spacchettano")', 'Poi `map(&:first).sort`.']),
   ('Scrivi `piu_caro(oggetti)`: il nome dell\'oggetto con il prezzo più alto (`max_by`).', 'eq("più caro", piu_caro([["spada", 50], ["arco", 70]]), "arco")', ['`oggetti.max_by { |_, prezzo| prezzo }`', 'Poi `.first` per il nome.']),
 ], 'def aggiungi_unico(lista, oggetto)\n  lista << oggetto unless lista.include?(oggetto)\n  lista\nend\n\ndef nomi_costosi(oggetti, soglia)\n  oggetti.select { |_, prezzo| prezzo >= soglia }.map(&:first).sort\nend\n\ndef piu_caro(oggetti)\n  oggetti.max_by { |_, prezzo| prezzo }.first\nend'))

# ------------------------------------------------------------ 7
sec('Hash e simboli', 'simboli, hash, aggiungere, each, fetch, contare, group_by', [
 L('01-simboli', 'Simboli e hash',
   """Un **hash** associa chiavi e valori. Le chiavi sono spesso **simboli** (`:nome`): etichette leggere, scritte con i due punti davanti.

```ruby
eroe = { nome: "Ada", livello: 7 }   # chiavi :nome e :livello
eroe[:nome]          # "Ada"
eroe[:oro] = 50      # aggiunge
eroe[:livello] += 1  # modifica
```""",
   'capitali = { italia: "Roma", francia: "Parigi" }\nputs capitali[:francia]',
   'Crea l\'hash `drago` con `nome: "Fiamma"` e `vita: 100`; poi aggiungi `elemento: "fuoco"` e togli 30 alla vita.',
   'drago = { nome: "Fiamma", vita: 100 }\ndrago[:elemento] = "fuoco"\ndrago[:vita] -= 30',
   'eq("drago", drago, { nome: "Fiamma", vita: 70, elemento: "fuoco" })',
   ['`{ chiave: valore }` crea chiavi simbolo.', 'Si legge e si scrive con `drago[:vita]`.']),
 L('02-fetch', 'Chiavi che mancano: fetch e default',
   """Leggere una chiave che manca dà `nil`. Per un valore di riserva:

```ruby
prezzi = { spada: 50 }
prezzi.fetch(:arco, 0)     # 0
prezzi.key?(:spada)        # true
```""",
   'p = { mela: 1 }\nputs p.fetch(:pera, "non disponibile")',
   'Definisci `prezzo(listino, oggetto)`: il prezzo, oppure `-1` se l\'oggetto manca.',
   'def prezzo(listino, oggetto)\n  listino.fetch(oggetto, -1)\nend',
   'eq("presente", prezzo({ spada: 50 }, :spada), 50)\neq("assente", prezzo({ spada: 50 }, :arco), -1)',
   ['`listino.fetch(oggetto, -1)`', 'Il secondo argomento è il valore di riserva.'], start=M('prezzo(listino, oggetto)')),
 L('03-each', 'Scorrere un hash',
   """`each` sugli hash dà coppie chiave e valore; funzionano anche `select`, `map`, `sort_by`…

```ruby
voti.each do |nome, voto|
  puts "#{nome}: #{voto}"
end
voti.select { |_, v| v >= 6 }.keys
```""",
   'v = { ada: 9, bob: 6 }\nv.each { |n, x| puts "#{n} #{x}" }',
   'Definisci `promossi(voti)`: i nomi (chiavi) con voto almeno 6, in ordine alfabetico.',
   'def promossi(voti)\n  voti.select { |_, v| v >= 6 }.keys.sort\nend',
   'eq("promossi", promossi({ "Zoe" => 7, "Bob" => 5, "Ada" => 6 }), ["Ada", "Zoe"])',
   ['`select { |_, v| v >= 6 }`', 'Poi `.keys.sort`.'], start=M('promossi(voti)')),
 L('04-contare', 'Contare: Hash.new(0) e tally',
   """`Hash.new(0)` crea un hash dove le chiavi mancanti valgono **0**: perfetto per contare.

```ruby
c = Hash.new(0)
"mamma".each_char { |l| c[l] += 1 }
```

E c'è anche la scorciatoia: `%w[a b a].tally` → `{"a"=>2, "b"=>1}`.""",
   'c = Hash.new(0)\n%w[x y x].each { |l| c[l] += 1 }\nputs c["x"], c["z"]',
   'Definisci `conta_parole(frase)`: un hash parola (minuscola) → quante volte compare.',
   'def conta_parole(frase)\n  c = Hash.new(0)\n  frase.downcase.split.each { |p| c[p] += 1 }\n  c\nend',
   'eq("conteggi", conta_parole("Il gatto e il topo"), { "il" => 2, "gatto" => 1, "e" => 1, "topo" => 1 })',
   ['`c = Hash.new(0)`', 'Oppure `frase.downcase.split.tally`.'], start=M('conta_parole(frase)')),
 L('05-group-by', 'Raggruppare: group_by',
   """`group_by` divide gli elementi in un hash secondo un criterio:

```ruby
%w[re elfo su orco].group_by(&:length)
# { 2 => ["re", "su"], 4 => ["elfo", "orco"] }
```""",
   'p (1..6).group_by(&:even?)[true]',
   'Definisci `per_iniziale(nomi)`: un hash iniziale → nomi con quell\'iniziale.',
   'def per_iniziale(nomi)\n  nomi.group_by { |n| n[0] }\nend',
   'eq("gruppi", per_iniziale(%w[Ada Bob Alan]), { "A" => %w[Ada Alan], "B" => ["Bob"] })',
   ['`group_by { |n| n[0] }`', 'L\'ordine degli elementi resta quello originale.'], start=M('per_iniziale(nomi)')),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in hash.', [
   ('Scrivi `inventario(oggetti)`: un hash oggetto → quantità.', 'eq("inventario", inventario(%w[spada pozione pozione]), { "spada" => 1, "pozione" => 2 })', ['`oggetti.tally`', 'Oppure con `Hash.new(0)`.']),
   ('Scrivi `piu_frequente(oggetti)`: il più presente (a parità, il primo in ordine alfabetico).', 'eq("frequente", piu_frequente(%w[b a b a c]), "a")', ['Ordina le coppie per `[-quantità, nome]`.', '`inventario(oggetti).min_by { |nome, n| [-n, nome] }.first`']),
   ('Scrivi `mancanti(richiesti, posseduti)`: gli oggetti richiesti che non possiedi, in ordine alfabetico e senza doppioni (`-` tra array toglie gli elementi).', 'eq("mancanti", mancanti(%w[mappa corda torcia mappa], ["corda"]), %w[mappa torcia])', ['`(richiesti - posseduti)`', 'Poi `.uniq.sort`.']),
 ], 'def inventario(oggetti)\n  oggetti.tally\nend\n\ndef piu_frequente(oggetti)\n  inventario(oggetti).min_by { |nome, n| [-n, nome] }.first\nend\n\ndef mancanti(richiesti, posseduti)\n  (richiesti - posseduti).uniq.sort\nend'))

# ------------------------------------------------------------ 8
sec('Blocchi', 'yield, block_given?, lambda, each_with_index, reduce, each_with_object', [
 L('01-yield', 'I tuoi metodi con blocco: yield',
   """Anche i tuoi metodi possono ricevere un **blocco**: `yield` lo esegue (passandogli dei valori).

```ruby
def due_volte
  yield
  yield
end
due_volte { puts "eco" }

def per_ogni_pari(lista)
  lista.each { |x| yield x if x.even? }
end
```""",
   'def saluta\n  yield "Ada"\nend\nsaluta { |n| puts "Ciao #{n}" }',
   'Definisci `ripeti(n)` che esegue il blocco n volte passandogli il numero del giro (da 1), e restituisce un array con i risultati del blocco.',
   'def ripeti(n)\n  risultati = []\n  (1..n).each { |i| risultati << yield(i) }\n  risultati\nend',
   'eq("quadrati", ripeti(3) { |i| i * i }, [1, 4, 9])\neq("zero", ripeti(0) { |i| i }, [])',
   ['`yield(i)` restituisce il valore del blocco.', 'Raccogli con `risultati << yield(i)`.'], start=M('ripeti(n)')),
 L('02-block-given', 'Blocco facoltativo: block_given?',
   """`block_given?` dice se chi chiama ha passato un blocco: così il blocco diventa facoltativo.

```ruby
def formatta(x)
  block_given? ? yield(x) : x.to_s
end
```""",
   'def prova\n  block_given? ? "con blocco" : "senza"\nend\nputs prova, prova {}',
   'Definisci `trasforma(lista)`: se c\'è un blocco lo applica a ogni elemento, altrimenti restituisce una copia della lista.',
   'def trasforma(lista)\n  return lista.dup unless block_given?\n  lista.map { |x| yield x }\nend',
   'eq("con blocco", trasforma([1, 2]) { |x| x * 10 }, [10, 20])\neq("senza blocco", trasforma([1, 2]), [1, 2])',
   ['`return lista.dup unless block_given?`', 'Poi `lista.map { |x| yield x }`.'], start=M('trasforma(lista)')),
 L('03-lambda', 'Blocchi in una variabile: lambda',
   """Una **lambda** è un blocco salvato in una variabile, da chiamare quando vuoi con `.call` o `.()`:

```ruby
doppio = ->(n) { n * 2 }
doppio.call(5)    # 10
doppio.(5)        # 10
[1, 2].map(&doppio)   # [2, 4]
```""",
   'quadrato = ->(x) { x * x }\nputs quadrato.call(9)',
   'Definisci `moltiplicatore(k)` che **restituisce** una lambda che moltiplica per k.',
   'def moltiplicatore(k)\n  ->(x) { x * k }\nend',
   'triplo = moltiplicatore(3)\neq("triplo", triplo.call(5), 15)\neq("con map", [1, 2].map(&moltiplicatore(2)), [2, 4])',
   ['`->(x) { x * k }`', 'La lambda "ricorda" k.'], start=M('moltiplicatore(k)')),
 L('04-with-index', 'Con l\'indice: each_with_index',
   """`each_with_index` passa anche la posizione; `map.with_index(1)` numera partendo da 1:

```ruby
%w[a b].each_with_index { |x, i| puts "#{i}: #{x}" }
%w[a b].map.with_index(1) { |x, i| "#{i}. #{x}" }
```""",
   '%w[oro argento].each_with_index { |m, i| puts "#{i + 1} #{m}" }',
   'Definisci `pagella(nomi, voti)`: righe come `"1. Ada: 9"` (`zip` accoppia due array).',
   'def pagella(nomi, voti)\n  nomi.zip(voti).map.with_index(1) { |(n, v), i| "#{i}. #{n}: #{v}" }\nend',
   'eq("pagella", pagella(%w[Ada Bob], [9, 7]), ["1. Ada: 9", "2. Bob: 7"])',
   ['`nomi.zip(voti)` dà `[["Ada", 9], ["Bob", 7]]`.', '`map.with_index(1) { |(n, v), i| ... }`'], start=M('pagella(nomi, voti)')),
 L('05-reduce', 'Riassumere: reduce',
   """`reduce` (o `inject`) combina tutti gli elementi in un valore, con un accumulatore:

```ruby
[1, 2, 3].reduce(0) { |somma, n| somma + n }   # 6
[2, 3, 4].reduce(:*)                           # 24
```""",
   'puts (1..5).reduce(:*)',
   'Definisci `fattoriale(n)` con `reduce` (il fattoriale di 0 è 1).',
   'def fattoriale(n)\n  (1..n).reduce(1, :*)\nend',
   'eq("5!", fattoriale(5), 120)\neq("0!", fattoriale(0), 1)',
   ['`(1..n).reduce(1, :*)`', 'Il valore iniziale 1 gestisce anche n = 0.'], start=M('fattoriale(n)')),
 L('06-each-with-object', 'Costruire mentre scorri: each_with_object',
   """`each_with_object(oggetto)` scorre gli elementi passando sempre lo stesso oggetto (un hash, un array…) da riempire, e alla fine lo restituisce:

```ruby
%w[a bb ccc].each_with_object({}) { |p, h| h[p] = p.length }
# {"a"=>1, "bb"=>2, "ccc"=>3}
```""",
   'p %w[x y].each_with_object([]) { |l, a| a << l.upcase }',
   'Definisci `indice(parole)`: un hash parola → posizione (da 0), con `each_with_index` e `each_with_object`.',
   'def indice(parole)\n  parole.each_with_index.each_with_object({}) { |(p, i), h| h[p] = i }\nend',
   'eq("indice", indice(%w[re elfo orco]), { "re" => 0, "elfo" => 1, "orco" => 2 })',
   ['Le coppie arrivano come `(p, i)`.', '`h[p] = i`'], start=M('indice(parole)')),
], B('Boss: il fabbro dei blocchi', 'Il fabbro forgia metodi che accettano blocchi.', [
   ('Scrivi `conta_se(lista)`: quanti elementi rendono vero il blocco.', 'eq("pari", conta_se([1, 2, 3, 4]) { |x| x.even? }, 2)', ['Un contatore e `yield(x)`.', 'Oppure `lista.count { |x| yield x }`.']),
   ('Scrivi `componi(f, g)`: restituisce una lambda che applica prima `f` e poi `g`.', 'piu1 = ->(x) { x + 1 }\nper10 = ->(x) { x * 10 }\neq("componi", componi(piu1, per10).call(2), 30)', ['`->(x) { g.call(f.call(x)) }`', 'Oppure `f >> g`.']),
   ('Scrivi `raggruppa_somma(coppie)`: riceve `[nome, punti]` e restituisce l\'hash nome → somma dei punti, con `each_with_object(Hash.new(0))`.', 'eq("somme", raggruppa_somma([["a", 2], ["b", 1], ["a", 5]]), { "a" => 7, "b" => 1 })', ['`each_with_object(Hash.new(0)) { |(n, p), h| h[n] += p }`', 'Le coppie si spacchettano con le parentesi.']),
 ], 'def conta_se(lista)\n  lista.count { |x| yield x }\nend\n\ndef componi(f, g)\n  ->(x) { g.call(f.call(x)) }\nend\n\ndef raggruppa_somma(coppie)\n  coppie.each_with_object(Hash.new(0)) { |(n, p), h| h[n] += p }\nend'))

# ------------------------------------------------------------ 9
sec('Classi', 'class e initialize, attr_accessor, metodi, to_s, ereditarietà, moduli', [
 L('01-classe', 'Una classe e i suoi oggetti',
   """Una **classe** è uno stampo per creare oggetti con `.new`. `initialize` prepara ogni oggetto; le variabili con `@` (**variabili d'istanza**) appartengono all'oggetto.

```ruby
class Eroe
  def initialize(nome)
    @nome = nome
    @vita = 100
  end
end
ada = Eroe.new("Ada")
```""",
   'class Punto\n  def initialize(x, y)\n    @x = x\n    @y = y\n  end\n\n  def somma\n    @x + @y\n  end\nend\nputs Punto.new(3, 4).somma',
   'Crea la classe `Pozione` con `initialize(nome, potenza)` che salva i valori, `@usata = false`, e i metodi `nome`, `potenza` e `usata?` che li restituiscono.',
   'class Pozione\n  def initialize(nome, potenza)\n    @nome = nome\n    @potenza = potenza\n    @usata = false\n  end\n\n  def nome\n    @nome\n  end\n\n  def potenza\n    @potenza\n  end\n\n  def usata?\n    @usata\n  end\nend',
   'p1 = Pozione.new("cura", 20)\neq("nome", p1.nome, "cura")\neq("potenza", p1.potenza, 20)\neq("non usata", p1.usata?, false)',
   ['In `initialize` salva con `@nome = nome`.', 'Ogni metodo restituisce la sua variabile `@`.']),
 L('02-attr', 'Accessori: attr_reader e attr_accessor',
   """Scrivere metodi solo per leggere le `@variabili` è noioso: Ruby li crea per te.

- `attr_reader :nome` → si può leggere `oggetto.nome`
- `attr_accessor :vita` → si può leggere e anche scrivere `oggetto.vita = 5`

```ruby
class Eroe
  attr_reader :nome
  attr_accessor :vita
  def initialize(nome)
    @nome = nome
    @vita = 100
  end
end
```""",
   'class Moneta\n  attr_reader :valore\n  def initialize(v)\n    @valore = v\n  end\nend\nputs Moneta.new(5).valore',
   'Crea la classe `Eroe` con `attr_reader :nome`, `attr_accessor :vita` (parte da 100) e il metodo `colpito(danno)` che toglie vita (minimo 0) e restituisce la vita rimasta.',
   'class Eroe\n  attr_reader :nome\n  attr_accessor :vita\n\n  def initialize(nome)\n    @nome = nome\n    @vita = 100\n  end\n\n  def colpito(danno)\n    @vita = [@vita - danno, 0].max\n  end\nend',
   'e = Eroe.new("Ada")\neq("colpo", e.colpito(30), 70)\neq("minimo 0", e.colpito(500), 0)\ne.vita = 10\neq("scrivibile", e.vita, 10)\ncheck("nome non scrivibile", !e.respond_to?(:nome=), "nome deve essere solo attr_reader")',
   ['`[@vita - danno, 0].max` non scende sotto zero.', 'L\'assegnazione è anche il valore restituito.']),
 L('03-to-s', 'Descrivere un oggetto: to_s',
   """`to_s` dice come trasformare l'oggetto in testo: lo usano `puts` e l'interpolazione.

```ruby
class Carta
  def initialize(v, s)
    @v, @s = v, s
  end
  def to_s
    "#{@v} di #{@s}"
  end
end
puts Carta.new(7, "cuori")
```""",
   'class Oro\n  def initialize(n)\n    @n = n\n  end\n\n  def to_s\n    "#{@n} oro"\n  end\nend\nputs "Hai #{Oro.new(5)}"',
   'Crea la classe `Mostro` con nome e livello, e `to_s` che restituisce ad esempio `Slime (lv 3)`.',
   'class Mostro\n  def initialize(nome, livello)\n    @nome = nome\n    @livello = livello\n  end\n\n  def to_s\n    "#{@nome} (lv #{@livello})"\n  end\nend',
   'eq("to_s", Mostro.new("Slime", 3).to_s, "Slime (lv 3)")\neq("interpolazione", "#{Mostro.new("Topo", 1)}", "Topo (lv 1)")',
   ['`def to_s` restituisce una stringa.', 'Usa `#{@nome}` e `#{@livello}`.']),
 L('04-ereditarieta', 'Ereditarietà e super',
   """Con `<` una classe eredita da un'altra. `super` chiama il metodo della classe madre:

```ruby
class Animale
  def verso = "..."
end
class Gatto < Animale
  def verso = "miao"
end

class Mago < Eroe
  def initialize(nome)
    super(nome)       # come un Eroe
    @mana = 50
  end
end
```""",
   'class A\n  def saluta\n    "ciao"\n  end\nend\n\nclass B < A\n  def saluta\n    super + "!"\n  end\nend\nputs B.new.saluta',
   'Data la classe `Eroe` (già scritta), crea `Mago < Eroe` che con `super` riusa `initialize` e aggiunge `@mana = 50`, più `attr_reader :mana` e il metodo `incanta(costo)` che toglie mana e restituisce il mana rimasto.',
   'class Eroe\n  attr_reader :nome, :vita\n\n  def initialize(nome)\n    @nome = nome\n    @vita = 100\n  end\nend\n\nclass Mago < Eroe\n  attr_reader :mana\n\n  def initialize(nome)\n    super(nome)\n    @mana = 50\n  end\n\n  def incanta(costo)\n    @mana -= costo\n  end\nend',
   'm = Mago.new("Merlo")\neq("nome ereditato", m.nome, "Merlo")\neq("vita ereditata", m.vita, 100)\neq("incantesimo", m.incanta(20), 30)\ncheck("è un Eroe", m.is_a?(Eroe))',
   ['`class Mago < Eroe`', 'In `initialize`: `super(nome)` e poi `@mana = 50`.'],
   start='class Eroe\n  attr_reader :nome, :vita\n\n  def initialize(nome)\n    @nome = nome\n    @vita = 100\n  end\nend\n\n# scrivi qui la classe Mago\n'),
 L('05-moduli', 'Moduli e mixin',
   """Un **modulo** raccoglie metodi da "mescolare" in più classi con `include` (*mixin*). Un modulo famoso è `Comparable`: se definisci `<=>`, ottieni gratis `<`, `>`, `between?`, `clamp`…

```ruby
module Volante
  def vola = "#{nome} vola!"
end
class Drago
  include Volante
  attr_reader :nome
  def initialize(n) = @nome = n
end
```""",
   'module Saluto\n  def ciao\n    "ciao da #{self.class}"\n  end\nend\n\nclass Gatto\n  include Saluto\nend\nputs Gatto.new.ciao',
   'Crea la classe `Gemma` con `attr_reader :valore` e `include Comparable`, definendo `<=>(altra)` in base al valore.',
   'class Gemma\n  include Comparable\n  attr_reader :valore\n\n  def initialize(valore)\n    @valore = valore\n  end\n\n  def <=>(altra)\n    valore <=> altra.valore\n  end\nend',
   'a = Gemma.new(5)\nb = Gemma.new(9)\ncheck("minore", a < b, "Gemma.new(5) < Gemma.new(9)")\neq("massima", [a, b, Gemma.new(1)].max.valore, 9)\ncheck("comparable", Gemma.include?(Comparable), "serve include Comparable")',
   ['`include Comparable` dentro la classe.', '`def <=>(altra) = valore <=> altra.valore`']),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea `Combattente` con `attr_reader :nome, :forza`, `attr_accessor :vita`, `initialize(nome, vita, forza)`, `vivo?`, `subisci(d)` (vita minima 0) e `colpisci(altro)`.', 'a = Combattente.new("A", 30, 10)\nb = Combattente.new("B", 15, 4)\na.colpisci(b)\neq("colpo", b.vita, 5)\na.colpisci(b)\neq("minimo 0", b.vita, 0)\neq("sconfitto", b.vivo?, false)', ['`altro.subisci(forza)`', '`@vita = [@vita - d, 0].max`']),
   ('Crea `Golem < Combattente` che subisce metà dei danni (divisione intera) usando `super`, e aggiungi a `Combattente` il `to_s` `"A: 30 PV"`.', 'g = Golem.new("G", 40, 3)\nCombattente.new("X", 10, 10).colpisci(g)\neq("metà danno", g.vita, 35)\neq("to_s", Combattente.new("A", 30, 1).to_s, "A: 30 PV")', ['Nel Golem: `def subisci(d) = super(d / 2)`.', '`def to_s = "#{nome}: #{vita} PV"`']),
   ('Scrivi `duello(a, b)`: colpiscono a turno (prima `a`) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", duello(Combattente.new("Ada", 20, 8), Combattente.new("Bob", 30, 5)), "Ada")', ['`while a.vivo? && b.vivo?`', 'Controlla `b.vivo?` prima che risponda.']),
 ], 'class Combattente\n  attr_reader :nome, :forza\n  attr_accessor :vita\n\n  def initialize(nome, vita, forza)\n    @nome = nome\n    @vita = vita\n    @forza = forza\n  end\n\n  def vivo?\n    vita > 0\n  end\n\n  def subisci(d)\n    @vita = [@vita - d, 0].max\n  end\n\n  def colpisci(altro)\n    altro.subisci(forza)\n  end\n\n  def to_s\n    "#{nome}: #{vita} PV"\n  end\nend\n\nclass Golem < Combattente\n  def subisci(d)\n    super(d / 2)\n  end\nend\n\ndef duello(a, b)\n  while a.vivo? && b.vivo?\n    a.colpisci(b)\n    b.colpisci(a) if b.vivo?\n  end\n  a.vivo? ? a.nome : b.nome\nend'))

# ------------------------------------------------------------ 10
sec('Errori ed eleganza', 'begin/rescue, raise, eccezioni personalizzate, ensure, Struct, freeze', [
 L('01-rescue', 'Gestire gli errori: begin/rescue',
   """Se un'operazione può fallire, mettila tra `begin` e `rescue`: l'errore viene "salvato" invece di fermare il programma.

```ruby
begin
  n = Integer("ciao")
rescue ArgumentError
  n = 0
end
```

Dentro un metodo si può scrivere `rescue` direttamente, senza `begin`.""",
   'begin\n  puts 10 / 0\nrescue ZeroDivisionError\n  puts "impossibile"\nend',
   'Definisci `numero_o_zero(testo)`: converte con `Integer(testo)`; se non è valido restituisce 0.',
   'def numero_o_zero(testo)\n  Integer(testo)\nrescue ArgumentError\n  0\nend',
   'eq("valido", numero_o_zero("42"), 42)\neq("non valido", numero_o_zero("abc"), 0)',
   ['`Integer("abc")` lancia `ArgumentError`.', 'Nel metodo: `Integer(testo)` poi `rescue ArgumentError` e `0`.'], start=M('numero_o_zero(testo)')),
 L('02-raise', 'Segnalare un errore: raise',
   """`raise` lancia un errore:

```ruby
def imposta_eta(eta)
  raise ArgumentError, "età negativa" if eta < 0
  eta
end
```""",
   'begin\n  raise "qualcosa non va"\nrescue => e\n  puts e.message\nend',
   'Definisci `preleva(saldo, importo)`: il nuovo saldo, oppure `raise ArgumentError, "saldo insufficiente"` se l\'importo è troppo alto.',
   'def preleva(saldo, importo)\n  raise ArgumentError, "saldo insufficiente" if importo > saldo\n  saldo - importo\nend',
   'eq("prelievo", preleva(100, 30), 70)\nmsg = begin\n  preleva(10, 50)\n  nil\nrescue ArgumentError => e\n  e.message\nend\neq("errore", msg, "saldo insufficiente")',
   ['`raise ArgumentError, "saldo insufficiente" if importo > saldo`', 'Poi `saldo - importo`.'], start=M('preleva(saldo, importo)')),
 L('03-personalizzate', 'Errori personalizzati',
   """I tuoi errori si creano come classi che ereditano da `StandardError`:

```ruby
class PozioneFinita < StandardError; end

begin
  raise PozioneFinita, "borsa vuota"
rescue PozioneFinita => e
  puts "Errore: #{e.message}"
end
```""",
   'class TroppoCaldo < StandardError; end\nbegin\n  raise TroppoCaldo, "40 gradi"\nrescue TroppoCaldo => e\n  puts e.message\nend',
   'Crea l\'errore `ManaInsufficiente` e il metodo `lancia(mana, costo)` che restituisce il mana rimasto o lancia `ManaInsufficiente`.',
   'class ManaInsufficiente < StandardError; end\n\ndef lancia(mana, costo)\n  raise ManaInsufficiente, "mana insufficiente" if costo > mana\n  mana - costo\nend',
   'eq("lancio", lancia(20, 5), 15)\npreso = begin\n  lancia(3, 10)\n  false\nrescue ManaInsufficiente\n  true\nend\ncheck("errore giusto", preso, "deve lanciare ManaInsufficiente")\ncheck("è uno StandardError", ManaInsufficiente < StandardError)',
   ['`class ManaInsufficiente < StandardError; end`', '`raise ManaInsufficiente, "..." if costo > mana`']),
 L('04-ensure', 'Sempre e comunque: ensure',
   """`ensure` si esegue **sempre**, errore o no (come il `finally` di altri linguaggi):

```ruby
begin
  rischioso
rescue => e
  puts "errore"
ensure
  puts "fine"
end
```""",
   'begin\n  puts "provo"\nensure\n  puts "fine"\nend',
   'Definisci `prova(registro)`: esegue il blocco; aggiunge a `registro` `"ok"` o `"errore"` (se lancia uno `StandardError`) e **sempre** `"fine"`. Restituisce il risultato del blocco o `nil`.',
   'def prova(registro)\n  r = yield\n  registro << "ok"\n  r\nrescue StandardError\n  registro << "errore"\n  nil\nensure\n  registro << "fine"\nend',
   'r1 = []\neq("valido", prova(r1) { 5 }, 5)\neq("registro ok", r1, %w[ok fine])\nr2 = []\neq("errore", prova(r2) { raise "x" }, nil)\neq("registro errore", r2, %w[errore fine])',
   ['Nel metodo puoi usare `rescue` ed `ensure` senza `begin`.', 'Il valore di `ensure` non cambia quello restituito.'], start=M('prova(registro)')),
 L('05-struct', 'Classi al volo: Struct',
   """`Struct.new` crea in una riga una classe con attributi, `initialize`, confronto `==` e `to_s`:

```ruby
Punto = Struct.new(:x, :y)
p1 = Punto.new(1, 2)
p1.x                    # 1
Punto.new(1, 2) == p1   # true
```

Si possono aggiungere metodi in un blocco: `Struct.new(:x, :y) do ... end`.""",
   'Gemma = Struct.new(:colore, :valore)\ng = Gemma.new("rubino", 50)\nputs g.colore',
   'Crea `Oggetto = Struct.new(:nome, :prezzo, :quantita)` con il metodo `totale` (prezzo × quantità).',
   'Oggetto = Struct.new(:nome, :prezzo, :quantita) do\n  def totale\n    prezzo * quantita\n  end\nend',
   'eq("totale", Oggetto.new("pozione", 5, 3).totale, 15)\ncheck("uguaglianza", Oggetto.new("a", 1, 1) == Oggetto.new("a", 1, 1), "due Struct con gli stessi valori sono uguali")',
   ['`Struct.new(:nome, :prezzo, :quantita) do ... end`', 'Dentro, `def totale = prezzo * quantita`.']),
 L('06-freeze', 'Oggetti congelati: freeze',
   """`freeze` **congela** un oggetto: non si può più modificare (darebbe `FrozenError`). Utile per le costanti. Per "cambiarlo" si crea una copia: `dup` dà una copia non congelata.

```ruby
COLORI = %w[rosso verde].freeze
COLORI << "blu"    # FrozenError!
```""",
   'nome = "ada".freeze\nputs nome.frozen?\nputs nome.upcase',
   'Definisci `con_aggiunta(lista, x)`: restituisce una **nuova** lista con `x` in fondo, funzionante anche se `lista` è congelata (non modificarla).',
   'def con_aggiunta(lista, x)\n  lista + [x]\nend',
   'base = %w[a b].freeze\neq("nuova", con_aggiunta(base, "c"), %w[a b c])\neq("originale", base, %w[a b])',
   ['`lista + [x]` crea un nuovo array.', 'Oppure `lista.dup << x`.'], start=M('con_aggiunta(lista, x)')),
], B('Boss: il Re Spettro dei rubini', 'L\'ultimo boss di Ruby usa ogni strumento.', [
   ('Crea `IncantesimoNonValido < StandardError` e `leggi_potenza(testo)`: `Integer(testo)`, ma se non è un numero lancia `IncantesimoNonValido`.', 'eq("numero", leggi_potenza("7"), 7)\nok = begin\n  leggi_potenza("forte")\n  false\nrescue IncantesimoNonValido\n  true\nend\ncheck("non numero", ok, "deve lanciare IncantesimoNonValido")', ['`rescue ArgumentError` e poi `raise IncantesimoNonValido`.', 'Il metodo può avere `rescue` senza `begin`.']),
   ('Crea `Incantesimo = Struct.new(:nome, :potenza)` con il metodo `valido?` (potenza tra 1 e 10, usa `between?`).', 'eq("valido", Incantesimo.new("fuoco", 5).valido?, true)\neq("troppo", Incantesimo.new("x", 11).valido?, false)', ['`potenza.between?(1, 10)`', 'Il metodo nel blocco dello Struct.']),
   ('Scrivi `grimorio(righe)`: riceve righe `"nome:potenza"` e restituisce gli Incantesimi validi, saltando le righe con potenza non numerica.', 'g = grimorio(["fuoco:3", "ghiaccio:x", "tuono:12", "luce:10"])\neq("nomi", g.map(&:nome), %w[fuoco luce])', ['`nome, pot = riga.split(":")`', 'Un `begin/rescue IncantesimoNonValido` per riga, oppure `filter_map`.']),
 ], 'class IncantesimoNonValido < StandardError; end\n\ndef leggi_potenza(testo)\n  Integer(testo)\nrescue ArgumentError\n  raise IncantesimoNonValido, "non è un numero"\nend\n\nIncantesimo = Struct.new(:nome, :potenza) do\n  def valido?\n    potenza.between?(1, 10)\n  end\nend\n\ndef grimorio(righe)\n  righe.filter_map do |riga|\n    nome, pot = riga.split(":")\n    begin\n      inc = Incantesimo.new(nome, leggi_potenza(pot))\n      inc if inc.valido?\n    rescue IncantesimoNonValido\n      nil\n    end\n  end\nend'))
