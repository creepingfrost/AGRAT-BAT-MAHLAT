"""Truthful product navigation catalog for the AGRAT desktop shell."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ModuleDefinition:
    key: str
    title: str
    description: str
    status: str = "PLANNED"


MODULES: tuple[ModuleDefinition, ...] = (
    ModuleDefinition(
        "overview",
        "Přehled",
        "Stav platformy, dostupné schopnosti a pracovní kontext.",
        "FOUNDATION",
    ),
    ModuleDefinition(
        "cases",
        "Správa případů",
        "Založení, evidence a organizace lokálních forenzních případů.",
    ),
    ModuleDefinition(
        "device",
        "Device Intelligence",
        "Technický profil zařízení, OS, bezpečnostní vlastnosti a dostupné schopnosti.",
    ),
    ModuleDefinition(
        "acquisition",
        "Mobile Acquisition",
        "Řízená akvizice dostupných dat přes autorizované platformní adaptéry.",
    ),
    ModuleDefinition(
        "bluetooth",
        "Bluetooth Intelligence",
        "Analýza Bluetooth artefaktů, zařízení, identifikátorů a časových souvislostí.",
    ),
    ModuleDefinition(
        "location",
        "Location Intelligence",
        "Analýza lokalizačních artefaktů s evidencí přesnosti a původu.",
    ),
    ModuleDefinition(
        "telecom",
        "Telecom Metadata",
        "Analýza dostupných telekomunikačních metadat a jejich omezení.",
    ),
    ModuleDefinition(
        "artifacts",
        "Artifact Analysis",
        "Parsování, normalizace a interpretace digitálních artefaktů.",
    ),
    ModuleDefinition(
        "vulnerability",
        "Vulnerability Intelligence",
        "Lokální CVE a CTI data, pravidla a technické bezpečnostní nálezy.",
    ),
    ModuleDefinition(
        "spyware",
        "Spyware Detection",
        "Kontrola indikátorů spyware a podezřelých artefaktů bez automatických závěrů.",
    ),
    ModuleDefinition(
        "correlation",
        "Intelligence Correlation",
        "Korelace entit, událostí a nálezů včetně provenience a míry jistoty.",
    ),
    ModuleDefinition(
        "timeline",
        "Timeline Reconstruction",
        "Rekonstrukce událostí při zachování původního času, pásma a nejistoty.",
    ),
    ModuleDefinition(
        "evidence",
        "Evidence Management",
        "Integrita originálů, pracovní kopie, hashe a chain of custody.",
    ),
    ModuleDefinition(
        "reporting",
        "Forensic Reporting",
        "Reprodukovatelné reporty oddělující fakta, interpretace a závěry.",
    ),
    ModuleDefinition(
        "policy",
        "Policy Enforcement",
        "Ověření oprávnění, rozsahu operací, schopností a auditních pravidel.",
    ),
    ModuleDefinition(
        "laboratory",
        "Research Laboratory",
        "Oddělené a autorizované laboratorní bezpečnostní testování.",
    ),
)

MODULE_BY_KEY = {module.key: module for module in MODULES}
