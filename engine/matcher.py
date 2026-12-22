#!/usr/bin/env python3
"""
Amani Voice — Safe-House Voice Matcher
Matches survivors to shelters based on capacity, location preference, and language.
"""

from typing import List, Dict
import random

SHELTERS = [
    {"name": "Nairobi Safe Haven", "county": "Nairobi", "capacity": 12, "languages": ["Swahili", "English"], "available": 4},
    {"name": "Mombasa Coastal Shelter", "county": "Mombasa", "capacity": 8, "languages": ["Swahili"], "available": 2},
    {"name": "Kisumu Lakeside Support", "county": "Kisumu", "capacity": 10, "languages": ["Swahili", "Luo", "English"], "available": 5},
    {"name": "Nakuru Rift Shelter", "county": "Nakuru", "capacity": 6, "languages": ["Swahili", "English"], "available": 1},
]

def match_shelter(preferred_county: str, language: str, urgency: str = "medium") -> List[Dict]:
    candidates = []
    for s in SHELTERS:
        score = 0
        if s["county"].lower() == preferred_county.lower():
            score += 50
        if language in s["languages"]:
            score += 30
        score += s["available"] * 5
        if urgency == "high":
            score += 10
        if s["available"] > 0:
            candidates.append({**s, "match_score": score})
    return sorted(candidates, key=lambda x: x["match_score"], reverse=True)

if __name__ == "__main__":
    print("=== Safe-House Matcher Demo ===\n")
    results = match_shelter("Nairobi", "Swahili", "high")
    for r in results[:2]:
        print(f"{r['name']} ({r['county']}) — Score: {r['match_score']} | Available: {r['available']}")
