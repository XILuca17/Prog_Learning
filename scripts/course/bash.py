# Corso di Bash: un concetto per livello. Vedi scripts/course/build.py
# Compatibile con la bash 3.2 di macOS: niente declare -A, ${x,,}, mapfile.
FENCE = 'bash'
S = []

COMMENT = '# scrivi qui'


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def O(id, title, expl, ex, task, sol, out, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=None, out=out, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start):
    return dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol, start=start)


SCRIVI = '# scrivi qui le funzioni\n'

# ------------------------------------------------------------ 1
sec('Primi passi', 'echo, variabili, aritmetica, virgolette, sostituzione di comando', [
 O('01-echo', 'Il primo script',
   """Uno script Bash è una lista di **comandi**, uno per riga. `echo` stampa una riga:

```bash
echo "Ciao!"
echo "Benvenuto"
```

Le righe che iniziano con `#` sono commenti.""",
   'echo "Benvenuto in PixelCode"',
   'Stampa due righe: `Ciao, mondo!` e poi `Bash è fantastico`.',
   'echo "Ciao, mondo!"\necho "Bash è fantastico"',
   'Ciao, mondo!\nBash è fantastico',
   ['Due comandi `echo`, uno per riga.', 'Metti il testo tra virgolette doppie.']),
 O('02-variabili', 'Variabili',
   """Una variabile si crea con `nome=valore` (**senza spazi** attorno all'`=`!) e si legge con `$nome`:

```bash
eroe="Ada"
vite=3
echo "$eroe ha $vite vite"
```""",
   'citta="Roma"\necho "Abito a $citta"',
   'Crea `pianeta` con `Marte` e `lune` con `2`, poi stampa `Marte ha 2 lune`.',
   'pianeta="Marte"\nlune=2\necho "$pianeta ha $lune lune"',
   'Marte ha 2 lune',
   ['`pianeta="Marte"` senza spazi.', '`echo "$pianeta ha $lune lune"`']),
 L('03-aritmetica', 'Fare i conti: $(( ))',
   """Bash calcola solo con numeri **interi**, dentro `$(( ))`. `/` è la divisione intera e `%` il resto:

```bash
echo $(( 3 * 7 ))     # 21
echo $(( 17 / 5 ))    # 3
oro=50
oro=$(( oro + 10 ))   # dentro $(( )) il $ si può omettere
```

Per farlo controllare dal gioco, scriverai delle **funzioni** che stampano il risultato con `echo`:

```bash
doppio() {
  echo $(( $1 * 2 ))
}
```

`$1` è il primo argomento: `doppio 5` stampa `10`.""",
   'monete=20\nmonete=$(( monete + 15 ))\necho $(( monete * 2 ))',
   'Scrivi la funzione `minuti_avanzati` che riceve un numero di minuti e stampa i minuti che restano tolte le ore piene, e `ore` che stampa quante ore piene ci sono.',
   'minuti_avanzati() {\n  echo $(( $1 % 60 ))\n}\n\nore() {\n  echo $(( $1 / 60 ))\n}\n',
   'eq "135 minuti" "$(minuti_avanzati 135)" "15"\neq "60 minuti" "$(minuti_avanzati 60)" "0"\neq "ore" "$(ore 135)" "2"',
   ['`echo $(( $1 % 60 ))`', '`echo $(( $1 / 60 ))`'], start=SCRIVI),
 L('04-virgolette', 'Virgolette doppie e singole',
   """- tra virgolette **doppie** le variabili vengono sostituite: `"$nome"` → `Ada`
- tra virgolette **singole** no: `'$nome'` resta `$nome`
- `${nome}` serve quando subito dopo c'è altro testo: `"${n}esimo"`

Metti sempre le variabili tra virgolette doppie: così gli spazi non creano problemi.""",
   'nome="Ada"\necho "Ciao $nome"\necho \'Ciao $nome\'\necho "${nome}tta"',
   'Scrivi la funzione `scheda` che riceve nome, livello e oro e stampa ad esempio `Luna lv4 - 12 oro`. Poi `prezzo_letterale` che stampa esattamente il testo `costa $5`.',
   'scheda() {\n  echo "$1 lv$2 - $3 oro"\n}\n\nprezzo_letterale() {\n  echo \'costa $5\'\n}\n',
   'eq "Luna" "$(scheda Luna 4 12)" "Luna lv4 - 12 oro"\neq "Bob" "$(scheda Bob 10 0)" "Bob lv10 - 0 oro"\neq "dollaro" "$(prezzo_letterale)" \'costa $5\'',
   ['`echo "$1 lv$2 - $3 oro"`', 'Con le virgolette singole il `$5` non viene sostituito.'], start=SCRIVI),
 L('05-sostituzione', 'Il risultato di un comando: $( )',
   """`$( comando )` esegue un comando e ne usa l'**output** come valore:

```bash
oggi=$(date +%Y)
n=$(echo "ciao" | wc -c)
doppio_di_tre=$(doppio 3)
```""",
   'parole=$(echo "uno due tre" | wc -w)\necho "Ci sono $parole parole"',
   'Data la funzione `quadrato`, scrivi `somma_quadrati` che riceve due numeri e stampa la somma dei loro quadrati, **usando** `$(quadrato ...)`.',
   'quadrato() {\n  echo $(( $1 * $1 ))\n}\n\nsomma_quadrati() {\n  a=$(quadrato "$1")\n  b=$(quadrato "$2")\n  echo $(( a + b ))\n}\n',
   'eq "3 e 4" "$(somma_quadrati 3 4)" "25"\neq "0 e 5" "$(somma_quadrati 0 5)" "25"',
   ['`a=$(quadrato "$1")`', 'Poi `echo $(( a + b ))`.'], start='quadrato() {\n  echo $(( $1 * $1 ))\n}\n\n# scrivi qui la funzione somma_quadrati\n'),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: `$(( ))` fa conti interi; tra virgolette singole niente viene sostituito; `echo -n` non va a capo.',
   'echo -n "a"\necho "b"',
   'x=7\ny=2\necho $(( x / y ))\necho $(( x % y ))\necho "$x + $y = $(( x + y ))"\necho \'$x\'\necho "${x}0"\necho -n "A"\necho "B"',
   ['`"${x}0"` diventa `70`.', '`\'$x\'` resta scritto così.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi la funzione `totale` che riceve prezzo e quantità e stampa il totale.', 'eq "totale" "$(totale 12 5)" "60"', ['`echo $(( $1 * $2 ))`', '`$1` è il prezzo, `$2` la quantità.']),
   ('Aggiungi `scontato` che riceve prezzo e sconto (in percentuale) e stampa il prezzo scontato (intero, arrotondato per difetto).', 'eq "20%" "$(scontato 50 20)" "40"\neq "15%" "$(scontato 10 15)" "8"', ['`$(( $1 * (100 - $2) / 100 ))`', 'Moltiplica prima di dividere.']),
   ('Aggiungi `scontrino` che riceve quantità e prezzo e stampa `5 pozioni x 12 = 60`.', 'eq "scontrino" "$(scontrino 5 12)" "5 pozioni x 12 = 60"', ['Usa `$(totale "$2" "$1")`.', 'Attento all\'ordine degli argomenti.']),
 ], 'totale() {\n  echo $(( $1 * $2 ))\n}\n\nscontato() {\n  echo $(( $1 * (100 - $2) / 100 ))\n}\n\nscontrino() {\n  echo "$1 pozioni x $2 = $(totale "$2" "$1")"\n}\n', SCRIVI))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'confronti numerici, if, elif, && e ||, confronti di testo, case', [
 L('01-confronti', 'Confrontare numeri',
   """I confronti tra numeri si scrivono dentro `[ ]` (con gli spazi!) usando delle sigle:

| sigla | significa |
|---|---|
| `-eq` | uguale |
| `-ne` | diverso |
| `-lt` / `-le` | minore / minore o uguale |
| `-gt` / `-ge` | maggiore / maggiore o uguale |

```bash
if [ "$vite" -eq 0 ]; then
  echo "sconfitto"
fi
```""",
   'n=5\nif [ "$n" -gt 3 ]; then\n  echo "grande"\nfi',
   'Scrivi `sconfitto` che riceve le vite e stampa `si` se sono 0 o meno, altrimenti `no`.',
   'sconfitto() {\n  if [ "$1" -le 0 ]; then\n    echo "si"\n  else\n    echo "no"\n  fi\n}\n',
   'eq "0 vite" "$(sconfitto 0)" "si"\neq "3 vite" "$(sconfitto 3)" "no"\neq "-1" "$(sconfitto -1)" "si"',
   ['`if [ "$1" -le 0 ]; then`', 'Chiudi con `fi`.'], start=SCRIVI),
 L('02-if-else', 'Se... altrimenti',
   """```bash
if [ "$punti" -ge 100 ]; then
  echo "superato"
else
  echo "riprova"
fi
```

`then` apre il ramo, `else` l'alternativa, `fi` (cioè `if` al contrario) chiude.""",
   'eta=15\nif [ "$eta" -ge 18 ]; then\n  echo "maggiorenne"\nelse\n  echo "minorenne"\nfi',
   'Scrivi `pari_o_dispari` che stampa `pari` o `dispari`.',
   'pari_o_dispari() {\n  if [ $(( $1 % 2 )) -eq 0 ]; then\n    echo "pari"\n  else\n    echo "dispari"\n  fi\n}\n',
   'eq "4" "$(pari_o_dispari 4)" "pari"\neq "7" "$(pari_o_dispari 7)" "dispari"\neq "0" "$(pari_o_dispari 0)" "pari"',
   ['Il resto si calcola con `$(( $1 % 2 ))`.', 'Confrontalo con `-eq 0`.'], start=SCRIVI),
 L('03-elif', 'Più casi: elif',
   """```bash
if [ "$voto" -ge 9 ]; then
  echo "ottimo"
elif [ "$voto" -ge 6 ]; then
  echo "sufficiente"
else
  echo "insufficiente"
fi
```""",
   't=18\nif [ "$t" -gt 25 ]; then\n  echo "caldo"\nelif [ "$t" -gt 15 ]; then\n  echo "mite"\nelse\n  echo "freddo"\nfi',
   'Scrivi `rango` che stampa `oro` se almeno 90, `argento` se almeno 70, `bronzo` se almeno 50, altrimenti `nessuno`.',
   'rango() {\n  if [ "$1" -ge 90 ]; then\n    echo "oro"\n  elif [ "$1" -ge 70 ]; then\n    echo "argento"\n  elif [ "$1" -ge 50 ]; then\n    echo "bronzo"\n  else\n    echo "nessuno"\n  fi\n}\n',
   'eq "95" "$(rango 95)" "oro"\neq "70" "$(rango 70)" "argento"\neq "55" "$(rango 55)" "bronzo"\neq "10" "$(rango 10)" "nessuno"',
   ['Parti dalla soglia più alta.', 'Ogni `elif` ha il suo `then`.'], start=SCRIVI),
 L('04-logici', 'Combinare condizioni: && e ||',
   """Le condizioni si combinano con `&&` (e) e `||` (o). `!` le nega.

```bash
if [ "$eta" -ge 12 ] && [ "$biglietto" = "si" ]; then
  echo "entra"
fi
```""",
   'a=5\nif [ "$a" -gt 0 ] && [ "$a" -lt 10 ]; then\n  echo "una cifra"\nfi',
   'Scrivi `puo_entrare` che riceve età e biglietto (`si`/`no`) e stampa `si` se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65; altrimenti `no`.',
   'puo_entrare() {\n  if { [ "$1" -ge 12 ] && [ "$2" = "si" ]; } || [ "$1" -ge 65 ]; then\n    echo "si"\n  else\n    echo "no"\n  fi\n}\n',
   'eq "ragazzo con biglietto" "$(puo_entrare 14 si)" "si"\neq "ragazzo senza" "$(puo_entrare 14 no)" "no"\neq "bambino" "$(puo_entrare 8 si)" "no"\neq "anziano" "$(puo_entrare 70 no)" "si"',
   ['Raggruppa con `{ ...; }`.', 'I testi si confrontano con `=`.'], start=SCRIVI),
 L('05-testo', 'Confrontare testi',
   """Per i testi si usa `[[ ]]`, più comodo:

```bash
[[ "$a" == "$b" ]]      # uguali
[[ "$a" != "$b" ]]      # diversi
[[ -z "$s" ]]           # vuoto
[[ -n "$s" ]]           # non vuoto
[[ "$f" == *.txt ]]     # finisce con .txt (un "modello")
```""",
   'file="foto.png"\nif [[ "$file" == *.png ]]; then\n  echo "immagine"\nfi',
   'Scrivi `tipo_file` che riceve un nome di file e stampa `immagine` (se finisce con `.png` o `.jpg`), `testo` (se finisce con `.txt`), `vuoto` (se il nome è vuoto), altrimenti `altro`.',
   'tipo_file() {\n  if [[ -z "$1" ]]; then\n    echo "vuoto"\n  elif [[ "$1" == *.png || "$1" == *.jpg ]]; then\n    echo "immagine"\n  elif [[ "$1" == *.txt ]]; then\n    echo "testo"\n  else\n    echo "altro"\n  fi\n}\n',
   'eq "png" "$(tipo_file gatto.png)" "immagine"\neq "jpg" "$(tipo_file mare.jpg)" "immagine"\neq "txt" "$(tipo_file note.txt)" "testo"\neq "vuoto" "$(tipo_file "")" "vuoto"\neq "altro" "$(tipo_file script.sh)" "altro"',
   ['`[[ -z "$1" ]]` per il vuoto.', '`[[ "$1" == *.png || "$1" == *.jpg ]]`'], start=SCRIVI),
 L('06-case', 'Scegliere tra tanti: case',
   """`case` confronta un valore con dei modelli; `*)` è "tutto il resto", `;;` chiude ogni caso, `esac` chiude tutto:

```bash
case "$giorno" in
  sabato|domenica)
    echo "weekend" ;;
  lunedi)
    echo "si ricomincia" ;;
  *)
    echo "feriale" ;;
esac
```""",
   'animale="gatto"\ncase "$animale" in\n  gatto) echo "miao" ;;\n  cane) echo "bau" ;;\n  *) echo "?" ;;\nesac',
   'Scrivi `valore` con un `case`: `comune` → 1, `raro` → 5, `epico` o `leggendario` → 20, altrimenti 0.',
   'valore() {\n  case "$1" in\n    comune) echo 1 ;;\n    raro) echo 5 ;;\n    epico|leggendario) echo 20 ;;\n    *) echo 0 ;;\n  esac\n}\n',
   'eq "comune" "$(valore comune)" "1"\neq "raro" "$(valore raro)" "5"\neq "leggendario" "$(valore leggendario)" "20"\neq "altro" "$(valore boh)" "0"',
   ['`case "$1" in ... esac`', 'Più modelli con `|`.'], start=SCRIVI),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `pedaggio` che riceve l\'età e stampa 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq "bambino" "$(pedaggio 6)" "0"\neq "adulto" "$(pedaggio 30)" "5"\neq "10 anni" "$(pedaggio 10)" "5"\neq "anziano" "$(pedaggio 70)" "2"', ['Una catena `if` / `elif` / `else`.', 'Attenzione ai confini.']),
   ('Aggiungi `puo_passare` che riceve età e monete e stampa `si` o `no`.', 'eq "bastano" "$(puo_passare 30 5)" "si"\neq "non bastano" "$(puo_passare 30 4)" "no"', ['`p=$(pedaggio "$1")`', '`[ "$2" -ge "$p" ]`']),
   ('Aggiungi `messaggio` che stampa `Passa pure` oppure `Ti mancano N monete`.', 'eq "passa" "$(messaggio 30 9)" "Passa pure"\neq "mancano" "$(messaggio 30 2)" "Ti mancano 3 monete"', ['Riusa `puo_passare` e `pedaggio`.', '`[ "$(puo_passare "$1" "$2")" = "si" ]`']),
 ], 'pedaggio() {\n  if [ "$1" -lt 10 ]; then\n    echo 0\n  elif [ "$1" -ge 65 ]; then\n    echo 2\n  else\n    echo 5\n  fi\n}\n\npuo_passare() {\n  p=$(pedaggio "$1")\n  if [ "$2" -ge "$p" ]; then\n    echo "si"\n  else\n    echo "no"\n  fi\n}\n\nmessaggio() {\n  if [ "$(puo_passare "$1" "$2")" = "si" ]; then\n    echo "Passa pure"\n  else\n    echo "Ti mancano $(( $(pedaggio "$1") - $2 )) monete"\n  fi\n}\n', SCRIVI))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for su liste, for con contatore, while, until, break e continue, annidati', [
 O('01-for', 'Il ciclo for',
   """`for` ripete per ogni elemento di una lista di parole. `{1..5}` crea la lista dei numeri da 1 a 5:

```bash
for frutto in mela pera banana; do
  echo "Mi piace la $frutto"
done
for i in {1..3}; do
  echo "giro $i"
done
```""",
   'for colore in rosso verde blu; do\n  echo "$colore"\ndone',
   'Stampa i numeri da 1 a 5, uno per riga.',
   'for i in {1..5}; do\n  echo "$i"\ndone',
   '1\n2\n3\n4\n5',
   ['`for i in {1..5}; do`', 'Chiudi con `done`.']),
 L('02-for-contatore', 'for con contatore',
   """Quando i limiti sono variabili si usa il `for` "alla C", con le doppie parentesi:

```bash
totale=0
for (( i = 1; i <= n; i++ )); do
  totale=$(( totale + i ))
done
```

(`{1..$n}` **non** funziona con le variabili!)""",
   'n=4\nfor (( i = n; i >= 1; i-- )); do\n  echo "$i"\ndone',
   'Scrivi `somma_pari` che riceve n e stampa la somma dei pari da 2 a n.',
   'somma_pari() {\n  totale=0\n  for (( i = 2; i <= $1; i += 2 )); do\n    totale=$(( totale + i ))\n  done\n  echo "$totale"\n}\n',
   'eq "fino a 10" "$(somma_pari 10)" "30"\neq "fino a 7" "$(somma_pari 7)" "12"\neq "fino a 1" "$(somma_pari 1)" "0"',
   ['`for (( i = 2; i <= $1; i += 2 ))`', 'Alla fine `echo "$totale"`.'], start=SCRIVI),
 L('03-while', 'Finché è vero: while',
   """```bash
n=1
while [ "$n" -lt 100 ]; do
  n=$(( n * 2 ))
done
```""",
   'vite=3\nwhile [ "$vite" -gt 0 ]; do\n  echo "$vite"\n  vite=$(( vite - 1 ))\ndone',
   'Scrivi `cifre` che riceve un numero e stampa di quante cifre è composto, dividendo per 10 in un `while` (per 0 stampa 1).',
   'cifre() {\n  n=$1\n  c=1\n  while [ "$n" -ge 10 ]; do\n    n=$(( n / 10 ))\n    c=$(( c + 1 ))\n  done\n  echo "$c"\n}\n',
   'eq "2024" "$(cifre 2024)" "4"\neq "7" "$(cifre 7)" "1"\neq "0" "$(cifre 0)" "1"\neq "100000" "$(cifre 100000)" "6"',
   ['Parti da `c=1`.', 'Finché `n` è almeno 10, dividi e conta.'], start=SCRIVI),
 L('04-until', 'Finché non è vero: until',
   """`until` è il contrario di `while`: ripete **finché la condizione è falsa**.

```bash
n=1
until [ "$n" -ge 100 ]; do
  n=$(( n * 2 ))
done
```""",
   'x=0\nuntil [ "$x" -ge 3 ]; do\n  echo "$x"\n  x=$(( x + 1 ))\ndone',
   'Scrivi `anni_per_raddoppio` che riceve una somma e stampa quanti anni servono per arrivare almeno al doppio se ogni anno cresce del 10% (calcola `soldi = soldi * 110 / 100` con gli interi). Usa `until`.',
   'anni_per_raddoppio() {\n  soldi=$1\n  obiettivo=$(( $1 * 2 ))\n  anni=0\n  until [ "$soldi" -ge "$obiettivo" ]; do\n    soldi=$(( soldi * 110 / 100 ))\n    anni=$(( anni + 1 ))\n  done\n  echo "$anni"\n}\n',
   'eq "da 100" "$(anni_per_raddoppio 100)" "8"\neq "da 1000" "$(anni_per_raddoppio 1000)" "8"',
   ['Salva l\'obiettivo prima del ciclo.', '`until [ "$soldi" -ge "$obiettivo" ]`'], start=SCRIVI),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for i in {1..10}; do\n  if [ $(( i % 2 )) -eq 0 ]; then continue; fi\n  if [ "$i" -gt 7 ]; then break; fi\n  echo "$i"\ndone',
   'Scrivi `primo_divisore` che stampa il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.',
   'primo_divisore() {\n  d=2\n  while [ "$d" -lt "$1" ]; do\n    if [ $(( $1 % d )) -eq 0 ]; then\n      break\n    fi\n    d=$(( d + 1 ))\n  done\n  echo "$d"\n}\n',
   'eq "91" "$(primo_divisore 91)" "7"\neq "primo" "$(primo_divisore 13)" "13"\neq "pari" "$(primo_divisore 100)" "2"',
   ['Parti da `d=2`.', 'Appena `$1 % d` è 0, `break`.'], start=SCRIVI),
 O('06-annidati', 'Cicli annidati',
   """Un ciclo dentro l'altro. `echo -n` stampa senza andare a capo, `echo` da solo va a capo:

```bash
for r in 1 2; do
  for c in 1 2 3; do
    echo -n "$(( r * c )) "
  done
  echo
done
```""",
   'for i in 1 2 3; do\n  echo -n "$i-"\ndone\necho',
   'Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati**.',
   'for (( r = 4; r >= 1; r-- )); do\n  for (( c = 0; c < r; c++ )); do\n    echo -n "*"\n  done\n  echo\ndone',
   '****\n***\n**\n*',
   ['Il ciclo esterno scende da 4 a 1.', 'Quello interno stampa `*` con `echo -n`.']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `fattoriale` che stampa n!.', 'eq "5!" "$(fattoriale 5)" "120"\neq "0!" "$(fattoriale 0)" "1"\neq "15!" "$(fattoriale 15)" "1307674368000"', ['Accumulatore `r=1`.', '`for (( i = 2; i <= $1; i++ ))`']),
   ('Aggiungi `scale` che riceve i piani e stampa quante scale servono se ognuna sale 3 piani (con `while`).', 'eq "10 piani" "$(scale 10)" "4"\neq "9 piani" "$(scale 9)" "3"\neq "0" "$(scale 0)" "0"', ['Due contatori.', '`while [ "$saliti" -lt "$1" ]`']),
   ('Aggiungi `primo` che stampa `si` se n è primo, altrimenti `no`.', 'eq "2" "$(primo 2)" "si"\neq "97" "$(primo 97)" "si"\neq "91" "$(primo 91)" "no"\neq "1" "$(primo 1)" "no"', ['Minori di 2: `no`.', 'Prova i divisori finché `d * d <= n`.']),
 ], 'fattoriale() {\n  r=1\n  for (( i = 2; i <= $1; i++ )); do\n    r=$(( r * i ))\n  done\n  echo "$r"\n}\n\nscale() {\n  saliti=0\n  n=0\n  while [ "$saliti" -lt "$1" ]; do\n    saliti=$(( saliti + 3 ))\n    n=$(( n + 1 ))\n  done\n  echo "$n"\n}\n\nprimo() {\n  if [ "$1" -lt 2 ]; then\n    echo "no"\n    return\n  fi\n  d=2\n  while [ $(( d * d )) -le "$1" ]; do\n    if [ $(( $1 % d )) -eq 0 ]; then\n      echo "no"\n      return\n    fi\n    d=$(( d + 1 ))\n  done\n  echo "si"\n}\n', SCRIVI))

# ------------------------------------------------------------ 4
sec('Funzioni', 'argomenti, $# e $@, local, return e codici di uscita, valori predefiniti, ricorsione', [
 L('01-argomenti', 'Argomenti: $1, $2, $#',
   """Dentro una funzione, `$1`, `$2`… sono gli argomenti e `$#` è **quanti** sono:

```bash
saluta() {
  echo "Ciao $1, hai $2 anni ($# argomenti)"
}
saluta Ada 12
```""",
   'presenta() {\n  echo "$1 il $2"\n}\npresenta Merlo mago',
   'Scrivi `perimetro` che riceve base e altezza e stampa il perimetro, e `conta_argomenti` che stampa quanti argomenti ha ricevuto.',
   'perimetro() {\n  echo $(( 2 * ($1 + $2) ))\n}\n\nconta_argomenti() {\n  echo "$#"\n}\n',
   'eq "3x4" "$(perimetro 3 4)" "14"\neq "tre" "$(conta_argomenti a b c)" "3"\neq "nessuno" "$(conta_argomenti)" "0"',
   ['`echo $(( 2 * ($1 + $2) ))`', '`echo "$#"`'], start=SCRIVI),
 L('02-tutti', 'Tutti gli argomenti: "$@"',
   """`"$@"` è la lista di **tutti** gli argomenti, ognuno separato: si scorre con `for`.

```bash
somma() {
  t=0
  for n in "$@"; do
    t=$(( t + n ))
  done
  echo "$t"
}
somma 1 2 3    # 6
```""",
   'elenca() {\n  for x in "$@"; do\n    echo "- $x"\n  done\n}\nelenca spada mappa',
   'Scrivi `massimo` che stampa il più grande tra tutti gli argomenti.',
   'massimo() {\n  m=$1\n  for n in "$@"; do\n    if [ "$n" -gt "$m" ]; then\n      m=$n\n    fi\n  done\n  echo "$m"\n}\n',
   'eq "tre numeri" "$(massimo 3 9 2)" "9"\neq "uno solo" "$(massimo -4)" "-4"\neq "negativi" "$(massimo -5 -2 -9)" "-2"',
   ['Parti da `m=$1`.', '`for n in "$@"`'], start=SCRIVI),
 L('03-local', 'Variabili locali: local',
   """Normalmente le variabili di una funzione sono visibili **ovunque** e possono rovinare quelle di fuori! Con `local` restano dentro la funzione:

```bash
conta() {
  local i
  for i in 1 2 3; do :; done
}
i=100
conta
echo "$i"    # ancora 100
```""",
   'f() {\n  local x=5\n  echo "dentro $x"\n}\nx=1\nf\necho "fuori $x"',
   'Scrivi `media` che stampa la media intera di tutti gli argomenti (0 se nessuno), usando solo variabili `local`: le variabili `t` e `n` di fuori non devono cambiare.',
   'media() {\n  local t=0\n  local n\n  if [ "$#" -eq 0 ]; then\n    echo 0\n    return\n  fi\n  for n in "$@"; do\n    t=$(( t + n ))\n  done\n  echo $(( t / $# ))\n}\n',
   't=999\nn=888\nmedia 2 4 9 > /dev/null\neq "t non cambia" "$t" "999"\neq "n non cambia" "$n" "888"\neq "media" "$(media 2 4 9)" "5"\neq "nessuno" "$(media)" "0"',
   ['`local t=0` e `local n`.', 'Dividi per `$#`.'], start=SCRIVI),
 L('04-return', 'Vero o falso: return',
   """In Bash una funzione non restituisce valori con `return`, ma un **codice di uscita**: `0` vuol dire **successo/vero**, qualunque altro numero **fallimento/falso**. Così la funzione si può usare direttamente in un `if`:

```bash
e_pari() {
  [ $(( $1 % 2 )) -eq 0 ]    # il risultato del test diventa il codice
}
if e_pari 4; then echo "pari"; fi
```

`$?` contiene il codice dell'ultimo comando.""",
   'grande() {\n  if [ "$1" -gt 100 ]; then\n    return 0\n  fi\n  return 1\n}\nif grande 500; then echo "sì"; fi',
   'Scrivi `e_primo` che **non stampa niente** ma restituisce 0 (vero) se il numero è primo e 1 (falso) altrimenti.',
   'e_primo() {\n  local d=2\n  if [ "$1" -lt 2 ]; then\n    return 1\n  fi\n  while [ $(( d * d )) -le "$1" ]; do\n    if [ $(( $1 % d )) -eq 0 ]; then\n      return 1\n    fi\n    d=$(( d + 1 ))\n  done\n  return 0\n}\n',
   'check "7 è primo" e_primo 7\ncheck "97 è primo" e_primo 97\ncheck "91 non è primo" eval \'! e_primo 91\'\ncheck "1 non è primo" eval \'! e_primo 1\'\neq "non stampa" "$(e_primo 7)" ""',
   ['`return 1` appena trovi un divisore.', 'Alla fine `return 0`.'], start=SCRIVI),
 L('05-predefiniti', 'Valori predefiniti',
   """`${1:-valore}` usa il primo argomento, oppure `valore` se manca o è vuoto:

```bash
saluta() {
  local nome=${1:-straniero}
  echo "Ciao, $nome!"
}
saluta        # Ciao, straniero!
saluta Ada    # Ciao, Ada!
```""",
   'colore=${COLORE:-blu}\necho "$colore"',
   'Scrivi `barra` che riceve `pieni`, `totale` (predefinito 10) e `simbolo` (predefinito `#`) e stampa `pieni` simboli seguiti da trattini fino a `totale` (`barra 3 5` → `###--`).',
   'barra() {\n  local pieni=$1\n  local totale=${2:-10}\n  local simbolo=${3:-#}\n  local s=""\n  local i\n  for (( i = 0; i < totale; i++ )); do\n    if [ "$i" -lt "$pieni" ]; then\n      s="$s$simbolo"\n    else\n      s="$s-"\n    fi\n  done\n  echo "$s"\n}\n',
   'eq "predefiniti" "$(barra 3)" "###-------"\neq "totale" "$(barra 3 5)" "###--"\neq "simbolo" "$(barra 2 4 \'*\')" "**--"',
   ['`local totale=${2:-10}`', 'Costruisci il testo in un ciclo: `s="$s$simbolo"`.'], start=SCRIVI),
 L('06-ricorsione', 'Ricorsione',
   """Una funzione può chiamare **sé stessa** su un problema più piccolo, fino a un caso base:

```bash
fattoriale() {
  if [ "$1" -le 1 ]; then
    echo 1
  else
    echo $(( $1 * $(fattoriale $(( $1 - 1 ))) ))
  fi
}
```""",
   'conto() {\n  if [ "$1" -lt 1 ]; then return; fi\n  echo "$1"\n  conto $(( $1 - 1 ))\n}\nconto 3',
   'Scrivi in modo ricorsivo `potenza` (base, esponente) e `mcd` (algoritmo di Euclide: `mcd a b` = `mcd b (a % b)`, e se b è 0 il risultato è a).',
   'potenza() {\n  if [ "$2" -eq 0 ]; then\n    echo 1\n  else\n    echo $(( $1 * $(potenza "$1" $(( $2 - 1 ))) ))\n  fi\n}\n\nmcd() {\n  if [ "$2" -eq 0 ]; then\n    echo "$1"\n  else\n    mcd "$2" $(( $1 % $2 ))\n  fi\n}\n',
   'eq "2^10" "$(potenza 2 10)" "1024"\neq "3^0" "$(potenza 3 0)" "1"\neq "12 e 18" "$(mcd 12 18)" "6"\neq "17 e 5" "$(mcd 17 5)" "1"\neq "con 0" "$(mcd 7 0)" "7"',
   ['`potenza`: caso base esponente 0.', '`mcd`: caso base `$2` uguale a 0.'], start=SCRIVI),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `in_fahrenheit` che converte gradi Celsius in Fahrenheit (conti interi: `c * 9 / 5 + 32`).', 'eq "100" "$(in_fahrenheit 100)" "212"\neq "0" "$(in_fahrenheit 0)" "32"', ['`echo $(( $1 * 9 / 5 + 32 ))`', 'Moltiplica prima di dividere.']),
   ('Aggiungi `somma_tutti` che stampa la somma di tutti gli argomenti (0 se nessuno).', 'eq "tre" "$(somma_tutti 1 2 6)" "9"\neq "nessuno" "$(somma_tutti)" "0"', ['`for n in "$@"`', 'Usa variabili `local`.']),
   ('Aggiungi `e_quadrato` che restituisce vero (0) se il numero è un quadrato perfetto, senza stampare nulla.', 'check "16" e_quadrato 16\ncheck "1" e_quadrato 1\ncheck "15 no" eval \'! e_quadrato 15\'', ['Prova `i` da 0 finché `i * i <= n`.', 'Se `i * i` è uguale a n, `return 0`.']),
 ], 'in_fahrenheit() {\n  echo $(( $1 * 9 / 5 + 32 ))\n}\n\nsomma_tutti() {\n  local t=0\n  local n\n  for n in "$@"; do\n    t=$(( t + n ))\n  done\n  echo "$t"\n}\n\ne_quadrato() {\n  local i=0\n  while [ $(( i * i )) -le "$1" ]; do\n    if [ $(( i * i )) -eq "$1" ]; then\n      return 0\n    fi\n    i=$(( i + 1 ))\n  done\n  return 1\n}\n', SCRIVI))

# ------------------------------------------------------------ 5
sec('Testo', 'lunghezza e pezzi, sostituire, togliere prefissi e suffissi, maiuscole, modelli, scorrere le lettere', [
 L('01-lunghezza', 'Lunghezza e pezzi di testo',
   """```bash
s="pixel"
echo ${#s}        # 5 (la lunghezza)
echo ${s:0:3}     # pix (da 0, lunghi 3)
echo ${s:2}       # xel (da 2 alla fine)
```""",
   'n="Leonardo"\necho "${#n} ${n:0:1}"',
   'Scrivi `codice` che stampa le prime 3 lettere seguite dalle ultime 2 (`Leonardo` → `Leodo`).',
   'codice() {\n  local s=$1\n  echo "${s:0:3}${s:$(( ${#s} - 2 ))}"\n}\n',
   'eq "Leonardo" "$(codice Leonardo)" "Leodo"\neq "Pixel" "$(codice Pixel)" "Pixel"',
   ['Le prime 3: `${s:0:3}`.', 'Le ultime 2 partono da `${#s} - 2`.'], start=SCRIVI),
 L('02-sostituire', 'Sostituire: ${s//a/b}',
   """```bash
s="banana"
echo ${s/a/o}      # bonana (solo la prima)
echo ${s//a/o}     # bonono (tutte)
echo ${s//a/}      # bnn (le toglie)
```""",
   'frase="il gatto e il topo"\necho "${frase//il/un}"',
   'Scrivi `slug` che sostituisce tutti gli spazi con trattini (`il drago rosso` → `il-drago-rosso`) e `senza_vocali` che toglie tutte le `a`, `e`, `i`, `o`, `u`.',
   'slug() {\n  local s=$1\n  echo "${s// /-}"\n}\n\nsenza_vocali() {\n  local s=$1\n  s=${s//a/}\n  s=${s//e/}\n  s=${s//i/}\n  s=${s//o/}\n  s=${s//u/}\n  echo "$s"\n}\n',
   'eq "slug" "$(slug "il drago rosso")" "il-drago-rosso"\neq "vocali" "$(senza_vocali "pixel code")" "pxl cd"',
   ['`${s// /-}` sostituisce gli spazi.', 'Una sostituzione per ogni vocale.'], start=SCRIVI),
 L('03-prefissi', 'Togliere inizio e fine: # e %',
   """Molto utile con i nomi di file:

```bash
f="foto/vacanze/mare.jpg"
echo ${f##*/}     # mare.jpg   (toglie tutto fino all'ultimo /)
echo ${f%/*}      # foto/vacanze  (toglie dall'ultimo / in poi)
echo ${f%.jpg}    # foto/vacanze/mare
echo ${f##*.}     # jpg        (l'estensione)
```

`#` toglie dall'inizio, `%` dalla fine; raddoppiati (`##`, `%%`) tolgono il più possibile.""",
   'f="documenti/lettera.txt"\necho "${f##*/} ${f##*.}"',
   'Scrivi `nome_file` (solo il nome finale, senza cartelle), `estensione` e `cambia_estensione` che riceve un percorso e una nuova estensione (`cambia_estensione a/foto.png jpg` → `a/foto.jpg`).',
   'nome_file() {\n  echo "${1##*/}"\n}\n\nestensione() {\n  echo "${1##*.}"\n}\n\ncambia_estensione() {\n  echo "${1%.*}.$2"\n}\n',
   'eq "nome" "$(nome_file foto/vacanze/mare.jpg)" "mare.jpg"\neq "estensione" "$(estensione foto/mare.jpg)" "jpg"\neq "cambia" "$(cambia_estensione a/foto.png jpg)" "a/foto.jpg"',
   ['`${1##*/}` e `${1##*.}`', '`${1%.*}` toglie l\'estensione.'], start=SCRIVI),
 L('04-maiuscole', 'Maiuscole e minuscole: tr',
   """Per cambiare maiuscole e minuscole si usa il comando `tr` (*translate*), che legge il testo da una **pipe** `|`:

```bash
echo "Ciao" | tr 'a-z' 'A-Z'    # CIAO
echo "Ciao" | tr 'A-Z' 'a-z'    # ciao
echo "a-b-c" | tr '-' ' '       # a b c
echo "banana" | tr -d 'a'       # bnn (cancella)
```""",
   'echo "PixelCode" | tr \'A-Z\' \'a-z\'',
   'Scrivi `stessa_parola` che riceve due parole e stampa `si` se sono uguali ignorando le maiuscole, altrimenti `no`.',
   'stessa_parola() {\n  local a\n  local b\n  a=$(echo "$1" | tr \'A-Z\' \'a-z\')\n  b=$(echo "$2" | tr \'A-Z\' \'a-z\')\n  if [ "$a" = "$b" ]; then\n    echo "si"\n  else\n    echo "no"\n  fi\n}\n',
   'eq "maiuscole" "$(stessa_parola Drago DRAGO)" "si"\neq "uguali" "$(stessa_parola elfo elfo)" "si"\neq "diverse" "$(stessa_parola orco orchi)" "no"',
   ['`a=$(echo "$1" | tr \'A-Z\' \'a-z\')`', 'Poi confronta con `=`.'], start=SCRIVI),
 L('05-modelli', 'Riconoscere il testo: =~',
   """Dentro `[[ ]]`, l'operatore `=~` controlla se il testo corrisponde a un'**espressione regolare**:

```bash
[[ "$x" =~ ^[0-9]+$ ]]          # solo cifre
[[ "$email" =~ @ ]]             # contiene una @
[[ "$s" =~ ^[A-Z] ]]            # inizia con una maiuscola
```

- `^` inizio, `$` fine
- `[0-9]` una cifra, `+` "una o più volte\"""",
   'x="2024"\nif [[ "$x" =~ ^[0-9]+$ ]]; then echo "numero"; fi',
   'Scrivi `e_numero` che stampa `si` se l\'argomento è un numero intero (con un eventuale `-` davanti), altrimenti `no`.',
   'e_numero() {\n  if [[ "$1" =~ ^-?[0-9]+$ ]]; then\n    echo "si"\n  else\n    echo "no"\n  fi\n}\n',
   'eq "42" "$(e_numero 42)" "si"\neq "-7" "$(e_numero -7)" "si"\neq "testo" "$(e_numero ciao)" "no"\neq "misto" "$(e_numero 4a)" "no"\neq "vuoto" "$(e_numero "")" "no"',
   ['`^-?[0-9]+$`: un `-` facoltativo, poi solo cifre.', '`?` vuol dire "zero o una volta".'], start=SCRIVI),
 L('06-lettere', 'Scorrere le lettere',
   """Per scorrere un testo lettera per lettera si usa un ciclo sugli indici:

```bash
s="ciao"
for (( i = 0; i < ${#s}; i++ )); do
  c=${s:i:1}
  echo "$c"
done
```""",
   's="abc"\nr=""\nfor (( i = 0; i < ${#s}; i++ )); do\n  r="${s:i:1}$r"\ndone\necho "$r"',
   'Scrivi `somma_cifre` che stampa la somma di tutte le cifre presenti nel testo (`R2-D2` → 4).',
   'somma_cifre() {\n  local s=$1\n  local t=0\n  local i\n  local c\n  for (( i = 0; i < ${#s}; i++ )); do\n    c=${s:i:1}\n    if [[ "$c" =~ [0-9] ]]; then\n      t=$(( t + c ))\n    fi\n  done\n  echo "$t"\n}\n',
   'eq "R2-D2" "$(somma_cifre R2-D2)" "4"\neq "data" "$(somma_cifre 3/12)" "6"\neq "nessuna" "$(somma_cifre ciao)" "0"',
   ['`c=${s:i:1}` è la lettera in posizione i.', 'Controlla se è una cifra con `[[ "$c" =~ [0-9] ]]`.'], start=SCRIVI),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `rovescia` che stampa il testo al contrario.', 'eq "pixel" "$(rovescia pixel)" "lexip"\neq "vuoto" "$(rovescia "")" ""', ['Scorri le lettere.', 'Metti ogni lettera **davanti**: `r="$c$r"`.']),
   ('Aggiungi `palindroma` che stampa `si` o `no` (ignora spazi e maiuscole).', 'eq "Anna" "$(palindroma Anna)" "si"\neq "frase" "$(palindroma "I topi non avevano nipoti")" "si"\neq "no" "$(palindroma pixel)" "no"', ['Togli gli spazi con `${s// /}` e porta in minuscolo con `tr`.', 'Confronta con `$(rovescia "$p")`.']),
   ('Aggiungi `acronimo` che stampa le iniziali maiuscole delle parole.', 'eq "PNG" "$(acronimo "portable network graphics")" "PNG"\neq "spazi" "$(acronimo "ciao  mondo")" "CM"', ['`for p in $1` (senza virgolette!) spezza sugli spazi.', 'Prendi `${p:0:1}` e alla fine usa `tr`.']),
 ], 'rovescia() {\n  local s=$1\n  local r=""\n  local i\n  for (( i = 0; i < ${#s}; i++ )); do\n    r="${s:i:1}$r"\n  done\n  echo "$r"\n}\n\npalindroma() {\n  local p\n  p=$(echo "${1// /}" | tr \'A-Z\' \'a-z\')\n  if [ "$p" = "$(rovescia "$p")" ]; then\n    echo "si"\n  else\n    echo "no"\n  fi\n}\n\nacronimo() {\n  local r=""\n  local p\n  for p in $1; do\n    r="$r${p:0:1}"\n  done\n  echo "$r" | tr \'a-z\' \'A-Z\'\n}\n', SCRIVI))

# ------------------------------------------------------------ 6
sec('Array', 'creare e leggere, scorrere, aggiungere, indici, pezzi e unset, ordinare', [
 L('01-array', 'Array',
   """Un **array** è una lista di valori, tra parentesi e separati da spazi. Gli indici partono da 0:

```bash
zaino=(spada mappa corda)
echo "${zaino[0]}"      # spada
echo "${#zaino[@]}"     # 3 (quanti sono)
echo "${zaino[@]}"      # tutti
```""",
   'voti=(7 9 6)\necho "${voti[1]} ${#voti[@]}"',
   'Scrivi `primo_e_quanti` che riceve degli argomenti, li mette in un array `local v=("$@")` e stampa il primo elemento e quanti sono, separati da uno spazio.',
   'primo_e_quanti() {\n  local v=("$@")\n  echo "${v[0]} ${#v[@]}"\n}\n',
   'eq "tre" "$(primo_e_quanti spada mappa corda)" "spada 3"\neq "uno" "$(primo_e_quanti arco)" "arco 1"',
   ['`local v=("$@")`', '`"${v[0]} ${#v[@]}"`'], start=SCRIVI),
 L('02-scorrere', 'Scorrere un array',
   """```bash
for o in "${zaino[@]}"; do
  echo "- $o"
done
```

Le virgolette attorno a `"${zaino[@]}"` tengono insieme gli elementi con spazi.""",
   'nomi=("Ada Lovelace" "Alan Turing")\nfor n in "${nomi[@]}"; do\n  echo "$n"\ndone',
   'Scrivi `pari` che stampa, separati da spazi, solo gli argomenti pari.',
   'pari() {\n  local r=()\n  local n\n  for n in "$@"; do\n    if [ $(( n % 2 )) -eq 0 ]; then\n      r+=("$n")\n    fi\n  done\n  echo "${r[*]}"\n}\n',
   'eq "pari" "$(pari 1 2 3 4 6)" "2 4 6"\neq "nessuno" "$(pari 1 3)" ""',
   ['Raccogli in un array `r`.', '`"${r[*]}"` unisce con gli spazi.'], start=SCRIVI),
 L('03-aggiungere', 'Aggiungere: +=',
   """```bash
zaino=()
zaino+=(spada)
zaino+=(mappa corda)
zaino[5]=scudo        # si può anche scrivere in una posizione
```""",
   'v=(1 2)\nv+=(3)\necho "${v[@]}"',
   'Scrivi `unici` che stampa gli argomenti senza doppioni, nell\'ordine in cui compaiono la prima volta.',
   'unici() {\n  local r=()\n  local x\n  local y\n  local trovato\n  for x in "$@"; do\n    trovato=no\n    for y in "${r[@]}"; do\n      if [ "$x" = "$y" ]; then\n        trovato=si\n      fi\n    done\n    if [ "$trovato" = "no" ]; then\n      r+=("$x")\n    fi\n  done\n  echo "${r[*]}"\n}\n',
   'eq "unici" "$(unici mappa corda mappa arco corda)" "mappa corda arco"\neq "tutti diversi" "$(unici a b)" "a b"',
   ['Per ogni elemento, controlla se è già in `r`.', 'Aggiungi con `r+=("$x")`.'], start=SCRIVI),
 L('04-indici', 'Gli indici: ${!v[@]}',
   """`${!v[@]}` è la lista degli **indici** dell'array: utile quando serve sapere la posizione.

```bash
v=(spada mappa)
for i in "${!v[@]}"; do
  echo "$i: ${v[$i]}"
done
```""",
   'v=(a b c)\nfor i in "${!v[@]}"; do\n  echo "$(( i + 1 )). ${v[$i]}"\ndone',
   'Scrivi `posizione` che riceve un elemento da cercare seguito dalla lista, e stampa la posizione (da 0) della sua prima comparsa, oppure `-1`.',
   'posizione() {\n  local cerca=$1\n  shift\n  local v=("$@")\n  local i\n  for i in "${!v[@]}"; do\n    if [ "${v[$i]}" = "$cerca" ]; then\n      echo "$i"\n      return\n    fi\n  done\n  echo -1\n}\n',
   'eq "mappa" "$(posizione mappa spada mappa corda)" "1"\neq "primo" "$(posizione spada spada mappa)" "0"\neq "assente" "$(posizione arco spada)" "-1"',
   ['`shift` toglie il primo argomento: poi `"$@"` è la lista.', '`for i in "${!v[@]}"`'], start=SCRIVI),
 L('05-pezzi', 'Pezzi di array e unset',
   """```bash
v=(a b c d e)
echo "${v[@]:1:3}"    # b c d (da 1, tre elementi)
echo "${v[@]: -2}"    # d e (gli ultimi 2: serve lo spazio!)
unset 'v[0]'          # toglie un elemento
```""",
   'v=(10 20 30 40)\necho "${v[@]:1:2}"',
   'Scrivi `coda_turno` che riceve dei nomi: stampa su una riga il primo (che "esce") e su una seconda riga gli altri separati da spazi.',
   'coda_turno() {\n  local v=("$@")\n  echo "${v[0]}"\n  echo "${v[*]:1}"\n}\n',
   'eq "turno" "$(coda_turno Ada Bob Cid)" "$(printf \'Ada\\nBob Cid\')"\neq "uno solo" "$(coda_turno Ada)" "$(printf \'Ada\\n\')"',
   ['Il primo è `${v[0]}`.', 'Gli altri: `${v[*]:1}`.'], start=SCRIVI),
 L('06-ordinare', 'Ordinare',
   """Bash non sa ordinare gli array da solo: si usano i comandi `printf` e `sort`. `printf '%s\\n'` stampa un elemento per riga, `sort` li ordina (`-n` per i numeri, `-r` al contrario):

```bash
v=(pera mela banana)
printf '%s\\n' "${v[@]}" | sort
printf '%s\\n' 5 20 3 | sort -n
```""",
   'printf \'%s\\n\' 5 20 3 | sort -n',
   'Scrivi `podio` che stampa, separati da spazi, i 3 numeri più alti tra gli argomenti, dal più alto (usa `sort -nr` e `head -n 3`).',
   'podio() {\n  local r\n  r=$(printf \'%s\\n\' "$@" | sort -nr | head -n 3)\n  echo $r\n}\n',
   'eq "podio" "$(podio 40 90 10 70 85)" "90 85 70"\neq "pochi" "$(podio 5 9)" "9 5"',
   ['`printf \'%s\\n\' "$@" | sort -nr | head -n 3`', '`echo $r` senza virgolette mette tutto su una riga.'], start=SCRIVI),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `conta` che riceve un valore e una lista, e stampa quante volte il valore compare.', 'eq "tre 1" "$(conta 1 1 3 1 1)" "3"\neq "nessuno" "$(conta 9 2)" "0"', ['`local x=$1; shift`', 'Poi scorri `"$@"`.']),
   ('Aggiungi `media` che stampa la media intera degli argomenti (0 se nessuno).', 'eq "media" "$(media 6 7 8 11)" "8"\neq "vuoto" "$(media)" "0"', ['Somma e dividi per `$#`.', 'Controlla prima se `$#` è 0.']),
   ('Aggiungi `ordinate_uniche` che stampa le parole senza doppioni e in ordine alfabetico, separate da spazi (usa `sort -u`).', 'eq "uniche" "$(ordinate_uniche mappa corda mappa arco)" "arco corda mappa"', ['`printf \'%s\\n\' "$@" | sort -u`', '`sort -u` toglie anche i doppioni.']),
 ], 'conta() {\n  local x=$1\n  shift\n  local c=0\n  local n\n  for n in "$@"; do\n    if [ "$n" = "$x" ]; then\n      c=$(( c + 1 ))\n    fi\n  done\n  echo "$c"\n}\n\nmedia() {\n  if [ "$#" -eq 0 ]; then\n    echo 0\n    return\n  fi\n  local t=0\n  local n\n  for n in "$@"; do\n    t=$(( t + n ))\n  done\n  echo $(( t / $# ))\n}\n\nordinate_uniche() {\n  local r\n  r=$(printf \'%s\\n\' "$@" | sort -u)\n  echo $r\n}\n', SCRIVI))

# ------------------------------------------------------------ 7
sec('Pipe e filtri', 'pipe, grep, wc, cut, sort e uniq, leggere riga per riga', [
 L('01-pipe', 'Collegare comandi: |',
   """La **pipe** `|` passa l'output di un comando come input al successivo. Con `<<<` si passa un testo come input:

```bash
echo "uno due tre" | wc -w      # 3 parole
tr 'a-z' 'A-Z' <<< "ciao"       # CIAO
```

Una funzione può leggere l'input con altri comandi: `conta() { wc -l; }`.""",
   'echo "banana" | tr \'a\' \'o\' | tr \'b\' \'B\'',
   'Scrivi `urla` che legge il testo dall\'**input** (non dagli argomenti!) e lo stampa in maiuscolo con un `!` alla fine. Si userà così: `echo ciao | urla`.',
   'urla() {\n  local s\n  s=$(tr \'a-z\' \'A-Z\')\n  echo "$s!"\n}\n',
   'eq "ciao" "$(echo ciao | urla)" "CIAO!"\neq "frase" "$(urla <<< "al lupo")" "AL LUPO!"',
   ['Dentro la funzione, `tr` legge l\'input della funzione.', '`s=$(tr \'a-z\' \'A-Z\')` e poi `echo "$s!"`.'], start=SCRIVI),
 L('02-grep', 'Cercare righe: grep',
   """`grep` stampa solo le righe che contengono un testo:

```bash
grep "drago" file.txt     # le righe con "drago"
grep -i "drago"           # ignora le maiuscole
grep -v "drago"           # le righe SENZA drago
grep -c "drago"           # quante righe
```""",
   'printf \'mela\\npera\\nmelone\\n\' | grep "mel"',
   'Scrivi `solo_errori` che legge dall\'input delle righe di log e stampa solo quelle che contengono `ERRORE` (anche scritto in minuscolo), e `conta_errori` che ne stampa il numero.',
   'solo_errori() {\n  grep -i "errore"\n}\n\nconta_errori() {\n  grep -ci "errore"\n}\n',
   'log=$(printf \'ok avvio\\nERRORE disco\\nok rete\\nerrore memoria\\n\')\neq "righe" "$(solo_errori <<< "$log")" "$(printf \'ERRORE disco\\nerrore memoria\')"\neq "quante" "$(conta_errori <<< "$log")" "2"',
   ['`grep -i "errore"` ignora le maiuscole.', '`-c` conta le righe.'], start=SCRIVI),
 L('03-wc', 'Contare: wc',
   """`wc` (*word count*) conta:

```bash
wc -l    # righe
wc -w    # parole
wc -c    # caratteri (byte)
```

Attenzione: su macOS `wc` aggiunge degli spazi davanti al numero! Per toglierli si può fare `$(( $(wc -l) ))` oppure `| tr -d ' '`.""",
   'echo "uno due tre" | wc -w | tr -d \' \'',
   'Scrivi `conta_parole` che stampa quante parole ci sono negli argomenti e `conta_righe` che stampa quante righe arrivano dall\'input. Il risultato deve essere **solo il numero**, senza spazi.',
   'conta_parole() {\n  echo "$*" | wc -w | tr -d \' \'\n}\n\nconta_righe() {\n  wc -l | tr -d \' \'\n}\n',
   'eq "parole" "$(conta_parole "il drago" rosso)" "3"\neq "righe" "$(printf \'a\\nb\\nc\\n\' | conta_righe)" "3"',
   ['`echo "$*" | wc -w`', 'Togli gli spazi con `tr -d \' \'`.'], start=SCRIVI),
 L('04-cut', 'Prendere colonne: cut',
   """`cut` prende dei pezzi da ogni riga. Con `-d` dici il separatore e con `-f` quale campo:

```bash
echo "Ada,12,maga" | cut -d',' -f1     # Ada
echo "Ada,12,maga" | cut -d',' -f2,3   # 12,maga
```""",
   'printf \'Ada,12\\nBob,15\\n\' | cut -d\',\' -f1',
   'Scrivi `nomi` che legge righe CSV come `nome,eta,classe` e stampa solo i nomi, uno per riga, e `classi` che stampa la terza colonna.',
   'nomi() {\n  cut -d\',\' -f1\n}\n\nclassi() {\n  cut -d\',\' -f3\n}\n',
   'dati=$(printf \'Ada,12,maga\\nBob,15,guerriero\\n\')\neq "nomi" "$(nomi <<< "$dati")" "$(printf \'Ada\\nBob\')"\neq "classi" "$(classi <<< "$dati")" "$(printf \'maga\\nguerriero\')"',
   ['`cut -d\',\' -f1`', 'La terza colonna è `-f3`.'], start=SCRIVI),
 L('05-sort-uniq', 'Ordinare e contare: sort e uniq',
   """- `sort` ordina le righe; `sort -n` come numeri; `sort -r` al contrario
- `uniq` toglie le righe uguali **consecutive** (per questo si usa dopo `sort`)
- `uniq -c` le conta
- `head -n 3` prende le prime 3 righe, `tail -n 3` le ultime""",
   'printf \'b\\na\\nb\\n\' | sort | uniq',
   'Scrivi `piu_frequente` che legge delle parole (una per riga) dall\'input e stampa quella che compare più volte (a parità, la prima in ordine alfabetico).',
   'piu_frequente() {\n  sort | uniq -c | sort -k1,1nr -k2,2 | head -n 1 | awk \'{print $2}\'\n}\n',
   'eq "frequente" "$(printf \'b\\na\\nb\\na\\nc\\n\' | piu_frequente)" "a"\neq "chiaro" "$(printf \'x\\ny\\ny\\n\' | piu_frequente)" "y"',
   ['`sort | uniq -c` dà righe come `2 a`.', 'Poi `sort -k1,1nr -k2,2 | head -n 1` e prendi la parola con `awk \'{print $2}\'`.'], start=SCRIVI),
 L('06-while-read', 'Leggere riga per riga',
   """Per fare qualcosa con **ogni riga** dell'input si usa `while read`:

```bash
while read -r riga; do
  echo "> $riga"
done
```

Con `IFS=','` si può anche spezzare ogni riga in più variabili:

```bash
while IFS=',' read -r nome eta; do
  echo "$nome ha $eta anni"
done
```""",
   'printf \'uno\\ndue\\n\' | while read -r r; do\n  echo "[$r]"\ndone',
   'Scrivi `somma_colonna` che legge righe CSV come `oggetto,prezzo` e stampa la somma dei prezzi.',
   'somma_colonna() {\n  local t=0\n  local nome\n  local prezzo\n  while IFS=\',\' read -r nome prezzo; do\n    t=$(( t + prezzo ))\n  done\n  echo "$t"\n}\n',
   'eq "somma" "$(printf \'spada,50\\nscudo,30\\npozione,5\\n\' | somma_colonna)" "85"\neq "vuoto" "$(printf \'\' | somma_colonna)" "0"',
   ['`while IFS=\',\' read -r nome prezzo; do`', 'Somma `prezzo` in `t` e stampa alla fine.'], start=SCRIVI),
], B('Boss: l\'analista dei registri', 'L\'analista legge registri di gioco.', [
   ('Scrivi `vittorie` che legge righe `giocatore,esito` (esito `vinto` o `perso`) e stampa quante righe sono `vinto`.', 'r=$(printf \'Ada,vinto\\nBob,perso\\nAda,vinto\\nCid,vinto\\n\')\neq "vittorie" "$(vittorie <<< "$r")" "3"', ['`grep -c ",vinto"`', 'Oppure un ciclo `while read`.']),
   ('Aggiungi `giocatori` che stampa i nomi dei giocatori senza doppioni, in ordine alfabetico, uno per riga.', 'r=$(printf \'Bob,perso\\nAda,vinto\\nBob,vinto\\n\')\neq "giocatori" "$(giocatori <<< "$r")" "$(printf \'Ada\\nBob\')"', ['`cut -d\',\' -f1`', 'Poi `sort -u`.']),
   ('Aggiungi `campione` che stampa il giocatore con più vittorie.', 'r=$(printf \'Ada,vinto\\nBob,vinto\\nBob,vinto\\nAda,perso\\n\')\neq "campione" "$(campione <<< "$r")" "Bob"', ['Tieni solo le vittorie con `grep`.', 'Poi nomi, `sort | uniq -c | sort -nr | head -n 1`.']),
 ], 'vittorie() {\n  grep -c ",vinto"\n}\n\ngiocatori() {\n  cut -d\',\' -f1 | sort -u\n}\n\ncampione() {\n  grep ",vinto" | cut -d\',\' -f1 | sort | uniq -c | sort -k1,1nr -k2,2 | head -n 1 | awk \'{print $2}\'\n}\n', SCRIVI))

# ------------------------------------------------------------ 8
sec('File', 'scrivere con > e >>, leggere un file, controllare i file, scorrere i file, here-doc, creare cartelle', [
 L('01-scrivere', 'Scrivere su file: > e >>',
   """- `>` scrive l'output in un file, **sostituendo** il contenuto
- `>>` **aggiunge** in fondo
- `cat file` stampa un file

```bash
echo "prima riga" > note.txt
echo "seconda" >> note.txt
cat note.txt
```""",
   'echo "ciao" > saluto.txt\ncat saluto.txt',
   'Scrivi `registra` che riceve un nome di file e un messaggio e **aggiunge** il messaggio come nuova riga in fondo al file.',
   'registra() {\n  echo "$2" >> "$1"\n}\n',
   'rm -f diario.txt\nregistra diario.txt "giorno 1"\nregistra diario.txt "giorno 2"\neq "file" "$(cat diario.txt)" "$(printf \'giorno 1\\ngiorno 2\')"',
   ['`echo "$2" >> "$1"`', 'Con `>` si perderebbero le righe precedenti.'], start=SCRIVI),
 L('02-leggere', 'Leggere un file',
   """Un file si può passare come input a un comando o a un ciclo con `<`:

```bash
wc -l < note.txt
while read -r riga; do
  echo "> $riga"
done < note.txt
```""",
   'printf \'a\\nb\\n\' > lettere.txt\nwhile read -r r; do echo "-$r-"; done < lettere.txt',
   'Scrivi `numera` che riceve un nome di file e ne stampa le righe numerate così: `1: prima`, `2: seconda`…',
   'numera() {\n  local n=0\n  local riga\n  while read -r riga; do\n    n=$(( n + 1 ))\n    echo "$n: $riga"\n  done < "$1"\n}\n',
   'printf \'spada\\nmappa\\n\' > zaino.txt\neq "numerate" "$(numera zaino.txt)" "$(printf \'1: spada\\n2: mappa\')"',
   ['`while read -r riga; do ... done < "$1"`', 'Un contatore `n`.'], start=SCRIVI),
 L('03-test-file', 'Controllare i file',
   """```bash
[ -f note.txt ]     # esiste ed è un file
[ -d foto ]         # esiste ed è una cartella
[ -e qualcosa ]     # esiste
[ -s note.txt ]     # esiste e non è vuoto
```""",
   'touch vuoto.txt\nif [ -f vuoto.txt ] && [ ! -s vuoto.txt ]; then echo "file vuoto"; fi',
   'Scrivi `descrivi` che riceve un percorso e stampa `cartella`, `file vuoto`, `file` oppure `non esiste`.',
   'descrivi() {\n  if [ -d "$1" ]; then\n    echo "cartella"\n  elif [ -f "$1" ] && [ ! -s "$1" ]; then\n    echo "file vuoto"\n  elif [ -f "$1" ]; then\n    echo "file"\n  else\n    echo "non esiste"\n  fi\n}\n',
   'mkdir -p scrigno\n: > vuoto.txt\necho x > pieno.txt\nrm -f fantasma.txt\neq "cartella" "$(descrivi scrigno)" "cartella"\neq "vuoto" "$(descrivi vuoto.txt)" "file vuoto"\neq "pieno" "$(descrivi pieno.txt)" "file"\neq "assente" "$(descrivi fantasma.txt)" "non esiste"',
   ['Controlla prima `-d`.', '`[ ! -s "$1" ]` vuol dire "è vuoto".'], start=SCRIVI),
 L('04-glob', 'Tanti file: i caratteri jolly',
   """`*` sta per "qualsiasi testo": `*.txt` diventa la lista di tutti i file che finiscono con `.txt` nella cartella.

```bash
for f in *.txt; do
  echo "trovato $f"
done
```

Se non c'è nessun file, il modello resta scritto così com'è: conviene controllare con `[ -e "$f" ]`.""",
   'touch a.log b.log\nfor f in *.log; do echo "$f"; done',
   'Scrivi `conta_estensione` che riceve una cartella e un\'estensione e stampa quanti file con quell\'estensione ci sono nella cartella.',
   'conta_estensione() {\n  local n=0\n  local f\n  for f in "$1"/*."$2"; do\n    if [ -e "$f" ]; then\n      n=$(( n + 1 ))\n    fi\n  done\n  echo "$n"\n}\n',
   'rm -rf bottino\nmkdir bottino\ntouch bottino/a.png bottino/b.png bottino/c.txt\neq "png" "$(conta_estensione bottino png)" "2"\neq "txt" "$(conta_estensione bottino txt)" "1"\neq "nessuno" "$(conta_estensione bottino jpg)" "0"',
   ['`for f in "$1"/*."$2"`', 'Conta solo se `[ -e "$f" ]`.'], start=SCRIVI),
 L('05-heredoc', 'Testi lunghi: here-doc',
   """Un **here-doc** passa più righe di testo come input, fino alla parola di chiusura:

```bash
cat > config.txt <<FINE
nome=PixelCode
livello=3
FINE
```

Le variabili dentro vengono sostituite (a meno che la parola sia tra virgolette: `<<'FINE'`).""",
   'nome="Ada"\ncat <<FINE\nCiao $nome\nbenvenuta\nFINE',
   'Scrivi `crea_scheda` che riceve un nome di file, un nome e un livello, e scrive nel file (sostituendolo) queste tre righe con un here-doc:\n\n```\n[eroe]\nnome=NOME\nlivello=LIVELLO\n```',
   'crea_scheda() {\n  cat > "$1" <<FINE\n[eroe]\nnome=$2\nlivello=$3\nFINE\n}\n',
   'crea_scheda eroe.ini Ada 7\neq "file" "$(cat eroe.ini)" "$(printf \'[eroe]\\nnome=Ada\\nlivello=7\')"\ncrea_scheda eroe.ini Bob 2\neq "sostituito" "$(grep -c nome eroe.ini)" "1"',
   ['`cat > "$1" <<FINE` ... `FINE`', 'La parola di chiusura deve stare da sola sulla riga, senza spazi davanti.'], start=SCRIVI),
 L('06-cartelle', 'Cartelle: mkdir, cp, mv, rm',
   """```bash
mkdir -p a/b/c       # crea anche le cartelle intermedie
cp file.txt copia.txt
mv vecchio.txt nuovo.txt     # sposta o rinomina
rm file.txt
ls cartella
```

Attenzione: `rm` cancella **per sempre**, senza cestino!""",
   'mkdir -p prova/dentro\ntouch prova/dentro/x.txt\nls prova/dentro',
   'Scrivi `archivia` che riceve una cartella e un nome di file: crea la sottocartella `archivio` dentro la cartella (se manca) e ci **sposta** il file.',
   'archivia() {\n  mkdir -p "$1/archivio"\n  mv "$1/$2" "$1/archivio/"\n}\n',
   'rm -rf scrivania\nmkdir scrivania\necho dati > scrivania/vecchio.txt\narchivia scrivania vecchio.txt\ncheck "spostato" [ -f scrivania/archivio/vecchio.txt ]\ncheck "non più qui" [ ! -e scrivania/vecchio.txt ]\neq "contenuto" "$(cat scrivania/archivio/vecchio.txt)" "dati"',
   ['`mkdir -p "$1/archivio"`', '`mv "$1/$2" "$1/archivio/"`'], start=SCRIVI),
], B('Boss: il custode dell\'archivio', 'Il custode tiene in ordine i file del regno.', [
   ('Scrivi `salva_punti` che riceve un file, un nome e dei punti e aggiunge la riga `nome,punti`.', 'rm -f classifica.csv\nsalva_punti classifica.csv Ada 9\nsalva_punti classifica.csv Bob 5\neq "file" "$(cat classifica.csv)" "$(printf \'Ada,9\\nBob,5\')"', ['`echo "$2,$3" >> "$1"`', 'Aggiungi, non sostituire.']),
   ('Aggiungi `migliore` che riceve il file e stampa il nome con più punti.', 'printf \'Ada,9\\nBob,5\\nCid,12\\n\' > classifica.csv\neq "migliore" "$(migliore classifica.csv)" "Cid"', ['`sort -t\',\' -k2 -nr "$1" | head -n 1`', 'Poi `cut -d\',\' -f1`.']),
   ('Aggiungi `totale_punti` che riceve il file e stampa la somma dei punti (0 se il file non esiste).', 'printf \'Ada,9\\nBob,5\\n\' > classifica.csv\neq "totale" "$(totale_punti classifica.csv)" "14"\nrm -f niente.csv\neq "assente" "$(totale_punti niente.csv)" "0"', ['Controlla prima con `[ -f "$1" ]`.', '`while IFS=\',\' read -r n p; do ... done < "$1"`']),
 ], 'salva_punti() {\n  echo "$2,$3" >> "$1"\n}\n\nmigliore() {\n  sort -t\',\' -k2 -nr "$1" | head -n 1 | cut -d\',\' -f1\n}\n\ntotale_punti() {\n  local t=0\n  local n\n  local p\n  if [ ! -f "$1" ]; then\n    echo 0\n    return\n  fi\n  while IFS=\',\' read -r n p; do\n    t=$(( t + p ))\n  done < "$1"\n  echo "$t"\n}\n', SCRIVI))

# ------------------------------------------------------------ 9
sec('Script robusti', 'codici di uscita, && e || tra comandi, errori su stderr, controllare gli argomenti, printf, funzioni di supporto', [
 L('01-codici', 'Codici di uscita: $?',
   """Ogni comando, finendo, restituisce un **codice di uscita**: `0` se è andato bene, un altro numero se no. `$?` contiene quello dell'ultimo comando:

```bash
grep -q "drago" file.txt
echo $?    # 0 se l'ha trovato, 1 se no
```

`grep -q` non stampa niente: serve solo il codice.""",
   'ls /cartella_che_non_esiste 2> /dev/null\necho "codice: $?"',
   'Scrivi `contiene` che riceve un testo e una parola e restituisce vero (0) se la parola è nel testo, senza stampare niente (usa `grep -q`).',
   'contiene() {\n  echo "$1" | grep -q "$2"\n}\n',
   'check "trovata" contiene "il drago rosso" drago\ncheck "non trovata" eval \'! contiene "il drago rosso" elfo\'\neq "silenziosa" "$(contiene "abc" b)" ""',
   ['`echo "$1" | grep -q "$2"`', 'Il codice dell\'ultimo comando diventa quello della funzione.'], start=SCRIVI),
 L('02-and-or', 'Comandi a catena: && e ||',
   """- `a && b`: esegue `b` **solo se** `a` è andato bene
- `a || b`: esegue `b` **solo se** `a` è fallito

```bash
mkdir cartella && echo "creata"
grep -q drago file.txt || echo "nessun drago"
```""",
   '[ 5 -gt 3 ] && echo "vero"\n[ 1 -gt 3 ] || echo "falso"',
   'Scrivi `assicura_cartella` che riceve un nome: se la cartella esiste già stampa `esiste`, altrimenti la crea e stampa `creata`. Usa `&&` e `||` invece di `if`.',
   'assicura_cartella() {\n  [ -d "$1" ] && echo "esiste" || { mkdir -p "$1" && echo "creata"; }\n}\n',
   'rm -rf tana\neq "prima volta" "$(assicura_cartella tana)" "creata"\ncheck "esiste ora" [ -d tana ]\neq "seconda volta" "$(assicura_cartella tana)" "esiste"',
   ['`[ -d "$1" ] && echo "esiste" || ...`', 'Raggruppa con `{ mkdir -p "$1" && echo "creata"; }`.'], start=SCRIVI),
 L('03-stderr', 'Messaggi di errore: >&2',
   """I programmi hanno due uscite: lo **standard output** (i risultati) e lo **standard error** (gli errori). I messaggi di errore vanno su stderr con `>&2`, così non si mescolano ai risultati:

```bash
echo "file non trovato" >&2
comando 2> /dev/null      # butta via gli errori
comando 2>&1              # unisce gli errori all'output
```""",
   'echo "risultato"\necho "attenzione!" >&2',
   'Scrivi `dividi` che stampa `a / b` (divisione intera); se b è 0, stampa `errore: divisione per zero` **su stderr** e restituisce 1.',
   'dividi() {\n  if [ "$2" -eq 0 ]; then\n    echo "errore: divisione per zero" >&2\n    return 1\n  fi\n  echo $(( $1 / $2 ))\n}\n',
   'eq "normale" "$(dividi 17 5)" "3"\neq "stdout vuoto" "$(dividi 4 0 2> /dev/null)" ""\neq "stderr" "$(dividi 4 0 2>&1)" "errore: divisione per zero"\ncheck "codice 1" eval \'! dividi 4 0 2> /dev/null\'',
   ['`echo "..." >&2` e poi `return 1`.', 'Il risultato normale va con un semplice `echo`.'], start=SCRIVI),
 L('04-argomenti', 'Controllare gli argomenti',
   """Uno script robusto controlla di aver ricevuto ciò che serve, e se no spiega come usarlo:

```bash
saluta() {
  if [ "$#" -ne 1 ]; then
    echo "uso: saluta NOME" >&2
    return 2
  fi
  echo "Ciao $1"
}
```""",
   'f() {\n  [ "$#" -ge 1 ] || { echo "manca un argomento" >&2; return 1; }\n  echo "ok: $1"\n}\nf pixel',
   'Scrivi `area` che riceve base e altezza: se gli argomenti non sono esattamente 2 o non sono numeri interi positivi, stampa `uso: area BASE ALTEZZA` su stderr e restituisce 2; altrimenti stampa l\'area.',
   'area() {\n  if [ "$#" -ne 2 ] || ! [[ "$1" =~ ^[0-9]+$ ]] || ! [[ "$2" =~ ^[0-9]+$ ]]; then\n    echo "uso: area BASE ALTEZZA" >&2\n    return 2\n  fi\n  echo $(( $1 * $2 ))\n}\n',
   'eq "ok" "$(area 3 4)" "12"\neq "pochi" "$(area 3 2>&1)" "uso: area BASE ALTEZZA"\neq "lettere" "$(area 3 x 2>&1)" "uso: area BASE ALTEZZA"\narea 1 2 3 2> /dev/null\neq "codice" "$?" "2"',
   ['Controlla `$#` e poi i due numeri con `=~ ^[0-9]+$`.', '`return 2` dopo il messaggio.'], start=SCRIVI),
 L('05-printf', 'Formattare: printf',
   """`printf` stampa con un **formato**, come in C. Non va a capo da solo (serve `\\n`):

```bash
printf "%s ha %d anni\\n" "Ada" 12
printf "%5s|\\n" "ab"        # allinea a destra in 5 spazi: "   ab|"
printf "%-5s|\\n" "ab"       # a sinistra: "ab   |"
printf "%03d\\n" 7           # 007
```""",
   'printf "%-6s%3d\\n" "Ada" 9 "Bob" 12',
   'Scrivi `riga_tabella` che riceve un nome e dei punti e stampa il nome allineato a sinistra in 8 caratteri, poi i punti allineati a destra in 4, e infine un a capo. Ad esempio `Ada        9`.',
   'riga_tabella() {\n  printf "%-8s%4d\\n" "$1" "$2"\n}\n',
   'eq "Ada" "$(riga_tabella Ada 9)" "Ada        9"\neq "Merlino" "$(riga_tabella Merlino 120)" "Merlino  120"',
   ['`printf "%-8s%4d\\n" "$1" "$2"`', '`-` allinea a sinistra.'], start=SCRIVI),
 L('06-funzioni-supporto', 'Mettere insieme',
   """Uno script ben fatto è diviso in piccole funzioni, ognuna con un compito, che si chiamano a vicenda. Per esempio una funzione di controllo e una che fa il lavoro:

```bash
e_numero() { [[ "$1" =~ ^-?[0-9]+$ ]]; }

doppio() {
  e_numero "$1" || return 1
  echo $(( $1 * 2 ))
}
```""",
   'e_vuoto() { [ -z "$1" ]; }\ne_vuoto "" && echo "vuoto"',
   'Scrivi `e_numero` (vero se intero, anche negativo) e `somma_valide` che stampa la somma dei soli argomenti che sono numeri, ignorando gli altri, usando `e_numero`.',
   'e_numero() {\n  [[ "$1" =~ ^-?[0-9]+$ ]]\n}\n\nsomma_valide() {\n  local t=0\n  local x\n  for x in "$@"; do\n    if e_numero "$x"; then\n      t=$(( t + x ))\n    fi\n  done\n  echo "$t"\n}\n',
   'check "numero" e_numero 42\ncheck "negativo" e_numero -7\ncheck "non numero" eval \'! e_numero ciao\'\neq "somma" "$(somma_valide 3 ciao 4 -2 x)" "5"',
   ['`e_numero` contiene solo il test `[[ ... =~ ... ]]`.', 'Nel ciclo, `if e_numero "$x"; then`.'], start=SCRIVI),
], B('Boss: il contabile del regno', 'Il contabile non accetta errori.', [
   ('Scrivi `preleva` che riceve saldo e importo e stampa il nuovo saldo; se l\'importo supera il saldo stampa `saldo insufficiente` su stderr e restituisce 1.', 'eq "ok" "$(preleva 100 30)" "70"\neq "errore" "$(preleva 10 50 2>&1)" "saldo insufficiente"\ncheck "codice" eval \'! preleva 10 50 2> /dev/null\'', ['Controlla con `-gt`.', '`echo "..." >&2; return 1`']),
   ('Aggiungi `estratto` che riceve un saldo iniziale e una serie di prelievi, li applica in ordine **saltando** quelli impossibili, e stampa il saldo finale.', 'eq "estratto" "$(estratto 100 30 80 50 2> /dev/null)" "20"', ['`local s=$1; shift`', '`n=$(preleva "$s" "$x" 2> /dev/null) && s=$n`']),
   ('Aggiungi `riepilogo` che fa come `estratto` ma stampa `Saldo finale:` allineato a sinistra in 15 caratteri seguito dal saldo allineato a destra in 5.', 'eq "riepilogo" "$(riepilogo 100 30 80 50 2> /dev/null)" "Saldo finale:     20"', ['`printf "%-15s%5d\\n" "Saldo finale:" "$s"`', 'Riusa `estratto`.']),
 ], 'preleva() {\n  if [ "$2" -gt "$1" ]; then\n    echo "saldo insufficiente" >&2\n    return 1\n  fi\n  echo $(( $1 - $2 ))\n}\n\nestratto() {\n  local s=$1\n  shift\n  local x\n  local n\n  for x in "$@"; do\n    n=$(preleva "$s" "$x" 2> /dev/null) && s=$n\n  done\n  echo "$s"\n}\n\nriepilogo() {\n  printf "%-15s%5d\\n" "Saldo finale:" "$(estratto "$@")"\n}\n', SCRIVI))

# ------------------------------------------------------------ 10
sec('Strumenti potenti', 'sed, awk, sort per colonne, find, xargs, combinare tutto', [
 L('01-sed', 'Modificare il testo: sed',
   """`sed` modifica il testo che gli arriva, riga per riga. Il comando più usato è la sostituzione `s/vecchio/nuovo/`:

```bash
echo "gatto nero" | sed 's/nero/bianco/'      # gatto bianco
echo "a-a-a" | sed 's/a/b/g'                  # b-b-b (g = tutte)
sed 's/^/> /'                                 # aggiunge "> " a inizio riga
sed '/^#/d'                                   # cancella le righe che iniziano con #
```""",
   'printf \'riga uno\\n# commento\\nriga due\\n\' | sed \'/^#/d\'',
   'Scrivi `pulisci_config` che legge un file di configurazione dall\'input, toglie le righe di commento (che iniziano con `#`) e le righe vuote, e sostituisce ogni ` = ` con `=`.',
   'pulisci_config() {\n  sed -e \'/^#/d\' -e \'/^$/d\' -e \'s/ = /=/g\'\n}\n',
   'conf=$(printf \'# impostazioni\\nnome = Ada\\n\\nlivello = 3\\n\')\neq "pulito" "$(pulisci_config <<< "$conf")" "$(printf \'nome=Ada\\nlivello=3\')"',
   ['Più comandi con `-e`.', '`/^$/d` cancella le righe vuote.'], start=SCRIVI),
 L('02-awk', 'Colonne e conti: awk',
   """`awk` divide ogni riga in **campi** (`$1`, `$2`…, separati da spazi o dal separatore dato con `-F`) e può fare conti:

```bash
echo "Ada 9" | awk '{print $1}'                   # Ada
awk -F',' '{print $2}'                            # seconda colonna di un CSV
awk '{s += $2} END {print s}'                     # somma della colonna 2
awk '$2 > 5 {print $1}'                           # solo se la colonna 2 è > 5
```""",
   'printf \'Ada 9\\nBob 5\\n\' | awk \'{s += $2} END {print s}\'',
   'Scrivi `promossi` che legge righe `nome voto` e stampa i nomi con voto almeno 6, uno per riga, e `media_voti` che stampa la media dei voti (intera) usando `awk`.',
   'promossi() {\n  awk \'$2 >= 6 {print $1}\'\n}\n\nmedia_voti() {\n  awk \'{s += $2; n++} END {if (n > 0) print int(s / n); else print 0}\'\n}\n',
   'v=$(printf \'Ada 9\\nBob 5\\nCid 6\\n\')\neq "promossi" "$(promossi <<< "$v")" "$(printf \'Ada\\nCid\')"\neq "media" "$(media_voti <<< "$v")" "6"',
   ['`awk \'$2 >= 6 {print $1}\'`', 'Nell\'`END` dividi la somma per il numero di righe.'], start=SCRIVI),
 L('03-sort-colonne', 'Ordinare per colonna',
   """`sort` può ordinare per una colonna precisa:

```bash
sort -t',' -k2 -n          # per la colonna 2, come numeri (-t è il separatore)
sort -t',' -k2,2nr -k1,1   # colonna 2 decrescente, a parità colonna 1
```""",
   'printf \'Bob,5\\nAda,9\\nCid,7\\n\' | sort -t\',\' -k2 -nr',
   'Scrivi `classifica` che legge righe `nome,punti` e stampa solo i nomi, per punti decrescenti e, a parità, in ordine alfabetico.',
   'classifica() {\n  sort -t\',\' -k2,2nr -k1,1 | cut -d\',\' -f1\n}\n',
   'eq "classifica" "$(printf \'Bob,5\\nZoe,9\\nAda,9\\n\' | classifica)" "$(printf \'Ada\\nZoe\\nBob\')"',
   ['`sort -t\',\' -k2,2nr -k1,1`', 'Poi `cut -d\',\' -f1`.'], start=SCRIVI),
 L('04-find', 'Cercare file: find',
   """`find` cerca file anche dentro le sottocartelle:

```bash
find foto -name "*.jpg"           # tutti i .jpg dentro foto/
find . -type d                    # solo cartelle
find . -type f -name "*.txt"      # solo file .txt
```""",
   'mkdir -p giochi/vecchi\ntouch giochi/a.sav giochi/vecchi/b.sav\nfind giochi -name "*.sav" | sort',
   'Scrivi `trova_salvataggi` che riceve una cartella e stampa i percorsi di tutti i file `.sav` dentro (anche nelle sottocartelle), in ordine alfabetico.',
   'trova_salvataggi() {\n  find "$1" -type f -name "*.sav" | sort\n}\n',
   'rm -rf avventura\nmkdir -p avventura/capitolo1 avventura/capitolo2\ntouch avventura/inizio.sav avventura/capitolo1/drago.sav avventura/capitolo2/note.txt\neq "salvataggi" "$(trova_salvataggi avventura)" "$(printf \'avventura/capitolo1/drago.sav\\navventura/inizio.sav\')"',
   ['`find "$1" -type f -name "*.sav"`', 'Ordina con `sort`.'], start=SCRIVI),
 L('05-xargs', 'Da righe ad argomenti: xargs',
   """`xargs` prende le righe che riceve e le passa come **argomenti** a un comando:

```bash
find . -name "*.tmp" | xargs rm            # cancella i file trovati
echo "a b c" | xargs -n 1 echo "-"         # un argomento per volta
```""",
   'printf \'1\\n2\\n3\\n\' | xargs echo "numeri:"',
   'Scrivi `righe_totali` che riceve una cartella e stampa il numero totale di righe di tutti i file `.txt` che contiene (usa `find`, `xargs cat` e `wc -l`, e togli gli spazi).',
   'righe_totali() {\n  find "$1" -type f -name "*.txt" | xargs cat | wc -l | tr -d \' \'\n}\n',
   'rm -rf libri\nmkdir -p libri/saghe\nprintf \'a\\nb\\n\' > libri/uno.txt\nprintf \'c\\nd\\ne\\n\' > libri/saghe/due.txt\necho "x" > libri/note.md\neq "righe" "$(righe_totali libri)" "5"',
   ['`find "$1" -type f -name "*.txt" | xargs cat`', 'Poi `wc -l | tr -d \' \'`.'], start=SCRIVI),
 L('06-tutto', 'Mettere tutto insieme',
   """La forza di Bash è **combinare** piccoli strumenti. Un esempio: le 3 parole più usate in un testo:

```bash
tr ' ' '\\n' < testo.txt |   # una parola per riga
  tr 'A-Z' 'a-z' |          # tutto minuscolo
  grep -v '^$' |            # niente righe vuote
  sort | uniq -c |          # conta
  sort -k1,1nr -k2,2 |      # le più frequenti prima
  head -n 3
```""",
   'echo "il gatto e il cane e il topo" | tr \' \' \'\\n\' | sort | uniq -c | sort -k1,1nr -k2,2 | head -n 1',
   'Scrivi `parole_top` che legge un testo dall\'input e stampa le N parole più frequenti (N è il primo argomento), in minuscolo, una per riga, dalla più frequente (a parità, in ordine alfabetico).',
   'parole_top() {\n  tr \' \' \'\\n\' | tr \'A-Z\' \'a-z\' | grep -v \'^$\' | sort | uniq -c | sort -k1,1nr -k2,2 | head -n "$1" | awk \'{print $2}\'\n}\n',
   'eq "top 2" "$(echo "Il gatto e il cane e IL topo" | parole_top 2)" "$(printf \'il\\ne\')"\neq "top 1" "$(echo "a b b" | parole_top 1)" "b"',
   ['Segui l\'esempio passo per passo.', 'Alla fine `head -n "$1"` e `awk \'{print $2}\'`.'], start=SCRIVI),
], B('Boss: il Re della shell', 'L\'ultimo boss usa tutti gli strumenti.', [
   ('Scrivi `importa` che legge righe CSV `nome,classe,punti` dall\'input, salta l\'intestazione (la prima riga, con `tail -n +2`) e le righe vuote, e stampa le righe rimaste.', 'csv=$(printf \'nome,classe,punti\\nAda,maga,9\\n\\nBob,guerriero,5\\nCid,mago,7\\n\')\neq "importa" "$(importa <<< "$csv")" "$(printf \'Ada,maga,9\\nBob,guerriero,5\\nCid,mago,7\')"', ['`tail -n +2` parte dalla seconda riga.', '`grep -v \'^$\'` toglie le vuote.']),
   ('Aggiungi `punti_per_classe` che legge le righe importate e stampa, per ogni classe in ordine alfabetico, `classe totale`.', 'righe=$(printf \'Ada,maga,9\\nBob,guerriero,5\\nCid,maga,7\\n\')\neq "per classe" "$(punti_per_classe <<< "$righe")" "$(printf \'guerriero 5\\nmaga 16\')"', ['`awk -F\',\' \'{s[$2] += $3} END {for (c in s) print c, s[c]}\'`', 'Poi `sort`.']),
   ('Aggiungi `campione` che legge le righe importate e stampa `NOME (CLASSE) con PUNTI punti` per chi ha più punti.', 'righe=$(printf \'Ada,maga,9\\nBob,guerriero,5\\nCid,mago,12\\n\')\neq "campione" "$(campione <<< "$righe")" "Cid (mago) con 12 punti"', ['`sort -t\',\' -k3,3nr | head -n 1`', 'Poi `awk -F\',\' \'{print $1 " (" $2 ") con " $3 " punti"}\'`.']),
 ], 'importa() {\n  tail -n +2 | grep -v \'^$\'\n}\n\npunti_per_classe() {\n  awk -F\',\' \'{s[$2] += $3} END {for (c in s) print c, s[c]}\' | sort\n}\n\ncampione() {\n  sort -t\',\' -k3,3nr | head -n 1 | awk -F\',\' \'{print $1 " (" $2 ") con " $3 " punti"}\'\n}\n', SCRIVI))
