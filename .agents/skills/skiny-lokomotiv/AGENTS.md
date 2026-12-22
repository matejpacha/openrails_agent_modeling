# Společná pravidla tvorby skinů lokomotiv

## Nejdřív určete cílový stroj

- V označení `RRR.NNN-K` jsou `RRR` řada, `NNN` číslo kusu a `K` kontrolní číslice. Zachovejte úvodní nuly. Řadu určete podle zadání, nikoli podle složky zdrojového modelu nebo cesty ke společným INC.
- Před výběrem modelu přečtěte `Trainset/pravidla/RRR.md` pro cílovou řadu a případné společné pokyny, na které odkazuje. Pokud soubor chybí, použijte tato obecná pravidla, zadání a fotografie. Nepřebírejte výbavu ani výjimky jiné řady jen proto, že používáte její model.
- Při přidání řady zapište do `pravidla/RRR.md` jen ověřené zvláštnosti řady, vhodné vzory, technické vazby a výjimky konkrétních strojů. Odlište, co platí pro celou řadu a co pouze pro určitý kus, dopravce nebo období.
- Ve složce `Foto/RRR_NNN/` v kořeni repozitáře vyberte snímky zadaného stroje ze stejného období. Nekombinujte různé nátěry ani díly sousední lokomotivy ze společné fotografie.
- Přednost má výslovné zadání pro daný stroj. Pokud si snímky odporují nebo nelze rozhodnout o konstrukční variantě, uveďte číslo stroje, názvy snímků a konkrétní nejasnost. Zeptejte se, kterou podobu použít, a mezitím pokračujte další lokomotivou.

## Model vyberte podle konstrukce

- Porovnejte skříň, střechu, rám, pojezd, uložení skříně a výbavu obou čel. Podobný lak sám o sobě neurčuje vhodný model. Zkontrolujte i díly připojené přes `FreightAnim`.
- Na obou bočnicích ověřte rozsah prolisů včetně plechu mezi okny. Porovnejte různé úhly osvětlení a rozlište prolisy v geometrii od stínů v textuře. Kde je skutečný plech hladký, odstraňte z textury jen stíny a světlé hrany převzatých prolisů. Zachovejte spáry, patinu a skutečné prolisy jinde.

## Lak, označení a patina

- Není-li zadáno jinak, zachyťte poměrně nový lak s provozní patinou. Výrazné poškození přebírejte jen pro zadaný stav stroje.
- Posuďte ostrost, čistotu a barevný nádech fotografií podle známých bílých a šedých ploch. Porovnejte čistý lak v rozptýleném světle na více snímcích. Vynechte odlesky, stíny a přepaly. Zvlášť na střeše odlište základní barvu od sazí a nečistot.
- Standardní odstíny porovnejte s hotovými skiny stejného nátěru a období při shodném osvětlení. Pokud rozdíl ukazuje jen barevně zkreslený snímek, použijte osvědčený odstín. Zachovejte doložené odlišnosti.
- Ověřte nátěr rámu, podvozků, pluhů a dalších dílů jednotlivě podle fotografií. Nepřebírejte celý spodek ze vzoru bez kontroly.
- Na detailech zepředu, z boku a šikmo ověřte lemy čelních, bočních a dveřních oken, sloupky, zaoblení a zlomy nátěru. Odlište lak od těsnění a jeho stínu. Sledujte oba okraje pruhů přes rohy kabiny až na bočnice.
- Pro každé čelo a každou bočnici ověřte podobu a polohu loga a označení vůči oknům, dveřím a hranám nátěru. Logo vystřeďte mezi okny jen podle předlohy. Pro tabulky použijte čitelné výřezy z fotografií, srovnejte perspektivu, vyhlaďte písmo a ověřte číslo včetně kontrolní číslice.
- Zachovejte průhlednost oken a detaily stanoviště a interiéru odpovídajícího modelu. Při převodu do ACE ověřte alfa kanál.
- Slaďte samostatné díly s okolním lakem i patinou. U žaluzií porovnejte lišty a střední sloupek s plechem ve stejné výšce. Na příliš čisté rámy doplňte nepravidelné stopy po vodě a nečistoty u hran a úchytů. Zachovejte lamely a průběh pruhů. Prolisy z bočnice na rám žaluzií nepřenášejte.
- Pod žaluziemi navažte na odstín, kresbu a patinu sousedního plechu. Pokud tam pokračují prolisy, zachovejte jejich výšku, rozteč a kontrast. Pod spodní hranou žaluzií doplňte jemný stín a svislé stopy po stékání nečistot.

## Soubory varianty

- Původní model ponechte beze změny. Každý stroj uložte do vlastní složky podle dopravce a cílového označení. Pro ČD použijte `Trainset/cd_RRR.NNN/`. V názvu složky můžete vynechat pomlčku s kontrolní číslicí.
- Nové ENG a INC vytvářejte **bez diakritiky** v názvech i celém obsahu včetně komentářů, popisů a převzatých textů. V ENG použijte `CD` místo `ČD`. Toto omezení se netýká nápisů na texturách.
- V kořeni varianty a v `OpenRailsCZSK/` vytvořte vlastní ENG podle názvu složky. Zachovejte UTF-16 a konce řádků CRLF. V obou ENG sjednoťte `Wagon`, `Engine`, `Name`, `WagonShape` a případný `PassengerCabinFile`.
- Zachovejte společné `Include` odpovídající cílovému stroji. Kvůli skinu neměňte fyziku ani společné INC. Cesty odvoďte z funkčního vzoru, číslo složky společných souborů se nemusí shodovat s řadou.
- Pokud model používá `ORTSFreightAnims`, propojte příslušné díly varianty. Po přejmenování aktualizujte odkazy na ACE uvnitř souborů S. Textury s pevnými názvy přiložte pod původními názvy do složky varianty.
- Do README příslušného balíčku doplňte stroj v číselném pořadí. Uveďte nátěr, původ modelu, rámu a ladění podle okolních záznamů. Zachovejte autory předlohy.

## Kontrola před předáním

- [ ] Ověřte odkazy obou ENG na modely a INC a všech souborů S na ACE, včetně velikosti písmen a načtení textur. Varianta nesmí vyžadovat místní soubory jiné lokomotivy.
- [ ] Na sestaveném modelu včetně připojených dílů porovnejte s fotografiemi obě čela, obě bočnice, střechu a šikmý pohled na pojezd. Zkontrolujte výbavu, okna, prolisy, návaznost pruhů a polohu a čitelnost označení. Na protější straně nesmí být text ani logo zrcadlově obrácené.
- [ ] U modelů se žaluziemi zblízka ověřte, že na žádné bočnici nevystupuje čistý lem kolem lamel ani čistý obdélník pod nimi.
- [ ] Pokud je dostupný Open Rails CZ/SK, načtěte variantu v simulátoru. Jinak uveďte, co jste ověřili jen v náhledu nebo nad soubory.
