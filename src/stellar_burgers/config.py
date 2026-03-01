from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    BASE_URL: str = "https://stellarburgers.education-services.ru/"
    API_URL: str = "https://stellarburgers.education-services.ru/api"
