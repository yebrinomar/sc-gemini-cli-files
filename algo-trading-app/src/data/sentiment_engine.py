import asyncio
import random
from datetime import datetime
from src.core.models import SentimentEvent
from src.core.event_bus import event_bus

class SentimentEngine:
    def __init__(self, update_interval: int = 10):
        self.update_interval = update_interval
        self.current_sentiment = 0.0

    async def start(self):
        """Simulates fetching sentiment from a News API or LLM analyzer."""
        headlines = [
            "Central Bank announces interest rate hold",
            "Tech earnings beat expectations globally",
            "Geopolitical tensions rise in energy sector",
            "Consumer spending shows unexpected resilience",
            "New regulatory framework for crypto proposed"
        ]
        
        while True:
            # Simulate sentiment score between -1 and 1
            # In a real app, this would use an LLM or NLTK on news headlines
            self.current_sentiment = round(random.uniform(-1, 1), 2)
            headline = random.choice(headlines)
            
            event = SentimentEvent(
                score=self.current_sentiment,
                summary=f"Market News: {headline} (Score: {self.current_sentiment})",
                timestamp=datetime.now()
            )
            print(f"Sentiment Engine: Global mood updated to {event.score} | {event.summary}")
            await event_bus.publish(event)
            await asyncio.sleep(self.update_interval)

# Instance for easy import
sentiment_engine = SentimentEngine()
