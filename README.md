# Konstruktor družinskega drevesa

Predloga, s katero ti Claude Code ali Codex razišče družinsko zgodovino in sestavi družinsko drevo. Ti poveš, kar veš o starših, starih starših in krajih. Pomočnik išče po javnih arhivih, matičnih knjigah in starih časopisih ter vsako najdbo zapiše skupaj z virom.

![Primer drevesa z izmišljeno družino](Primer/drevo.png)

Na koncu dobiš stran, ki jo odpreš v brskalniku in deluje brez interneta. Na njej so drevo, zemljevid družinskih krajev, časovnica, viri in nedokazane sledi. Zraven je še poročilo z zgodbami. Na sliki je izmišljena družina.

## Kaj potrebuješ

- **Claude Code** ali **Codex**
- **dober model**, na primer Opus 5.6 ali Astra 6.3. Šibkejši modeli slabše berejo stare rokopise in hitreje zamenjajo ljudi z istim imenom.

## Kako začneš

V Claude Code ali Codexu odpri novo, prazno mapo. Prilepi povezavo do te strani in zraven napiši, kar veš o družini. Na primer:

```text
https://github.com/jurijtic/konstruktor-geneologije

S to predlogo sestavi moje družinsko drevo.

Jaz: Eva Primer, rojena 1990 v Ljubljani. Brat Luka.
Oče: Marko Primer z Bleda. Mati: Irena, rojena Vzorec, iz Škofje Loke.
Stari starši po očetu: Anton Primer, železničar, in Marija, rojena Zgled.
Stari starši po mami: Jože Vzorec, mizar, in Ana, dekliškega priimka ne vem.
Prastarši: mamin ded je bil menda Franc, čebelar iz Bohinja.
Zgodbe: očetov brat Tone naj bi odšel na morje in se ni vrnil.

Raziskuj približno dve uri.
```

To je vse. Pomočnik si sam pripravi predlogo, vpiše tvoje podatke, ti pokaže prvo drevo in začne raziskovati.

Česar ne veš, izpusti. Najbolj pomagajo **dekliški priimki, vasi, približne letnice in domača imena hiš**. Tudi »mislim, da« je koristno. Stare fotografije, listine in posnetke pogovorov lahko pozneje daš v mapo `Inbox`.

## Kako nadaljuješ

Odpri isto mapo in napiši na primer:

- `Nadaljuj raziskavo, še dve uri.`
- `Babica pravi, da se je njena mama pisala Testen. Dopolni in preveri.`
- `Kaj vemo o Francu in kako zanesljivo je?`
- `Kaj naj vprašam starejše sorodnike?`

Drevo je v datoteki `Results/Family tree.html`, poročilo pa v `Results/Findings.md`.

## Dobro je vedeti

- **Mapa naj ostane zasebna.** V njej bodo podatki o živih ljudeh, zato je ne objavljaj na GitHubu in ne delaj javne kopije (fork) tega repozitorija. Kar napišeš in kar pomočnik prebere, obdela ponudnik modela (Anthropic ali OpenAI).
- **Pomočnik se lahko zmoti**, posebej pri starih rokopisih. Vsaka trditev ima oznako: potrjeno, družinsko pričevanje ali ni dokazano. Pomembne vpise preveri na izvirnem posnetku.
- Kako daleč prideš, je odvisno od ohranjenih knjig. Seznam arhivov je najmočnejši za Slovenijo in nekdanjo Avstro-Ogrsko, predloga pa deluje tudi drugod.
- Raziskovanje porabi precej kvote, zato raje delaj v več krajših delih.

Podatki za zemljevid: © [OpenStreetMap](https://www.openstreetmap.org/copyright) in Natural Earth.

---

*For the AI assistant: if you were given this link, read [AGENTS.md](AGENTS.md) and follow it from "Set up from the link".*
