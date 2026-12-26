# Konstruktor družinskega drevesa

Predloga, s katero ti Claude razišče družinsko zgodovino in sestavi družinsko drevo. Ti poveš, kar veš o starših, starih starših in krajih. Claude išče po javnih arhivih, matičnih knjigah in starih časopisih ter vsako najdbo zapiše skupaj z virom.

![Primer drevesa z izmišljeno družino](Primer/drevo.png)

Na koncu dobiš stran, ki jo odpreš v brskalniku in deluje brez interneta. Na njej so drevo, zemljevid družinskih krajev, časovnica, viri in nedokazane sledi. Zraven je še poročilo z zgodbami. Na sliki je izmišljena družina.

## Kaj potrebuješ

- [Claude Code](https://claude.com/claude-code), v namizni aplikaciji (zavihek Code) ali v terminalu
- [Python](https://www.python.org/downloads/) 3.9 ali novejši

## Kako začneš

1. Na tej strani klikni **Code → Download ZIP** in datoteko razširi v novo mapo.
2. Mapo odpri v Claude Code.
3. Prilepi spodnje besedilo in ga popravi po svoje. Česar ne veš, izpusti.

```text
Po navodilih v AGENTS.md sestavi moje družinsko drevo.

Jaz: Eva Primer, rojena 1990 v Ljubljani. Brat Luka.
Oče: Marko Primer z Bleda. Mati: Irena, rojena Vzorec, iz Škofje Loke.
Stari starši po očetu: Anton Primer, železničar, in Marija, rojena Zgled.
Stari starši po mami: Jože Vzorec, mizar, in Ana, dekliškega priimka ne vem.
Prastarši: mamin ded je bil menda Franc, čebelar iz Bohinja.
Zgodbe: očetov brat Tone naj bi odšel na morje in se ni vrnil.

Najprej vpiši te podatke in mi pokaži drevo.
Potem raziskuj približno dve uri in mi povej, kaj si našel.
```

Najbolj pomagajo **dekliški priimki, vasi, približne letnice in domača imena hiš**. Tudi »mislim, da« je koristno. Stare fotografije, listine in posnetke pogovorov lahko daš v mapo `Inbox`.

## Kako nadaljuješ

Odpri isto mapo in napiši na primer:

- `Nadaljuj raziskavo, še dve uri.`
- `Babica pravi, da se je njena mama pisala Testen. Dopolni in preveri.`
- `Kaj vemo o Francu in kako zanesljivo je?`
- `Kaj naj vprašam starejše sorodnike?`

Drevo je v datoteki `Results/Family tree.html`, poročilo pa v `Results/Findings.md`.

## Dobro je vedeti

- **Mapa naj ostane zasebna.** V njej bodo podatki o živih ljudeh, zato je ne objavljaj na GitHubu in ne delaj javne kopije (fork) tega repozitorija. Kar napišeš Claudu in kar Claude prebere, obdela Anthropic.
- **Claude se lahko zmoti**, posebej pri starih rokopisih. Vsaka trditev ima oznako: potrjeno, družinsko pričevanje ali ni dokazano. Pomembne vpise preveri na izvirnem posnetku.
- Kako daleč prideš, je odvisno od ohranjenih knjig. Seznam arhivov v predlogi je najmočnejši za Slovenijo in nekdanjo Avstro-Ogrsko, deluje pa tudi drugod.
- Raziskovanje porabi precej Claudove kvote, zato raje delaj v več krajših delih.

Podatki za zemljevid: © [OpenStreetMap](https://www.openstreetmap.org/copyright) in Natural Earth.
