"""Example plugin demonstrating the plugin system."""

from .base import Plugin


class ExamplePlugin(Plugin):
    """A simple example plugin."""
    
    @property
    def name(self) -> str:
        return "example_plugin"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    def initialize(self, context) -> None:
        """Initialize the plugin."""
        print(f"{self.name} v{self.version} initialized")
        self.context = context
    
    def shutdown(self) -> None:
        """Clean up resources."""
        print(f"{self.name} shutting down")
    
    def do_something(self) -> str:
        """Example plugin method."""
        return f"Hello from {self.name}!"
