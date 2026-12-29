<div align="center">

# AGRAT – BAT MAHLAT

### Mobilní intelligence · Digitální forenzika · Bezpečnostní výzkum

<p><em>Modulární, lokálně provozovaná platforma pro získávání, uchovávání, analýzu a korelaci digitálních stop.</em></p>

<img src="assets/branding/agrat-icon.svg" alt="AGRAT" width="144">

<p>
<img alt="Project: Foundation build" src="https://img.shields.io/badge/Project-Foundation_build-172554?style=flat-square">
<img alt="Documentation: Bilingual CS + EN" src="https://img.shields.io/badge/Documentation-Bilingual_CS_%2B_EN-2563eb?style=flat-square">
<img alt="Deployment: Local-first" src="https://img.shields.io/badge/Deployment-Local--first-0e8a70?style=flat-square">
</p>

**Česká dokumentace** · [English documentation](README.en.md)

</div>

---

> [!IMPORTANT]
> **Aktuální stav:** AGRAT 0.2.0-beta.1 je testovací beta. Funkční je lokální správa metadat případů v SQLite, desktopový přehled a CLI. Akvizice zařízení, správa důkazních binárních dat a analytické moduly nejsou implementovány. Používej výhradně syntetická testovací data; databáze není šifrovaná a beta není určena pro skutečné vyšetřovací materiály.

## O projektu

AGRAT je modulární platforma pro mobilní digitální forenziku, oprávněné získávání digitálních dat, bezpečnostní výzkum, threat intelligence a korelaci digitálních stop. Jejím cílem je vytvářet dohledatelné, reprodukovatelné a technicky podložené analytické výstupy.

<div align="center">

| **ZÍSKAT** | **UCHOVAT** | **PROPOJIT** | **VYSVĚTLIT** |
|:---:|:---:|:---:|:---:|
| Oprávněné zdroje a akvizice | Originální důkazy a provenience | Události, entity a vztahy | Časové osy a analytické závěry |

</div>

> **Základní princip:** každý nález musí být dohledatelný ke zdroji, metodě získání a analytickému postupu. Neznámý nebo nedostupný údaj není potvrzením bezpečného stavu.

## Architektura

```mermaid
flowchart LR
    A["Windows GUI"] --> C["Aplikační jádro"]
    B["CLI"] --> C
    C --> D["Policy & Authorization"]
    C --> E["Acquisition"]
    C --> F["Intelligence"]
    C --> G["Correlation"]
    C --> H["Evidence Management"]
    E --> I["Android adapter"]
    E --> J["iOS adapter"]
    D --> K[("SQLite · lokální data")]
    F --> K
    G --> K
    H --> K
```

<p align="center"><sub>Logický přehled schváleného směru, nikoli tvrzení, že jsou všechny komponenty již implementovány.</sub></p>

## Zásady projektu

- **Lokální provoz:** běžné pracovní postupy nevyžadují cloud ani vzdálený server.
- **Oprávněná akvizice:** data se získávají pouze zákonnými a zdokumentovanými metodami.
- **Zero-root forenzika:** běžná analýza nevyžaduje root, jailbreak ani odemykání bootloaderu.
- **Integrita důkazů:** originální důkazní obsah je oddělen od pracovních kopií a analytických interpretací.
- **Provenience:** analytické vztahy a závěry musí mít dohledatelný původ.
- **Bezpečnostní hranice:** aktivní výzkum zranitelností je oddělen od akvizice a povolen pouze v autorizované laboratoři.
- **Nejistota se přiznává:** nedostupná data ani absence indikátoru nejsou důkazem, že ke kompromitaci nedošlo.

## Dokumentace

Česká a anglická dokumentace jsou obsahově i technicky rovnocenné. Návrhová dokumentace popisuje cílovou architekturu, bezpečnostní model a schválená technická rozhodnutí.

- [Rozsah produktu](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/product-scope.md)
- [Architektura systému](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/architecture.md)
- [Bezpečnostní model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/security.md)
- [Datový model](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/data-model.md)
- [Architektonická rozhodnutí](https://github.com/creepingfrost/AGRAT-BAT-MAHLAT/blob/docs/foundation-draft/docs/cs/decisions/)

---

<div align="center">

**AGRAT – BAT MAHLAT** · Civilní mobilní intelligence a digitální forenzika

</div>
