# \# openrails-modeling 1.1

# 

# Verze 1.1 doplňuje části 5 a 6 o kontrolu fasád u kolejí, střech hal a souvislého mapování náspů a kolejového lože. Do karty projektu přibyl řádek pro materiály cílové tratě. Ve stávajícím projektu ho doplň bez přepsání vyplněné karty. Textury tratě nejsou součástí skillu.

# 

# ZIP rozbal do kořene běžného projektového repozitáře včetně skryté složky `.agents`. Výsledná cesta je `.agents/skills/openrails-modeling/SKILL.md`. Do samostatného repozitáře globálních skillů Amp patří přímo celý adresář `openrails-modeling/` v kořeni. Použij pouze jednu z těchto možností. Zachovej vnitřní strukturu. Před nahrazením existující verze porovnej vlastní úpravy.

# 

# V kořeni projektu ověř načtení příkazem `amp skills info openrails-modeling`. Otevři nové vlákno nebo v běžícím vlákně požádej o obnovení konfigurace. Příklad zadání: „Použij openrails-modeling. U přiloženého stavědla oprav noční texturu, zachovej pivot a připrav aktualizaci ACE i DDS.“

# 

# Metodika je uvnitř balíčku v šesti příručkách. Rozcestník v `SKILL.md` uvádí všech 16 částí. Vzory jsou prázdné, bez konkrétního úložiště. Balíček neobsahuje projekty ani fotografie, neinstaluje Blender, exportér MSTS, převodníky ani simulátor. Ty zajisti podle úlohy. Samotné rozbalení nespouští skripty ani nezakládá úložiště.

# 

# \## Kontrola vazeb na textury

# 

# Z kořene projektu spusť `python .agents/skills/openrails-modeling/scripts/check\_textures.py "cesta k vydání"` (Python 3.9+, bez dalších knihoven). Na Windows lze použít `py -3` místo `python`. Složka má obsahovat `ACE/SHAPES`, `ACE/TEXTURES`, `DDS/SHAPES` a `DDS/TEXTURES`. Pro jedinou větev přidej `--format ACE` nebo `--format DDS`, cesta zůstane stejná.

# 

# Kontrola čte textové `.s` a `.sd` v UTF-16 s BOM nebo UTF-8. Ověří páry názvů, shodu seznamů modelů, dostupnost neprázdných souborů odkazovaných v `image` a požadované složky pro příznaky 0, 1, 256 a 257. Vyžaduje samostatné textury daného formátu v každé větvi podle této metodiky. U jiných příznaků nebo binárních tvarů použij také nástroj pro daný formát. Návratový kód 0 znamená úspěch v rozsahu kontroly, 1 závadu nebo nepodporovaný vstup, 2 chybu argumentů. Skript nic nezapisuje. Neověřuje obsah obrazových dat, UV, geometrii ani chování hry.



