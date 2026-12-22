## 6. Předání vyžaduje kontrolu exportu

Opakovatelné technické kontroly prováděj skriptem nad rozbaleným vydáním. U každé kontroly rozliš výsledek „prošlo“, „závada“ a „neověřeno“. Co nelze rozhodnout z dat, posuď vizuálně nebo předej staviteli jako konkrétní bod ke zkoušce.

- [ ] Otevři výsledný `.blend` z rozbaleného balíčku. Ověř dostupnost textur bez původních lokálních cest. Rekonstrukci z `.s` označ odděleně od původního zdroje.
- [ ] V exportovaných `.s` a `.sd` zkontroluj pivot, osy, rozměry, ohraničení, orientaci ploch, neplatné trojúhelníky, LOD a odkazy na textury. Porovnej geometrii variant ACE a DDS.
- [ ] Prověř neplatné souřadnice, překryvy ploch, normály, deformace UV a přesahy mezi částmi atlasu. U textur ověř čitelnost, rozlišení, mipmapy, průhlednost a dostupnost variant požadovaných nastavením `.sd`. Každý formát kontroluj samostatně bez souborů druhého formátu. U kombinace sněhu a noci ověř, že cílová verze načte zasněženou noční texturu. V Open Rails CZ/SK při použití složky `Snow` kontroluj `TEXTURES/Snow/Night` se stejným názvem souboru. Náhradní načtení z `TEXTURES/Night` může zakrýt chybějící zimní noc.
- [ ] U objektů na koleji nebo v její blízkosti ověř boční i výškový odstup od osy a temene kolejnice, vybočení vozidel v oblouku, místo pro trakční vedení a návaznost obou konců. Prověř rampy, nástupiště, schody a zábradlí. Máš-li podklady pro průjezdný profil dané tratě, vytvoř v Blenderu pomocný profil a vyluč ho z exportu. Bez podkladů neoznačuj průjezdnost za ověřenou.
- [ ] U významných objektů s fotografickou předlohou předlož vedle sebe zdrojovou fotografii, výslednou texturu a render ze srovnatelného úhlu, pokud to dovolují podmínky použití podle části 11. Jinak uveď odkaz na zdroj v evidenci podkladů. Označ rekonstruované části.
- [ ] Prohlédni model z výšky kabiny v obou směrech, šikmo a kolmo shora, zblízka i z dálky. U jednoduchých objektů může jeden pohled pokrýt více kontrol. U osvětlených budov předlož společný náhled dne, noci, sněhu a zimní noci ze stejné polohy kamery. U ostatních objektů porovnej všechny dodané varianty. Rozliš render z Blenderu od ověření přímo v Open Rails. Uveď, co zbývá vyzkoušet v trati.
- [ ] Odděl ACE, DDS a Blender. Přidej pokyny k instalaci, záznamy REF pro nové objekty, zdroje podkladů a seznam souborů k výměně. U sestav přilož mapu s legendou a tabulku pivotů ve stejné verzi. Označ vzájemně výlučné alternativy a ověř rozbalení archivu.

### Při kontrole povrchů podle části 5 hledej tyto závady

- [ ] U každé fasády kategorie A porovnej kolmé zobrazení stěny a nejbližší pohled z obou směrů jízdy. Prověř svislice rámů, společné parapety, ostrost vrat a švy mezi snímky. Přirozenou perspektivu z kabiny neposuzuj jako chybu UV.
- [ ] Na náspu a mostovce dočasně zobraz čtvercovou mřížku místo materiálu. V půdorysu změř opakování v obou osách a ověř pravé úhly i přes diagonálu šikmého pole. Vrať finální textury a z kabiny ověř oba konce, drobné opakující se čtverečky trávy, šikmé pruhy štěrku a skoky vzoru při přepnutí LOD. Pomocnou mřížku neexportuj.
- [ ] Střechy hal zkontroluj kolmo shora a šikmo přes celou délku řad. Ověř návaznost krytiny, osy světlíků a polohu panelů i na sněhu. Při opravě sdílené textury zkontroluj všechny modely, které používají změněný výřez.

### Výkon posuzuj podle toho, co je vidět současně z kabiny

U významnějšího modelu při předání uveď počet osazovaných objektů, materiálů, počet a rozlišení textur a odhad jejich paměťové náročnosti. U nového modelu vyber podobný schválený objekt se srovnatelnou vzdáleností od koleje a četností výskytu. U úpravy porovnej také předchozí verzi.

- Pro každý LOD uveď počet trojúhelníků, počet skupin trojúhelníků v exportu a velikost použitých textur. Sdílené textury započítej do paměťového odhadu pouze jednou pro danou variantu. Počet skupin v souboru odliš od skutečných vykreslovacích volání ve hře.
- Další optimalizaci proveď, pokud vzdálenější LOD zachovává neviditelné detaily, opakovaný díl neúměrně zatěžuje scénu nebo vyšší nároky proti srovnatelnému modelu nepřinášejí viditelný rozdíl. Zachovej siluetu, průjezdy a návaznosti.
- Porovnej stejný průjezd se stejnou kamerou, nastavením a provozem. Bez měření v Open Rails uváděj jen změnu náročnosti exportu a odhad dopadu. Pevné limity podle typu objektu stanov až podle měření na cílové trati.

## 7. Nové vydání musí jít nainstalovat i bez starších záplat

Při každém vydání připrav úplnou aktuální sadu dotčeného modelu nebo bloku. Pokud máš předchozí vydání a změnila se jen část souborů, přilož také rozdílový balíček, pokud tím staviteli ušetříš podstatnou část stahování.

### Udržuj stálé názvy a odděl varianty

- Nové modely pojmenuj podle vzoru `LOKALITA_Objekt_Upresneni`, například `JIH_Plot_05.s`. Použij jednoznačný prefix, konzistentní číslování a názvy bez mezer a diakritiky. U textur ověř kolize názvů i bez rozlišení velikosti písmen.
- Číslo vydání uveď v názvu archivu a návodu. U náhrady zachovej názvy souborů v trati. Variantám, které mají fungovat vedle sebe, dej odlišné názvy. Vzájemně výlučné alternativy viditelně označ.
- Porovnej obsah souborů pro každý formát zvlášť. U sdílené textury ověř všechny modely, které ji používají. Má-li se změnit jediný objekt, vytvoř pro něj vlastní texturu a přibal upravený `.s`.
- U aktualizace uveď výchozí a cílovou verzi, variantu, formát, seznam souborů a dopad na osazení. Pokud je nutné něco odebrat nebo změnit v REF či WORLD, popiš postup samostatně. Při neznámé výchozí verzi nabídni úplnou sadu.
- Na kopii předchozí verze ověř, že po aplikaci aktualizace odpovídají modely, textury a jejich odkazy úplnému vydání. U úpravy bez změny osazení ověř shodu pivotu, orientace a měřítka.

### Uchovej editovatelný zdroj a postup generování

- Větve `ACE` a `DDS` vybav vlastními složkami `SHAPES` a `TEXTURES` včetně potřebných sezónních podsložek a záznamů REF pro nové objekty. Do `Dokumentace` ulož návod, přehled změn a u sestav také mapu PDF a tabulku CSV. Kontrolní obrázky ulož do `Nahledy`.
- Ve větvi `Blender` zachovej editovatelnou geometrii před finálním exportem, pojmenované objekty a materiály, kolekce podle objektů a LOD a zdrojové PNG s relativními cestami. Výchozí verze je Blender 4.4, pokud zadání neurčí jinou.
- Ulož použité generovací skripty spolu s verzí modelu. Připoj pořadí spuštění, potřebné verze nástrojů a seznam vstupů. U podkladů, které nelze přibalit, popiš, kam je pro opakované generování doplnit.
- V předávacím protokolu shrň změny, nahrazovanou verzi, případné úpravy osazení, dostupné textury, odhadnuté části, provedené kontroly a zbývající zkoušky v trati.

## 8. Stav ověření uváděj pro konkrétní verzi, variantu a formát

Rozliš tři stavy podle toho, co se skutečně podařilo ověřit. Je-li k dispozici lokální runner se simulátorem, můžeš zkoušku provést na kopii tratě. Bez souhlasu stavitele neměň jeho pracovní trať.

- **Pracovní náhled:** slouží ke kontrole podoby nebo k diagnostice. Pokud chybí potřebná textura, export má vadnou geometrii nebo je známá kolize s kolejí, popiš závadu a nepředávej postiženou variantu jako připravenou k osazení.
- **Připraveno k osazení:** všechny kontroly z části 6, které se na daný objekt vztahují a lze je provést ze zdrojů, exportu a rozbaleného balíčku, prošly. Není známá blokující závada. Chybějící povinný soubor ani neprovedenou kontrolu exportu nelze omluvit nedostupností simulátoru. Zkoušky vyžadující cílovou trať nebo simulátor mohou zbývat. Uveď je jako „neověřeno“ s konkrétním postupem pro stavitele.
- **Ověřeno v trati:** uveď trať, verzi Open Rails, vyzkoušený formát, variantu a rozsah jízdy. Zkontroluj napojení, průjezdy, přepínání LOD a relevantní světelné a sněhové podmínky. Zaznamenej, zda kontrolu provedl agent, nebo ji potvrdil stavitel. Výsledek jedné varianty nepřenášej automaticky na ostatní.

Při hlášení chyby ze hry nejprve rozliš závadu modelu, osazení a vykreslování. Snímek dokládá projev, příčinu ověř porovnáním za stejných podmínek. Po opravě zopakuj zkoušku, která chybu odhalila, a zkontroluj další objekty využívající změněné soubory. U změny bez vlivu na geometrii není nutné znovu osazovat celou scénu.
