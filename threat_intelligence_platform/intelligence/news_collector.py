import logging
import feedparser
import requests
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class NewsCollector:
    """Recolector de noticias de seguridad."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def get_security_news(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Obtener noticias generales de seguridad."""
        feeds = [
            "https://feeds.feedburner.com/TheHackersNews",
            "https://www.bleepingcomputer.com/feed/",
        ]
        
        news = []
        for feed_url in feeds:
            try:
                response = self.session.get(feed_url, timeout=10)
                feed = feedparser.parse(response.content)
                for entry in feed.entries[:limit//2]:
                    news.append({
                        'title': entry.title,
                        'summary': entry.get('summary', ''),
                        'link': entry.link,
                        'published': entry.get('published', ''),
                        'source': feed_url
                    })
            except Exception as e:
                logger.debug(f"Error procesando feed {feed_url}: {e}")
                
        return news[:limit]
