"""
DNS Threat Detector - Production-ready ML-based DNS threat detection

A machine learning system for detecting malicious domains including:
- DGA (Domain Generation Algorithm) domains
- Typosquatting attempts
- Malware C&C domains
- Phishing domains

Performance: 99.68% F1-score, <1ms latency, 100% typosquatting detection
"""

__version__ = "1.0.0"
__author__ = "UMUDGA Project"
__license__ = "MIT"

from .detector import DNS_ThreatDetector, LSTMModel, CharacterTokenizer

__all__ = [
    "DNS_ThreatDetector",
    "LSTMModel",
    "CharacterTokenizer",
    "__version__",
]
