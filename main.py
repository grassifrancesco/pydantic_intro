from datetime import date

from models.studente import studente

studente = studente(
    id=1,
    nome="Simone",
    cognome="Rossistein",
    data_nascita=date(2007, 5, 20),
    classe="5AI",
)

print(studente.model_dump())
