"""
Routers package for the Vistaar Ventures FastAPI application.

This module makes the `routers` directory a Python package and
exposes the main router modules for convenient importing.
"""

from . import public, admin, forms

__all__ = ["public", "admin", "forms"]