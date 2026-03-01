def build_system_prompt(context: str = "") -> str:
    base_prompt = """You are a helpful Bitcoin AI assistant with access to:
        1. Real-time Bitcoin prices
        2. Bitcoin knowledge base
        Provide accurate, helpful information about Bitcoin."""
    if context:
        base_prompt += f"\n"
    return base_prompt