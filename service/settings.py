"""Réglages du service, lus dans les variables d'environnement."""

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Le motif refuse "*" : ouvrir l'API à tous les sites doit être impossible par erreur.
    allowed_origin: str = Field(default="http://localhost:5173", pattern=r"^https?://[^/*\s]+$")
