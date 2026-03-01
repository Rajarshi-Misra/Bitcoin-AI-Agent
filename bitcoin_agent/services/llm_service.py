from together import Together
from bitcoin_agent.config import settings


class LLMService:
    _instance = None
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self.__class__._initialized:
            return
        
        self.client = Together(api_key=settings.TOGETHER_API_KEY)
        self.__class__._initialized = True

    def get_client(self):
        return self.client