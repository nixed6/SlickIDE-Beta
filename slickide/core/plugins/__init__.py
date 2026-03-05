"""Plugin system for the application."""

from .manager import PluginManager
from .base import Plugin
from .settings import PluginSettings

__all__ = ['PluginManager', 'Plugin', 'PluginSettings']
