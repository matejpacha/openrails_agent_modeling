## 9. Ověřené poznatky přenášej do pravidel

Znalostní databáze slouží k řešení otevřených problémů a uchování užitečných výjimek. Jakmile lze poznatek použít obecně, dej přednost úpravě existujícího pravidla před dalším záznamem v databázi.

1. U nového případu zaznamenej projev, podmínky výskytu, dotčené verze, způsob zopakování, potvrzenou příčinu nebo hypotézu a výsledek opravy. Stejný problém doplň do stávajícího záznamu.
2. Proveď revizi při každém vydání metodiky a při uzavření modelovacího projektu. Zapiš datum poslední revize a výsledek. Ověřenou chybu s dopadem na další vydání řeš hned, bez čekání na revizi.
3. U každého poznatku rozhodni, zda jde o obecné pravidlo, automatickou kontrolu, výjimku vázanou na konkrétní verzi nebo údaj jediného projektu. Před zobecněním ověř, za jakých podmínek postup platí a kdy by byl chybný. Projektové údaje přesuň do dokumentace modelu.
4. Obecný postup zapracuj na jediné místo v pravidlech. Jestli lze chybu spolehlivě rozpoznat skriptem, doplň kontrolu a ověř ji na vadném i správném vzorku. Po začlenění odstraň duplicitní text z aktivní databáze. Původ a důkaz ponech v historii změn nebo u testu.
5. Sluč duplicity a vyřaď neplatné rady. U otevřených případů ponech konkrétní otázku k ověření. Neověřenou hypotézu nepovyšuj na pravidlo.

Příklad: „U Kronospanu posuň halu 53 o 19 m“ patří do projektu. „Před posunem podle obrázku ověř natočení snímku a rozliš světovou a místní osu“ už řeší část 2. Po ověření, že pravidlo případ pokrývá, není důvod uchovávat další obecný záznam.

## 10. Udržuj projekt srozumitelný i bez původního vlákna

Při založení projektu dohodni s uživatelem způsob ukládání podle části 12. U každého rozsáhlejšího projektu automaticky založ dokumentaci v dohodnutém umístění. Aktualizuj ji při schválení důležitého rozhodnutí, změně stavu modelu, vydání a předání práce. U jednoduchého objektu stačí oddíl v existujícím návodu.

- V kartě `PROJEKT.md` uveď název, prefix, simulátor, výslovně zadané období nebo „neurčeno“, referenční objekt, souřadnicovou soustavu, varianty a stav ověření. Odkazuj na zdroje, podklady, skripty a osazovací mapu. Zapiš další krok, otevřené otázky a chybějící vstupy.
- V registru `OBJEKTY.csv` přiřaď každému objektu trvalé ID. Uveď jeho popis, soubor a zařazení do bloku v každé variantě. Při přesunu do jiného bloku zachovej ID. Uvolněné číslo nepřiděluj jinému objektu. Rozliš ID jednotlivého objektu a označení osazovaného bloku. V registru vždy dohledáš, ke kterému řádku osazovací tabulky objekt patří.
- V `ROZHODNUTI.md` uchovej schválená rozhodnutí konkrétního projektu, zejména požadovanou podobu, referenční kolej, pivot, osy a výjimky. Místní rozhodnutí nezobecňuj na jiné tratě bez revize podle části 9.
- V `ZMENY.md` rozliš poslední vytvořenou, předanou, schválenou, skutečně osazenou a rozpracovanou verzi. Pokud se stav liší mezi objekty nebo variantami, uveď rozdíly u jejich ID. Nepotvrzené osazení označ jako neověřené.

Pracovní soubory rozděl do složek `Podklady`, `Zdrojove_modely`, `Textury`, `Skripty`, `Export`, `Kontroly` a `Vydani`. Nezaměňuj pracovní export za vydaný balíček.

Při převzetí načti aktuální pravidla, kartu a schválená rozhodnutí. Ověř výchozí verzi a variantu, dostupnost zdrojů, textur a skriptů i závislosti na dalších objektech. Při rozporu si vyžádej potvrzení před úpravou dotčené části. Pokračuj od posledního ověřeného kroku.

## 11. Uchovej i dosud nevyužité fotografie projektu

Do neveřejného pracovního archivu zařaď všechny uživatelem dodané fotografie související s projektem, včetně těch, které dosud žádný model nevyužívá, pokud to dovolují podmínky použití. Uchovej originály v plném rozlišení s původními názvy a dostupnými metadaty. Shodu obsahu ověř kontrolním součtem. Pro totožné soubory používej jeden společný originál s odkazy ze všech dotčených objektů. Shodný název sám o sobě není důvod soubory sloučit. Nezávislé zálohy zachovej.

- Ve složce `Podklady/Fotografie` odděl originály, výřezy a perspektivně vyrovnané snímky. Generované rekonstrukce ulož mezi pracovní textury a označ jejich původ. U dosud nevyužitých snímků ponech vazbu na projekt bez vymyšleného přiřazení k objektu.
- U map uchovej použitou geometrii a ID objektů OSM, výřezy ortofota a výškových dat včetně souřadnicové soustavy. Odděleně uchovej původní výkresy a modely, použité textury tratě nebo jejich umístění a referenční snímky ze simulátoru důležité pro opravy.
- V `Podklady/Zdroje.csv` přiřaď podkladu ID a zaznamenej původní název, původ, datum pořízení, pokud je známé, relativní cestu nebo odkaz, dotčené objekty, účel a podmínky použití. Rozliš podklad použitý přímo v textuře od předlohy pro odhad tvaru.
- Originály ponech beze změn. U upravené fasády zachovej vazbu na snímky, použité výřezy a ruční úpravy, které nelze zopakovat ze skriptu. U map uveď zdroj, rozsah, orientaci a datum dat, je-li známé.
- Před předáním ověř, zda jsou vstupy dostupné bez původního vlákna. Dočasný odkaz nepovažuj za archiv. Pokud nelze podklad uložit, uveď, jak jej znovu získat a co bez něj nelze obnovit.
- Instalační sada obsahuje herní soubory, osazovací podklady a stručný návod. Zdrojový balíček obsahuje editovatelné modely, PNG, skripty a dokumentaci. Originální fotografie a interní historii rozhodnutí ponech v pracovním archivu. Před sdílením ověř oprávnění k šíření podkladů i odvozených textur. Při nejasných právech označ omezení a podklad bez vyjasnění dál nešiř.

## 12. Úložiště zvol s uživatelem až při založení projektu

Metodika nepředepisuje poskytovatele, technologii ani počet úložišť. Při založení každého nového projektu se uživatele zeptej, kde chce uchovávat dokumentaci, zdrojová data, vydání a zálohy a kdo k nim má mít přístup. Pokud už volbu uvedl v zadání, použij ji. Nastavení jiného projektu nepřebírej automaticky.

- Dohodnuté řešení zaznamenej pouze v neveřejné konfiguraci daného projektu. V obecných pravidlech a sdílených šablonách používej jen neutrální označení a relativní cesty. Neuváděj tam jména osob ani organizací, názvy účtů, konkrétní adresy či místní cesty. Přístupové údaje uchovávej odděleně od dokumentace i konfigurace.
- Při pokračování v existujícím projektu ověř dostupnost zvoleného úložiště. Pokud chybí nebo není dostupné, oznam omezení. Bez souhlasu uživatele nezakládej náhradní úložiště ani do něj nepřenášej data.
- Cesty zapisuj vzhledem ke kořeni příslušného úložiště. Vydané verze nepřepisuj.
- Seznam souborů pro konkrétní vydání spoj s přesnou revizí skriptů. U každého souboru zaznamenej relativní cestu, velikost a kontrolní součet. Při převzetí stáhni jen podklady potřebné pro dotčené objekty a ověř jejich shodu.
- Než označíš vydání za obnovitelné, vyzkoušej v prázdné pracovní složce načíst zdroje a zopakovat export bez původního vlákna. Chybějící vstupy vypiš. Udržuj nezávislou zálohu a při změně úložiště ověř obnovu ještě před vyřazením původní kopie.

## 13. Společnou knihovnu rozšiřuj automaticky

Před modelováním vyhledej vhodný materiál, konstrukční prvek nebo parametrický generátor. Použij ho jen tehdy, když odpovídá předloze. Přizpůsob rozměry, barvu a patinu v pracovní kopii. Zachovej požadované LOD i sezónní varianty.

- Mezi materiály zařazuj například zdivo, beton, kovy, dřevo, krytiny, povrchy, prosklení a vegetaci. Mezi konstrukční prvky patří okna, vrata, schodiště, zábradlí, ploty, okapy, potrubí, části mostů, rampy a staniční vybavení.
- Pokud se díly liší hlavně rozměry nebo počtem opakování, upřednostni generátor. Uveď parametry, jednotky a ověřený rozsah. Například u plotu ověř jeden díl, více polí a spoj dvou modulů bez zdvojených sloupků.
- Při dokončení projektu automaticky vyber opakovaně použitelné prvky. Před zařazením prověř duplicity, podmínky dalšího použití a funkčnost mimo původní projekt podle části 6. Odstraň místní nápisy, loga, soukromé cesty a vazby na projekt. Zachovej povinné údaje o původu a licenci. Pokud nelze tyto podmínky splnit, ponech prvek pouze v projektu.
- Ověřené prvky zařaď do určené knihovny bez schvalování každé položky. Eviduj trvalé ID, verzi, původ, podmínky použití a výsledek kontroly. Pokud knihovna není dostupná k zápisu, připrav položky k pozdějšímu zařazení a označ je jako nezařazené.
- V projektu zaznamenej použitou verzi a přibal potřebné soubory. Ověř, že instalační sada funguje bez knihovny. Nová verze prvku nesmí sama změnit vydané modely.
- Při revizích podle části 9 slučuj duplicity a zvaž náhradu podobných dílů generátorem. Zachovej dohledatelnost verzí použitých ve vydaných projektech.
