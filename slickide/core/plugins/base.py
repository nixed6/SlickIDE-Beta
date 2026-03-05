"""Base plugin class that all plugins should inherit from."""

from abc import ABC, abstractmethod
from typing import Any, Dict


class Plugin(ABC):
    """Base class for all plugins."""
    
    def __init__(self):
        self.enabled = True
        self._config = {}
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the plugin name."""
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """Return the plugin version."""
        pass
    
    @abstractmethod
    def initialize(self, context: Any) -> None:
        """Initialize the plugin with application context."""
        pass
    
    @abstractmethod
    def shutdown(self) -> None:
        """Clean up plugin resources."""
        pass
    
    def configure(self, config: Dict[str, Any]) -> None:
        """Configure the plugin with settings."""
        self._config = config
    
    def get_config(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self._config.get(key, default)
