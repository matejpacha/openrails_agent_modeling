## 5. Textury přizpůsob pohledu z koleje a povrchům tratě

### Vyber metodu, která zachová proporce předlohy

Začni vyrovnanou fotografií skutečného objektu. Pokud nestačí, postupuj v tomto pořadí: spoj více vyrovnaných snímků, sestav fasádu z fotografických vzorků, kombinuj je s generovanými materiály, vytvoř celou texturu podle předlohy. Typový materiál podobného objektu použij jako poslední možnost. Pokud by se okna, schodiště nebo technologie deformovaly, přejdi samostatně ke kvalitnější rekonstrukci.

- Vyrovnej perspektivu, svislice a vodorovné linie. Sjednoť expozici, barvy a kontrast. Odstraň osoby, auta, vlaky, překážející vegetaci a stíny, které by se při změně osvětlení nepohnuly. Zakrytá místa doplň podle okolí.
- U dlouhé fasády rozliš jednotlivé typy oken, dveří a vrat. Pro každý typ vyber nejčitelnější vzorek, vyrovnej ho a rozmísti na souvislém podkladu podle předlohy. Zachovej rozteče, členění rámů a přirozené rozdíly v opotřebení.
- Zachovej názvy stanic, čísla budov, loga a označení odpovídající zadání, charakteristické barvy, patinu, znečištění a opravy. Rozliš nerez, pozinkovaný plech, cihly, beton a dřevo. U sypkých materiálů posuď měřítko z nejbližší koleje.

### Viditelnost posuzuj z obou směrů jízdy

- A: U každé budovy těsně u koleje zahrň všechny plochy viditelné zblízka, včetně štítů, bočních stěn za rohem, průjezdů a stran k nástupišti. Porovnej čelní pohled na stěnu s texturou. Jsou-li rámy rovné jen v textuře, oprav UV. Je-li zkosený, rozmazaný nebo zdvojený už vzorek, nahraď ho vyrovnaným nebo generovaným prvkem podle předlohy. Prázdnou skleněnou výplň nezaměň za okno s rámem.
- B: U zástavby v pozadí a dalších ploch viditelných jen z dálky postačí zjednodušená fototextura nebo rekonstrukce. Jakmile se k ploše přibližuje jiná kolej včetně vlečky, posuď ji i z ní.
- C: Na odvrácených, běžně neviditelných plochách postačí odpovídající typový materiál.

### Střechy velkých hal mapuj podle konstrukce

Pro každou střešní rovinu odvoď osy z hřebene nebo okapu a směru spádu. Krytinu, řady světlíků a panelů usaď do společné soustavy podle předlohy. Zachovej rozteče i doložená přerušení. U šikmého obrysu vzor ořízni na hraně, neroztahuj ho do rohů. Perspektivně zkreslené řady z letecké fotografie rekonstruuj z jednoho vyrovnaného modulu.

### Náspy a kolejové lože mapuj souvisle v metrech

1. Zjisti materiály a měřítko sousedních úseků cílové tratě. Pro travnaté svahy a zemní křídla použij její terén (např. `terrain.ace`), pro štěrkové koruny náspů a celou plochu lože pod kolejemi na mostech a viaduktech její štěrk (např. `sterk11.ace`). Beton, chodníky a mosty bez štěrkového lože ponech podle skutečné konstrukce. Chybějící originál si vyžádej od stavitele. Sdílené soubory tratě nepřepisuj.
2. Není-li doloženo jiné měřítko, začni jedním opakováním textury na **10 × 10 m**, nikoli deseti opakováními na objekt. Porovnej výsledek s navazující tratí a do karty projektu zapiš skutečně použitou hodnotu.
3. Na celý souvislý povrch promítni jednu pravoúhlou síť shora. V metrech od společného počátku děl příčnou a podélnou souřadnici rozměrem opakování. Při výchozím měřítku tak 25 m odpovídá 2,5 opakováním. U šikmého podjezdu určuje obrys jen ořez, nikoli směr UV. Nezačínej mapování znovu na každé ploše, trojúhelníku ani mostním poli. Téměř svislá zakončení promítej z boku s návazností na horní hranu.
4. Zachovej společný počátek, směr a měřítko na navazujících dílech po osazení, mezi LOD i ve variantách ACE a DDS. Pro opakování použij samostatnou dlaždicovou texturu, aby se za hranicí dlaždice neobjevil jiný výřez atlasu.

### Varianty vybírej podle využití objektu

- U staničních budov, stavědel, obytných a administrativních budov, průmyslových objektů, remíz, dep a osvětlených mostů připrav den, noc, sníh a zimní noc.
- U neosvětlených mostů, viaduktů, plotů a opěrných zdí připrav den a sníh. U terénu přidej noční varianty podle osvětlení. U drobných neosvětlených objektů přidej sníh, pokud se na nich viditelně drží.
- Pokud společné nastavení modelu vyžaduje další varianty, doplň je i pro neosvětlené části. Zachovej polohu detailů a průhlednost ve všech variantách. Zimní noc zde znamená noční podobu zasněženého povrchu.

### Noční osvětlení navrhni i bez nočních fotografií

Bez nočních snímků odvoď střídmé osvětlení z účelu objektu a předpokládaného provozu. Označ ho jako odhad. Rozsvěcuj po místnostech včetně oken za rohem. V obytných budovách preferuj teplé světlo, ve stavědlech tlumené osvětlení pracovního místa a případné kontrolky. V průmyslu vyber obslužné plošiny, komunikace, vstupy a pracoviště podle provozu.

Venkovní světlo přidej jen tam, kde lze předpokládat konkrétní zdroj. Zkontroluj neosvětlená skla, sokly, střechy, ploty, spáry a průhledné konstrukce. Při světlých hranách prověř přesah barev na okrajích textury, průhlednost a zmenšené úrovně textury.

### Sníh přizpůsob povrchu a provozu

Sníh soustřeď na vodorovné a mírně šikmé plochy. Zohledni sklon střechy, přesahy, krytá místa a závětří. Svislé fasády běžně ponech bez sněhu. Na komunikacích, parkovištích a provozních plochách znázorni částečné odklizení. Pod slabou vrstvou zachovej kresbu materiálu. Pokud jsou k dispozici zimní textury tratě, slaď s nimi barvu sněhu. Zimní noc odvoď ze zasněženého povrchu se stejnými světelnými zdroji jako za běžné noci.
