"""Plugin manager for loading and managing plugins."""

import importlib
import importlib.util
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from .base import Plugin


class PluginManager:
    """Manages plugin lifecycle and registration."""
    
    def __init__(self):
        self._plugins: Dict[str, Plugin] = {}
        self._plugin_dirs: List[Path] = []
    
    def add_plugin_directory(self, directory: str) -> None:
        """Add a directory to search for plugins."""
        path = Path(directory)
        if path.exists() and path.is_dir():
            self._plugin_dirs.append(path)
    
    def discover_plugins(self) -> List[str]:
        """Discover available plugins in registered directories."""
        discovered = []
        
        for plugin_dir in self._plugin_dirs:
            for item in plugin_dir.iterdir():
                if item.is_file() and item.suffix == '.py' and item.stem != '__init__':
                    discovered.append(item.stem)
                elif item.is_dir() and (item / '__init__.py').exists():
                    discovered.append(item.name)
        
        return discovered
    
    def load_plugin(self, plugin_name: str, plugin_path: Optional[str] = None) -> bool:
        """Load a plugin by name or path."""
        try:
            if plugin_path:
                spec = importlib.util.spec_from_file_location(plugin_name, plugin_path)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    sys.modules[plugin_name] = module
                    spec.loader.exec_module(module)
                else:
                    return False
            else:
                # Try to find in plugin directories
                for plugin_dir in self._plugin_dirs:
                    module_path = plugin_dir / f"{plugin_name}.py"
                    package_path = plugin_dir / plugin_name / "__init__.py"
                    
                    if module_path.exists():
                        spec = importlib.util.spec_from_file_location(plugin_name, module_path)
                    elif package_path.exists():
                        spec = importlib.util.spec_from_file_location(plugin_name, package_path)
                    else:
                        continue
                    
                    if spec and spec.loader:
                        module = importlib.util.module_from_spec(spec)
                        sys.modules[plugin_name] = module
                        spec.loader.exec_module(module)
                        break
                else:
                    return False
            
            # Find Plugin subclass in module
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if (isinstance(attr, type) and 
                    issubclass(attr, Plugin) and 
                    attr is not Plugin):
                    plugin_instance = attr()
                    self._plugins[plugin_instance.name] = plugin_instance
                    return True
            
            return False
            
        except Exception as e:
            print(f"Error loading plugin {plugin_name}: {e}")
            return False
    
    def initialize_plugin(self, plugin_name: str, context: Any) -> bool:
        """Initialize a loaded plugin."""
        plugin = self._plugins.get(plugin_name)
        if plugin:
            try:
                plugin.initialize(context)
                return True
            except Exception as e:
                print(f"Error initializing plugin {plugin_name}: {e}")
                return False
        return False
    
    def shutdown_plugin(self, plugin_name: str) -> bool:
        """Shutdown a plugin."""
        plugin = self._plugins.get(plugin_name)
        if plugin:
            try:
                plugin.shutdown()
                return True
            except Exception as e:
                print(f"Error shutting down plugin {plugin_name}: {e}")
                return False
        return False
    
    def get_plugin(self, plugin_name: str) -> Optional[Plugin]:
        """Get a plugin instance by name."""
        return self._plugins.get(plugin_name)
    
    def list_plugins(self) -> List[str]:
        """List all loaded plugin names."""
        return list(self._plugins.keys())
    
    def unload_plugin(self, plugin_name: str) -> bool:
        """Unload a plugin."""
        if plugin_name in self._plugins:
            self.shutdown_plugin(plugin_name)
            del self._plugins[plugin_name]
            return True
        return False
