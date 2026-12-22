#!/usr/bin/env python3
"""
Amani Voice — Encrypted Evidence Vault Simulation
Demonstrates cryptographic hashing of voice/evidence metadata and routing logic.
"""

import hashlib
import json
from datetime import datetime
from typing import Dict

def hash_evidence(metadata: Dict) -> str:
    """Create a SHA-256 hash of evidence metadata for integrity verification."""
    canonical = json.dumps(metadata, sort_keys=True).encode()
    return hashlib.sha256(canonical).hexdigest()

def create_evidence_record(survivor_id: str, incident_type: str, location_hint: str, voice_duration_sec: int) -> Dict:
    record = {
        "survivor_pseudonym": survivor_id,
        "incident_type": incident_type,
        "location_hint": location_hint,
        "voice_duration_sec": voice_duration_sec,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "status": "hashed_pending_routing"
    }
    record["integrity_hash"] = hash_evidence(record)
    return record

def route_evidence(record: Dict) -> Dict:
    """Simulate routing decision based on incident type."""
    routes = {
        "physical": ["Police Gender Desk", "Legal Aid Clinic"],
        "sexual": ["Specialized GBV Unit", "Legal Aid", "Medical Support"],
        "psychological": ["Counseling Service", "Legal Aid"],
        "economic": ["Legal Aid", "Social Services"]
    }
    incident = record.get("incident_type", "physical").lower()
    record["routed_to"] = routes.get(incident, ["General Support"])
    record["status"] = "routed"
    return record

if __name__ == "__main__":
    print("=== Amani Voice — Evidence Vault Demo ===\n")
    sample = create_evidence_record(
        survivor_id="SV-4821",
        incident_type="physical",
        location_hint="Nairobi informal settlement",
        voice_duration_sec=47
    )
    routed = route_evidence(sample)
    print(json.dumps(routed, indent=2))
    print(f"\nIntegrity Hash: {routed['integrity_hash'][:16]}...")
