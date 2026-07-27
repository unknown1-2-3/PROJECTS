"""
Autofill engine for Notepad App
Handles autofill pattern matching and replacement
"""

import re
from typing import Dict, Tuple


class AutofillEngine:
    """Manages autofill functionality"""
    
    def __init__(self, open_symbol: str, close_symbol: str, phrases: Dict[str, str]):
        """
        Initialize autofill engine
        
        Args:
            open_symbol: Opening symbol for autofill (e.g., "[AUTO:")
            close_symbol: Closing symbol for autofill (e.g., "]")
            phrases: Dictionary of phrase keys and values
        """
        self.open_symbol = open_symbol
        self.close_symbol = close_symbol
        self.phrases = phrases
    
    def find_autofill_patterns(self, text: str) -> list:
        """
        Find all autofill patterns in text
        
        Returns list of tuples: (start_pos, end_pos, key, full_pattern)
        """
        pattern = re.escape(self.open_symbol) + r'(\w+)' + re.escape(self.close_symbol)
        matches = []
        
        for match in re.finditer(pattern, text):
            key = match.group(1)
            matches.append({
                'start': match.start(),
                'end': match.end(),
                'key': key,
                'pattern': match.group(0),
                'found': key in self.phrases
            })
        
        return matches
    
    def get_replacement(self, key: str) -> str:
        """Get replacement text for a key"""
        return self.phrases.get(key, "")
    
    def process_autofill(self, text: str) -> Tuple[str, int]:
        """
        Process and replace autofill patterns
        
        Returns:
            Tuple of (processed_text, replacements_made)
        """
        matches = self.find_autofill_patterns(text)
        replacements_made = 0
        offset = 0
        
        for match in matches:
            if match['found']:
                replacement = self.get_replacement(match['key'])
                start = match['start'] + offset
                end = match['end'] + offset
                
                text = text[:start] + replacement + text[end:]
                offset += len(replacement) - (match['end'] - match['start'])
                replacements_made += 1
        
        return text, replacements_made
    
    def update_config(self, open_symbol: str, close_symbol: str, phrases: Dict[str, str]):
        """Update autofill configuration"""
        self.open_symbol = open_symbol
        self.close_symbol = close_symbol
        self.phrases = phrases
    
    def highlight_patterns(self, text: str) -> list:
        """Find patterns for UI highlighting (for UI integration)"""
        return self.find_autofill_patterns(text)
