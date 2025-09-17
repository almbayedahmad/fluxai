from typing import Optional

from pydantic import BaseModel, Field


class Kosten(BaseModel):
    pa_eur: Optional[float] = Field(None, description="Kosten pro Jahr (EUR)")
    pm_eur: Optional[float] = Field(None, description="Kosten pro Monat (EUR)")
    zusatz_eur: Optional[float] = Field(None, description="Zusatzkosten (EUR)")
    zahlungsweise: Optional[str] = Field(None, description="z. B. monatlich, jährlich")


class Fields(BaseModel):
    Vertragsnummer: Optional[str]
    Vertragspartner: Optional[str]
    Vertragsgegenstand: Optional[str]
    Vertragsbeginn: Optional[str]
    Vertragsende: Optional[str]
    Kündigungsfrist_raw: Optional[str]
    Verlängerung_raw: Optional[str]
    Vertragslaufzeit: Optional[str]
    Kosten: Kosten
    Leistungsumfang___jährlich_: Optional[str] = Field(None, alias="Leistungsumfang (jährlich)")
    Pflichten_des_Kunden: Optional[str] = Field(None, alias="Pflichten des Kunden")
    Haftung: Optional[str]
    Kontakt: Optional[str]
    Status: Optional[str]

    class Config:
        allow_population_by_field_name = True


class DebugInfo(BaseModel):
    paragraphs: int
    tables: int


class ExtractResponse(BaseModel):
    ok: bool = True
    filename: str
    fields: Fields
    debug: DebugInfo
