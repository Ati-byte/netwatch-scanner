"""Custom exceptions for network-scanner input and runtime errors."""


class ScannerError(Exception):
    """Base scanner exception."""


class TargetParseError(ScannerError):
    """Raised when target input cannot be parsed."""


class PortParseError(ScannerError):
    """Raised when port input cannot be parsed."""
