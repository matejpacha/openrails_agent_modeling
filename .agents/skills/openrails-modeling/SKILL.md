---
name: openrails-modeling
description: "Models, textures, optimizes and verifies static Open Rails / MSTS scenery in Blender. Use for railway buildings, bridges, terrain, industrial sites, pivots, LOD, placement maps and .s/.sd scenery packages with ACE/DDS textures. Pro tvorbu a opravy objektů tratí, fototextur a osazovacích map. Excludes rolling stock and simulator code changes."
metadata:
  version: "1.1"
---

# Statické objekty pro Open Rails a MSTS

Model posuzuj z kabiny v obou směrech. U aktualizace chraň již provedené osazení. Neodvozuj cílové období z data fotografií. Orientační rozpočty nejsou podmínkou vydání. Výslovné zadání pro daný objekt má přednost před výchozími hodnotami. Odchylku a důvod zaznamenej. Schválené řešení znovu otevírej jen při změně parametrů nebo rozporu ovlivňujícím výsledek.

## Postup podle úkolu

Cesty níže jsou relativní ke složce tohoto souboru. Čísla označují části metodiky. Před příslušným krokem přečti uvedenou příručku. Nepotřebuješ původní konverzaci.

1. Začni v [řízení práce](reference/rizeni.md) (14–16). Rozliš nové zadání od opravy a odloženého úkolu. Ověř, které nástroje máš pro daný úkol skutečně k dispozici. Dodrž pořadí a pravomoci stavitele i při souběžné práci.
2. Při založení, převzetí nebo archivaci projektu a práci s knihovnou použij [správu projektu](reference/archiv.md) (9–13). Před volbou úložiště nic nikam nesynchronizuj. Potřebné vzory z [šablon](templates/README.md) kopíruj do dohodnutého umístění. Do instalace skillu neukládej pracovní data.
3. Před návrhem nebo změnou modelu přečti [osazení](reference/osazeni.md) (1–3). Ověř referenční kolej, výšku, směr snímku a výchozí variantu. Nový areál nebo most předlož v rozsahu části 1 před detailním zpracováním. Nezasahuj do položené tratě bez souhlasu.
4. Pro tvar, svah, optimalizaci nebo sestavu použij [geometrii a LOD](reference/geometrie.md) (4). Při tvorbě i revizi fasád, střech, náspů, mostovek, materiálů a sezónních či světelných variant přečti [textury](reference/textury.md) (5).
5. Při opravě chyby, kontrole nebo předání postupuj podle [kontrol a vydání](reference/vydani.md) (6–8). Před předáním modelů spusť na rozbalené úplné sadě `python scripts/check_textures.py "CESTA_K_SADE"` z adresáře skillu. Zkontroluj i ostatní body části 6. Úspěch skriptu nepotvrzuje geometrii, vzhled ani jízdu v simulátoru. Při neúplné kontrole uveď konkrétní mezeru a stav podle části 8.

Odevzdej požadovaný výsledek v jazyce stavitele. U aktualizace uveď, které soubory vyměnit a zda je nutné změnit osazení. Při uzavření projektu proveď revizi poznatků a výběr prvků pro knihovnu podle částí 9 a 13.
