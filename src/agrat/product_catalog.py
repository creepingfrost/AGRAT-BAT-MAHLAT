"""Truthful product navigation catalog for the AGRAT desktop shell."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ModuleDefinition:
    key: str
    title: str
    description: str
    status: str = "PLANNED"


# Product Scope 0.2 defines fourteen functional areas. Overview and case
# workspace are application navigation entries, not additional product modules.
PRODUCT_MODULES: tuple[ModuleDefinition, ...] = (
    ModuleDefinition(
        "device",
        "Device Intelligence",
        "Technický profil zařízení a dostupné schopnosti.",
    ),
    ModuleDefinition(
        "acquisition",
        "Mobile Acquisition",
        "Oprávněné získávání dostupných dat.",
    ),
    ModuleDefinition(
        "bluetooth",
        "Bluetooth Intelligence",
        "Analýza oprávněně získaných Bluetooth událostí a metadat.",
    ),
    ModuleDefinition(
        "location",
        "Location Intelligence",
        "Analýza dostupných lokalizačních artefaktů a záznamů.",
    ),
    ModuleDefinition(
        "telecom",
        "Telecom Metadata Analysis",
        "Analýza oprávněně získaných provozních metadat.",
    ),
    ModuleDefinition(
        "artifacts",
        "Artifact Analysis",
        "Analýza souborů, databází, logů a aplikačních artefaktů.",
    ),
    ModuleDefinition(
        "vulnerability",
        "Vulnerability Intelligence",
        "Korelace CVE, bezpečnostních bulletinů a technických informací.",
    ),
    ModuleDefinition(
        "spyware",
        "Spyware Detection",
        "Detekce známých indikátorů a podezřelých artefaktů.",
    ),
    ModuleDefinition(
        "correlation",
        "Intelligence Correlation",
        "Korelace nálezů z více zdrojů.",
    ),
    ModuleDefinition(
        "timeline",
        "Timeline Reconstruction",
        "Časová rekonstrukce událostí.",
    ),
    ModuleDefinition(
        "evidence",
        "Evidence Management",
        "Správa důkazů, integrity a chain of custody.",
    ),
    ModuleDefinition(
        "reporting",
        "Forensic Reporting",
        "Tvorba přezkoumatelných reportů.",
    ),
    ModuleDefinition(
        "policy",
        "Policy Enforcement",
        "Vynucení bezpečnostních a oprávňovacích pravidel.",
    ),
    ModuleDefinition(
        "laboratory",
        "Research Laboratory",
        "Oddělené prostředí pro autorizovaný výzkum zranitelností.",
    ),
)

WORKSPACE_MODULES: tuple[ModuleDefinition, ...] = (
    ModuleDefinition(
        "overview",
        "Přehled",
        "Stav platformy, dostupné schopnosti a pracovní kontext.",
        "FOUNDATION",
    ),
    ModuleDefinition(
        "cases",
        "Správa případů",
        "Identita, účel, oprávnění a životní cyklus případu.",
        "FOUNDATION",
    ),
)

MODULES: tuple[ModuleDefinition, ...] = WORKSPACE_MODULES + PRODUCT_MODULES
MODULE_BY_KEY = {module.key: module for module in MODULES}
