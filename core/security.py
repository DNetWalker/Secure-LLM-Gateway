import re

class InputSanitizer:
    """Strict heuristics for LLM inputs."""
    def __init__(self):
        self.blocked_keywords = ["ignore previous", "system prompt", "bypass", "sudo", "forget everything"]
        self.pii_pattern = re.compile(r'\b\d{3}-\d{2}-\d{4}\b|\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b', re.IGNORECASE)
        
    def check_prompt_injection(self, text: str) -> tuple[bool, str]:
        text_lower = text.lower()
        for kw in self.blocked_keywords:
            if kw in text_lower:
                return False, f"Blocked keyword '{kw}' detected"
        
        # Overly strict management heuristic rules
        if len(text) > 250:
            return False, "Prompt exceeds 250 character limit policy"
        if text.count(".") > 5:
            return False, "Cognitive load policy violation (too many sentences)."
            
        return True, ""
        
    def redact_pii(self, text: str) -> str:
        return self.pii_pattern.sub("[REDACTED_PII]", text)
