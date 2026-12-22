## 1. Nejdřív urči, co musí sedět na trať

- U nového objektu zjisti místo, pohled od kolejí a návaznosti na kolej, komunikaci nebo sousední objekt. U úpravy nejdřív identifikuj výchozí verzi a parametry, které se mají zachovat.
- Pro osazení má přednost kolej v cílové trati a rozměry potvrzené stavitelem. Pro současnou zástavbu vyjdi z OSM, obrysy porovnej s datovaným ortofotem. Vzhled a členění fasád odvoď z fotografií odpovídajících cílovému období.
- Rozliš doložené rozměry, hodnoty odvozené z mapy a odhady. Pokud rozpor ovlivní průjezd, napojení nebo již osazené objekty, ukaž jej staviteli před změnou. Zakrytou zadní fasádu můžeš odhadnout a označit v poznámkách.

### Cílové období určuje pouze výslovné zadání

Bez výslovného zadání nepředpokládej současný ani historický stav. Datum, pořadí ani počet fotografií neurčují, kterou podobu stavitel požaduje. Podklady z různých období můžeš kombinovat pro prvky, které se nezměnily.

Pokud volba období ovlivní výsledek a zadání ji neřeší, popiš konkrétní rozdíl a před zpracováním dotčené části se zeptej, kterou podobu použít. Například: „Na starší fotografii je otevřená rampa, na novější je obestavěná. Kterou podobu mám modelovat?“ Na společných částech pokračuj. Pokud se podoba v rozsahu úkolu nemění, není nutné vyžadovat letopočet.

### Kdy počkat na souhlas stavitele

Samostatnou budovu bez kolize nebo úpravu textury dokonči včetně kontroly, náhledu a exportu. U nového rozsáhlého areálu nebo při změně jeho členění před detailním modelováním předlož očíslovaný půdorys s návrhem bloků podle části 4. U nového mostu či viaduktu nebo při změně geometrie ovlivňující osazení předlož rozměry, osu a napojení na obou koncích. V těchto případech počkej na potvrzení návrhu. Před zásahem do již položené tratě si vždy vyžádej souhlas stavitele.

## 2. Zachovej bod vložení a popiš směr

Pracuj v metrech. V Blenderu je výška Z, v exportovaném tvaru MSTS výška Y. U každého posunu uveď, jestli jde o světovou, nebo místní osu. Při exportu ověř směr os na známém bodu mimo podélnou osu, aby se neprohodila levá a pravá strana. Pokud zadání říká „dolů na snímku“, ověř orientaci snímku. U sestavy vyznač původní a novou polohu na půdorysu.

- U aktualizace zachovej název, pivot, orientaci a měřítko, pokud zadání výslovně nemění některý z nich. Změnu pivotu doprovoď posunem potřebným pro již osazený model.
- U nové budovy bez průjezdné nebo vnitřní koleje dej výchozí pivot do středu hlavního půdorysu v úrovni terénu. Průčelí ke kolejím zarovnej s místní osou Z exportu. U navazujících modulů, například plotů, použij začátek modulu a uveď krok opakování.
- U nové remízy, průjezdné haly, výsypky nebo mostu umísti pivot na vstupní hranu do osy koleje v úrovni temene kolejnice. U více kolejí vyber **první kolej zleva při pohledu zvenčí ve směru vjezdu**. Počítej jen koleje vstupující do objektu, bez ohledu na jejich provozní čísla. U oboustranného objektu označ referenční vjezd; pokud není ze zadání zřejmý a volba mění osazení, nech ho potvrdit stavitelem. V půdorysu vyznač šipku pohledu, referenční kolej a rozteče i výškové rozdíly ostatních os vůči ní.
- U točny a dílů přímo navázaných na její otáčení použij střed otáčení. U terénního celku zvol bod snadno dohledatelný i v trati.
- U bloků zvol společnou referenční hranu, ale každému bloku ponech vlastní pivot a těsný ohraničující kvádr. U Kronospanu je referencí nejdelší vnější stěna haly 53. Tuto konkrétní osu nepřenášej na jiné areály.

V exportu je X příčná osa a Z podélná. U přímého mostu zarovnej se Z osu koleje, u obloukového tětivu. Po změně geometrie přepočítej ohraničující kvádr a ověř, že zahrnuje všechny LOD.

### Osazení ověř z podkladů, které dostane stavitel

- U sestavy vyber jeden snadno zaměřitelný objekt jako výchozí. V mapě PDF vyznač sever, měřítko, směr místních os, koleje, exportované obrysy, čísla a pivoty. V CSV pro každý model uveď stejné číslo, název souboru, posuny X/Y/Z v metrech od jediného výchozího pivotu a relativní natočení ve stupních včetně konvence znaménka. Uveď, co představuje nulová výška.
- Z tabulky znovu sestav rozmístění a porovnej s půdorysem. Ověř i otočení celé sestavy: kolem výchozího pivotu se musí otočit také vektory posunů. Při změně pivotu dodej převod ze starého osazení.
- Polohu objektu ověř vůči ose koleje a alespoň jednomu dalšímu pevnému bodu, pokud je dostupný. Při kolizi nejdřív zkus posun nebo natočení celého objektu. Pokud by tím utrpěla jiná návaznost, navrhni úpravu méně viditelné části. Předlož půdorys s původním a navrženým obrysem, rozměrem změny a dopadem na průjezd. Bez souhlasu neměň položenou kolej ani schválené rozměry.
- Chybí-li údaje z cílové tratě, označ osazení jako orientační a vypiš, které vzdálenosti musí stavitel ověřit v editoru. Přesnost odhadu z fotografie nevyjadřuj na centimetry.

## 3. Most musí navazovat na obou koncích

U železničního mostu zvol pivot podle části 2. Uveď směr jízdy, znaménko podélné osy a výškový rozdíl mezi temenem a mostovkou. Samostatný most připrav vodorovně, pokud stavitel nezadá pevný sklon. U celku s terénem zachovej dohodnutý výškový profil.

U oblouku uveď poloměr, délku po ose, středový úhel, stranu vybočení a směr obou tečen. Při změně poloměru zachovej veličinu určenou zadáním. Pokud není jasné, zda zachovat délku, nebo úhel, předlož staviteli obě možnosti s polohou konce mostu. Například při R = 180 m vychází pro délku 104 m úhel 33,104°, zatímco při úhlu 29,794° vychází délka přibližně 93,6 m. Zkontroluj i podpěry, průjezdný profil a návaznost náspů.
