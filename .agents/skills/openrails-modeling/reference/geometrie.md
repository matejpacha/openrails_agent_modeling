## 4. Geometrii věnuj tomu, co je vidět při jízdě

- Modeluj siluetu, skutečné průjezdy a prvky, u kterých je při míjení vidět hloubka. Mříže a vzdálené konstrukce řeš texturou s průhledností, pokud z běžných úhlů nepůsobí ploše. Zkontroluj je z obou směrů jízdy.
- U jednoduché budovy nevytvářej totožné kopie jen kvůli počtu úrovní detailu (LOD).
- V dálce zachovej siluetu, průjezdy a návaznosti. Zjednodušení nesmí při změně LOD uzavřít otvor ani odstranit viditelnou střechu.

### Terén odděl tam, kde ho stavitel může nahradit terénem tratě

Běžné budovy a skupiny na rovině připrav bez terénu. U větší scény nebo budovy ve výrazném svahu připrav potřebný terén jako samostatně osaditelný díl se společnou výškovou referencí. Náspy odděl od mostů. Schodiště, podestu a bezprostřední svah spoj s opěrnou zdí, pokud musí přesně navazovat. V průmyslovém areálu modeluj jen nezbytné plochy. Parkoviště připoj k navazujícímu terénu nebo je vydej samostatně. U mimoúrovňových křížení zachovej výškové poměry. Koryto a břehy připrav bez vodní hladiny, pokud ji zajišťuje simulátor.

- Rozliš výšku skutečného terénu, herního terénu, temene kolejnice a podlah či ramp. Pro napojení na kolej má přednost výška temene v simulátoru. Z DMR 5G ji neodvozuj přímo, zejména na mostě. Uveď výšky vstupů, ramp a podest vůči pivotu.
- **Výchozí rezervy:** sokl prodluž pod terén o 0,3–0,8 m, základy pilířů o 1–3 m. Volný okraj terénu plynule zahni dolů do falcu hlubokého 0,5–1,5 m v přechodovém pásu širokém 2–5 m. Rozměry uprav podle místního profilu tak, aby se falc protnul s terénem simulátoru. Pokud profil neznáš, označ odhad a v řezu ukaž místo napojení.
- Mezi přesně navazujícími díly použij společnou hranu bez falcu. Ve všech LOD zachovej polohu a výšku obvodových vrcholů. Roviny pokryj minimem trojúhelníků. Síť zahušťuj u změn sklonu, oblouků a napojení. Při zjednodušení zachovej koruny náspů, zářezy a výrazné zlomy.
- Vyhledej původní textury terénu tratě, případně si je vyžádej přes dostupný lokální runner. Zachovej měřítko, opakování a barevnost včetně zimní varianty. Na zpevněné plochy použij ortofoto očištěné od vozidel, budov, korun stromů a rušivých stínů. Vegetaci mimo upravované plochy ponech v původní textuře tratě.
- Z výšky očí strojvedoucího i šikmo zkontroluj mezery pod sokly, odkryté hrany, blikání překrývajících se ploch a průnik terénu do kolejí či vrat.

### Rozpočet vol podle četnosti objektu a pohledu z kabiny

**Schválené orientační cíle pro nejbližší LOD** počítej v trojúhelnících po exportu. Nejde o technické limity Open Rails. Jednodušší model nedoplňuj jen kvůli dosažení spodní hranice. Při překročení horní hranice uveď, který detail je z trati vidět a proč stojí za vyšší nároky.

- Drobný opakovaný objekt: 20–200; jeden segment plotu nebo zábradlí: 20–150.
- Jednoduchá budova: 100–500; běžný obytný dům: 300–1 000; stavědlo: 500–2 000.
- Staniční budova: 1 000–4 000; remíza s interiérem: 2 000–6 000.
- Jednoduchý most: 300–1 500; velký viadukt: 1 500–5 000.
- Průmyslová technologie: 2 000–8 000; rozsáhlý blok budov: 3 000–12 000.

**Výchozí vzdálenosti LOD k ověření v trati** jsou uvedené v pořadí blízký / střední / vzdálený detail:

- Drobné vybavení: 100 / 300 / 500 m; ploty a zábradlí: 200 / 500 / 1 000 m.
- Běžné budovy: 300 / 800 / 2 000 m; významné budovy, mosty a viadukty: 500 / 1 000 / 2 000 m.
- Dominanty, komíny a sila: 500 / 1 500 / 3 000 m; jednoduché bloky se dvěma úrovněmi: 500 / 2 000 m.

U tří úrovní míř ve středním detailu na 30–50 % a ve vzdáleném na 10–25 % trojúhelníků nejbližší úrovně. Uvedené vzdálenosti jsou hodnoty pro export. Skutečný přechod ovlivňuje i poloměr ohraničující koule a nastavení detailu v simulátoru. Při zkušební jízdě zaznamenej nastavení LOD a zkontroluj přechody v obou směrech. Režim vynucující jediný detail k této kontrole nestačí.

**Výchozí rozlišení čtvercových textur** podle délky strany: drobný objekt 256 px, opakovaný materiál 512 px, běžná budova 1 024 px, významná budova nebo technologie 2 048 px. U rozsáhlé fototextury použij 4 096 px jen po ověření kompatibility. Největší podíl detailu věnuj straně ke koleji. Nízké rozlišení fotografie nenahrazuj pouhým zvětšením. Sdílej materiály a textury, slučuj je do atlasů, pokud tím snížíš počet vykreslovacích skupin. Vytvoř mipmapy. Alfa kanál použij pro potřebnou průhlednost nebo úsporu geometrie.

### U rozsáhlých modelů navrhni co nejméně ručně osazovaných bloků, které ještě umožní účelné přepínání LOD

1. Projdi příjezd, průjezd a odjezd v obou směrech. Do jednoho bloku spoj blízké objekty, které se z koleje obvykle zobrazují ve stejném detailu. Drobné pevné vybavení připoj k příslušné budově nebo technologii.
2. Blok rozděl tam, kde vlak míjí jednu část zblízka, zatímco druhá může zůstat zjednodušená. Samostatně ponech také objekty, které musí stavitel nezávisle posunout, natočit nebo výškově přizpůsobit. Pokud rozdělení nepomůže ani LOD, ani osazení, díly spoj.
3. Na očíslované mapě barevně vyznač bloky, samostatné objekty a pivoty. Uveď počet ručních vložení proti osazování po jednotlivých objektech a vysvětli, které části mohou přepínat detail nezávisle. Doporuč jednu variantu. Například u Kronospanu se 95 objektů osazuje jako 6 bloků a 23 jednotlivých modelů, tedy 29 vložení. Tento poměr není norma.
4. U každého bloku ověř přechody LOD z pohledu nejbližší koleje, zejména u obou konců dlouhých hal. Zkontroluj, že na hranici bloků nezmizí část navazující konstrukce. Pokud nelze provést zkušební jízdu, označ přínos pro výkon jako odhad.
