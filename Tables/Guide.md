# Kako ohraniti drevo urejeno

Šest tabel CSV je v zapisu UTF-8. Ohrani vrstni red stolpcev. Polja z vejicami, narekovaji ali prelomi vrstic daj v narekovaje. Vsaka vrstica ima stalno oznako: velika črka in številka. Drevo se začne s prvo osebo, ki ni lead, zato je lastnik P001. Prikaže njegove brate in sestre, prednike ter njihove brate in sestre, materino stran navzgor in očetovo navzdol. Potomcev ne kaže. Če ima lastnik otroke, naj bo P001 eden od njih. Neznana polja pusti prazna. Izmišljenih oseb za manjkajoče starše ne dodajaj.

## Stopnje zanesljivosti

- **supported** (potrjeno): zapis povezuje prave ljudi. Pojasni, zakaj. Slika in kazalo istega vpisa štejeta kot en vir.
- **family** (po pripovedovanju): pove lastnik ali znan sorodnik.
- **lead** (možno): morebitno ujemanje ali sporna trditev. V drevesu je črtkano in v zavihku Sledi. Če je oseba lead, morajo biti lead tudi njene povezave in dogodki.
- Če se stopnja spremeni, v opombi zapiši razlog. Rodovnik s spleta ni dokaz.

## Tabele

1. **Sources.csv** (S001): naslov, vrsta, navedba in mesto v viru so obvezni. url je javna povezava, file pa relativna pot do krajevne datoteke. V notes napiši, kaj vir dokaže in česa ne.
2. **People.csv** (P001): name je prikazano ime, aliases druga imena in dekliški priimek (»rojena X«, pri negotovem »morda rojena X«), ločena s podpičjem. privacy je living, deceased ali unknown. Dodatni stolpci:
   - sex: m ali f, določa barvo okenca
   - occupation: poklic
   - home: glavni kraj bivanja, z (?) če je sklepan
   - place_ids: oznake iz Places.csv, od prvega do zadnjega kraja, ločene z |
   - highlight: zakaj je oseba zanimiva. Besedilo nariše zlat okvir in zvezdico
3. **Relationships.csv** (R001): ena vrstica na povezavo. Pri parent je from_id starš in to_id otrok. spouse je zakonec. Starševstva ne sklepaj iz poroke. Druge vrste: biological_parent, adoptive_parent, step_parent, partner, former_spouse, sibling, half_sibling. V drevesu sta narisana prva dva vpisana starša.
4. **Events.csv** (E001): person_ids so udeleženci. Naslov, ki se začne z Rojstvo, Krst ali Smrt, določa letnice v okencu. Pri rojstvu navedi otroka in po želji starše, pri smrti samo umrlega. Naslov Poroka ali Pogreb je običajen dogodek, vse drugo se pokaže med zanimivimi dogodki. Če je leto rojstva samo približno, v opombe osebe napiši »rojen okoli 1840«. date_text je datum, kot je znan, sort_year pa celo leto za razvrščanje.
5. **Questions.csv** (Q001): status je open, blocked ali resolved. Odprto vprašanje potrebuje next_search, rešeno pa razlago v notes.
6. **Places.csv** (L001): ime, zemljepisna širina in dolžina. V notes zapiši, če je lega približna.

Več oznak v enem polju loči z navpičnico, na primer S001|S002.

## Gradnja

V mapi projekta poženi `py -3 Tools/build.py`. Če preverjanje javi napako, popravi navedene vrstice in poženi znova. Nato odpri Results/Family tree.html. Te datoteke in mape ne pošiljaj naprej, ker vsebujeta podatke o živih ljudeh. Kako so videti izpolnjene tabele, kaže izmišljena družina v mapi Primer.
