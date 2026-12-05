---
title: "AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders"
type: "raw-source"
url: "https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/"
author: "AI Founders"
publication: "AI Founders"
published: "2026-07-02"
archived: "2026-12-05T00:01:57Z"
created: "2026-12-05T00:01:57Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** AI Founders  
> **Title:** AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders  
> **Published in:** AI Founders  
> **Date:** 2026-07-02  
> **Original:** <https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|Source note]]
Themes: [[Agent design patterns]], [[Retrieval and agentic data science]]
Why it was archived: Question 3: how do you detect when traffic shift has rotted a pre-set escalation band, and what triggers a re-derivation of the cutoff?

## Archived text

Jeden tým snížil náklady na AI inferenci o více než polovinu — stačil jim klasifikátor, který dotazy předem rozděloval mezi levný a špičkový model. O tři měsíce později začala spokojenost zákazníků klesat a nikdo netušil proč: klasifikátor totiž už od druhého týdne tiše chyboval v routování, protože v produkci došlo k driftu dat oproti trénovací sadě. Řešení, na kterém se teď shoduje celý obor, klasifikátor neopravuje — nahrazuje předtřídění eskalací v případě nízké jistoty modelu.

Klasifikátor fungoval. Dokud tiše nepřestal.

Jeden tým srazil účet za AI inferenci o víc než polovinu. Mechanismus byl jednoduchý: před každý požadavek postavili klasifikátor, který snadné dotazy posílal levnému modelu a těžké špičkovému modelu. Úspora se na faktuře projevila okamžitě.

O tři měsíce později začala spokojenost zákazníků klesat. Nikdo nevěděl proč. Nic nespadlo, nespustil se žádný alert.

Příčinu popsal post-mortem na serveru Towards Data Science: byl to samotný klasifikátor. Od zhruba druhého týdne tiše špatně směroval rostoucí podíl dotazů — ne proto, že by se rozbil, ale protože provoz, který vyhodnocoval, se vzdálil od dat, na kterých byl trénovaný.

Přibyly nové produkty i nové skupiny zákazníků. Objevily se nové způsoby selhání, které klasifikátor v trénovacích datech nikdy neviděl. Dál třídil se stoprocentní jistotou — jenom čím dál častěji chybně — a žádný dashboard to nezachycoval. Tým měřil náklady, ale přesnost routování nesledoval nikdo.

V tom je past předtřídícího klasifikátoru: neselže naráz, ale postupně degraduje. Pád spustí alert, ale tichý drift se odhalí až po třech měsících na grafu spokojenosti zákazníků, který nikdo nespojí s rozhodnutím o routování udělaným výš v řetězci.

Předtřídění selhává potichu. Eskalace selhává nahlas.

Strukturální vada není v přesnosti klasifikátoru, ale v tom, kdy padne rozhodnutí.

Předtřídící klasifikátor se rozhoduje naslepo. Přečte dotaz, odhadne, který model ho zvládne, a dál se k němu nevrací — nemá jak ověřit, jestli odhadl správně. Drift se tak může vplížit na celé měsíce, protože v pipeline není nic, co by si ho všimlo.

Eskalace založená na jistotě (confidence-based escalation) přesouvá toto rozhodnutí až za vygenerování odpovědi. Levný model se o dotaz nejdřív skutečně pokusí. Teprve pak rozhodne skóre jistoty — logprob margin (o kolik pravděpodobnější byla zvolená odpověď modelu oproti druhé nejlepší), hybridní skóre nebo krok sebeověření —, jestli odpověď projde, nebo dotaz eskaluje na silnější model.

Tato jediná změna udělá z driftu viditelnou věc. Neznámý dotaz se neoznačí jako „snadný“ a neodejde s chybou; jistota levného modelu se při kontaktu s ním zhroutí a požadavek automaticky eskaluje. Cena tohoto konkrétního volání sice stoupne, ale chybovost nikoliv.

Je to stejný argument pro nezávislost komponent, který se v produkční infrastruktuře objevuje všude: nenechte komponentu rozhodovat o něčem, co neumí ověřit. Ať si systém zkontroluje vlastní práci dřív, než se odpověď dostane k uživateli.

Tohle už není fix jednoho blogera. Je to standardní politika routeru.

Projekt vLLM Semantic Router tento vzorec zformalizoval 5. června vydáním verze v0.3 „Themis“. V jeho taxonomii se tento vzorec jmenuje smyčka Confidence: zkusí se levnější kandidát, ohodnotí se a na dalšího kandidáta dotaz eskaluje jen v případě, že skóre nedosáhne nastaveného prahu. Prahy, chování při selhání i podmínky zastavení jsou v tomto případě nastaveny jako laditelná politika routeru, nejsou tedy schované v interním skriptu jednoho týmu.

V tom je rozdíl mezi ad-hoc opravou a zavedeným vzorcem. Post-mortem je záznamem jednoho týmu, ale udržovaný open-source router, který stejný mechanismus vydává jako plnohodnotnou zdokumentovanou funkci, znamená, že na stejnou zeď narazily i jiné týmy a nezávisle na sobě došly ke stejnému řešení.

Debata však stále běží. Ze stejného projektu vyšel navazující příspěvek o routerech, které dotaz rozvětví na více volání modelů a samy posuzují vlastní neshodu — ve stejném týdnu to vyvolalo živou diskuzi na Hacker News. Inženýři se přou, kolik složitosti v orchestraci se vyplatí schovat za jednu odpověď API.

V sázce je přitom víc než jen faktura jednoho týmu. Anualizovaný obrat Anthropicu dosáhl v květnu 2026 zhruba 47 mld. \$, oproti asi 10 mld. \$ za celý loňský rok. OpenAI dosáhla anualizovaného obratu kolem 25 mld. \$, oproti 13,1 mld. \$ v roce 2025. Obě čísla počítají s tím, že zákazníci budou dál posílat drahý, nediferencovaný provoz na špičkové modely. Správně nastavený routing je přesně to, co tento předpoklad boří: na drahou vrstvu pošle jen tu část zátěže, která je opravdu náročná.

„Současné tempo růstu Anthropicu a OpenAI je nejrychlejší, jaké kdy bude — a stejně tak roste obava, že někteří jejich největší firemní zákazníci začnou omezovat útratu za tokeny, která se jim vymkla z rukou.“

— analytik firmy D.A. Davidson pro CNBC

Stejný tlak zachytil AIF i v podobě stropů pro výdaje na tokeny, na které narazily firmy jako Walmart a Uber ještě před třetím čtvrtletím — jde o stejný mechanismus, který za těmito titulky stojí, ne o samostatný příběh.

Skutečná výhra? Nezávislost routeru.

Pro ty, kteří tento stack udržují, není největším lákadlem konkrétní mechanismus eskalace, ale to, co se tím od sebe oddělí.

Klasifikátor je natrénovaný na konkrétní sestavu modelů — na levnou vrstvu a špičkovou vrstvu, přičemž je kalibrovaný na jejich vzájemnou obtížnost. Pokud vyměníte jeden z modelů, kalibrace klasifikátoru zestárne úplně stejně jako při driftu provozu: potichu a bez jediného signálu, že k tomu došlo.

Eskalaci založenou na jistotě nezajímá, který model odpověď vytvořil. Každý model v sestavě generuje vlastní signál jistoty pro každý požadavek. Vyměňte levnou vrstvu, vyměňte špičkovou vrstvu nebo přidejte třetí úroveň — eskalační politika bude fungovat dál, protože nebyla nikdy vázaná na konkrétní otisk daného modelu.

To je ta skutečná zkratka, která se vyplatí u stacku, kde se sestava špičkových modelů obměňuje ve dvoutýdenním cyklu. Router vázaný na trénovací data jednoho klasifikátoru je přítěží ve chvíli, kdy se sestava změní — a to se děje často. Router vázaný na práh jistoty představuje politiku — něco, co ladíte, nikoliv něco, co musíte přetrénovávat od nuly pokaždé, když dodavatel vydá aktualizaci.

Mějte režim selhání pod kontrolou, místo abyste ho schovávali za klasifikátor, který vám neřekne, kdy se plete. Router, který selhává nahlas — tedy eskalací —, je jediný typ, který lze v ostrém provozu skutečně spolehlivě uřídit.

Zdroje

- We Built a Routing Layer to Cut Our AI Costs. It Broke the Product. — Původní post-mortem popisující, jak klasifikátorem řízený router pro optimalizaci nákladů tiše degradoval, jakmile se produkční provoz vzdálil od trénovacích dat. — towardsdatascience.com
- vLLM Semantic Router v0.3 „Themis“ release notes — Formalizuje eskalaci založenou na jistotě jako pojmenovanou a laditelnou politiku routeru pro produkční nasazení LLM. — vllm.ai
- Model routing is a fix for AI overspending. That’s a problem for OpenAI and Anthropic. — Reportáž o tom, jak levnější, ale dostatečně přesný routing ohrožuje příjmové předpoklady předních AI laboratoří. — cnbc.com
- Micro-Agent: Beat Frontier Models with Collaboration inside Model API — Navazující příspěvek vLLM o spolupráci více modelů řízené routerem a o debatě, kterou toto téma vyvolalo na Hacker News. — vllm.ai
