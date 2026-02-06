from datetime import date

from pydantic import BaseModel as base_model
from pydantic import Field as field
from pydantic.functional_validators import field_validator


class studente(base_model):
    id: int
    nome: str = field(min_length=1, max_length=40)
    cognome: str = field(min_length=1, max_length=40)
    data_nascita: date
    classe: str = field(min_length=1, max_length=5)

    @field_validator("cognome")
    def cognome_validator(cls, v: str) -> str | None:
        if len(v) > 40:
            raise ValueError("Il cognome non può superare 40 caratteri")

        return v
