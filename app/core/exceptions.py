"""Custom exceptions for SAHADEV."""


class SAHADEVError(Exception):
    """Base exception for SAHADEV."""


class ValidationError(SAHADEVError):
    """Raised for invalid intelligence payloads."""


class ExternalServiceError(SAHADEVError):
    """Raised when external providers fail."""


class PredictionError(SAHADEVError):
    """Raised when prediction generation fails."""
