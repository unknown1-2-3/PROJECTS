"""
Configuration management for Notepad App
Handle loading, saving, and managing autofill settings
"""

import json
import os
from typing import Dict, List

CONFIG_FILE = "autofill_config.json"

DEFAULT_CONFIG = {
    "autofill_symbol_open": "[AUTO:",
    "autofill_symbol_close": "]",
    "phrases": {
        "email": "your.email@example.com",
        "phone": "+1-555-0123",
        "date": "2026-07-27",
        "name": "Your Name",
        "address": "123 Main Street, City, State 12345"
    }
}


def load_config() -> Dict:
    """Load configuration from file or create default"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                return json.load(f)
        except:
            return DEFAULT_CONFIG.copy()
    return DEFAULT_CONFIG.copy()


def save_config(config: Dict) -> bool:
    """Save configuration to file"""
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=4)
        return True
    except:
        return False


def get_phrase(key: str, config: Dict) -> str:
    """Get autofill phrase by key"""
    return config.get("phrases", {}).get(key, "")


def add_phrase(key: str, value: str, config: Dict) -> Dict:
    """Add or update an autofill phrase"""
    if "phrases" not in config:
        config["phrases"] = {}
    config["phrases"][key] = value
    return config


def remove_phrase(key: str, config: Dict) -> Dict:
    """Remove an autofill phrase"""
    if "phrases" in config and key in config["phrases"]:
        del config["phrases"][key]
    return config


def get_all_phrases(config: Dict) -> List[str]:
    """Get list of all available phrase keys"""
    return list(config.get("phrases", {}).keys())
