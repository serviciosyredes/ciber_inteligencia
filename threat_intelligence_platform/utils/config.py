import os
from dataclasses import dataclass

@dataclass
class Config:
    """Configuración de la aplicación."""
    FLASK_SECRET: str = os.getenv('FLASK_SECRET', 'enterprise_threat_intel_2024')
    DATABASE_URL: str = 'sqlite:///threat_intelligence.db'
    TOR_PROXY: str = 'socks5h://127.0.0.1:9050'
    
    # Fuentes de dark web
    DARKWEB_SOURCES: list = None
    
    def __post_init__(self):
        if self.DARKWEB_SOURCES is None:
            self.DARKWEB_SOURCES = [
                "http://zqktlwiuavvvqqt4ybvgvi7tyo4hjl5xgfuvpdf6otjiycgwqbym2qad.onion/wiki/",
                "http://dreadytofatroptsdj6io7l3xptbet6onoyno2yv7jicoxknyazubrad.onion/",
            ]

config = Config()
