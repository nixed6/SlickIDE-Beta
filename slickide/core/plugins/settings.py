"""Plugin settings management."""

import json
from pathlib import Path
from typing import Any, Dict, Optional


class PluginSettings:
    """Manages plugin settings with persistence."""
    
    def __init__(self, settings_file: str = "plugin_settings.json"):
        self.settings_file = Path(settings_file)
        self._settings: Dict[str, Dict[str, Any]] = {}
        self.load()
    
    def load(self) -> None:
        """Load settings from file."""
        if self.settings_file.exists():
            try:
                with open(self.settings_file, 'r') as f:
                    self._settings = json.load(f)
            except Exception as e:
                print(f"Error loading settings: {e}")
                self._settings = {}
        else:
            self._settings = {}
    
    def save(self) -> bool:
        """Save settings to file."""
        try:
            self.settings_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.settings_file, 'w') as f:
                json.dump(self._settings, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving settings: {e}")
            return False
    
    def get_plugin_settings(self, plugin_name: str) -> Dict[str, Any]:
        """Get all settings for a plugin."""
        return self._settings.get(plugin_name, {})
    
    def set_plugin_settings(self, plugin_name: str, settings: Dict[str, Any]) -> None:
        """Set all settings for a plugin."""
        self._settings[plugin_name] = settings
        self.save()
    
    def get(self, plugin_name: str, key: str, default: Any = None) -> Any:
        """Get a specific setting for a plugin."""
        return self._settings.get(plugin_name, {}).get(key, default)
    
    def set(self, plugin_name: str, key: str, value: Any) -> None:
        """Set a specific setting for a plugin."""
        if plugin_name not in self._settings:
            self._settings[plugin_name] = {}
        self._settings[plugin_name][key] = value
        self.save()
    
    def delete(self, plugin_name: str, key: Optional[str] = None) -> None:
        """Delete a setting or all settings for a plugin."""
        if key is None:
            # Delete all settings for plugin
            if plugin_name in self._settings:
                del self._settings[plugin_name]
                self.save()
        else:
            # Delete specific setting
            if plugin_name in self._settings and key in self._settings[plugin_name]:
                del self._settings[plugin_name][key]
                self.save()
    
    def has_plugin(self, plugin_name: str) -> bool:
        """Check if plugin has any settings."""
        return plugin_name in self._settings
    
    def list_plugins(self) -> list:
        """List all plugins with settings."""
        return list(self._settings.keys())
