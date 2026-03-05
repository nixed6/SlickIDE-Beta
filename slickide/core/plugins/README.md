# Plugin System Documentation

This directory contains the plugin system for the application. Plugins allow you to extend functionality without modifying core code.

## Creating a Plugin

### 1. Basic Structure

Create a new Python file in the `core/plugins` directory and inherit from the `Plugin` base class:

```python
from core.plugins import Plugin

class MyPlugin(Plugin):
    @property
    def name(self) -> str:
        return "my_plugin"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    def initialize(self, context) -> None:
        """Called when the plugin is loaded."""
        self.context = context
        # Your initialization code here
    
    def shutdown(self) -> None:
        """Called when the plugin is unloaded."""
        # Cleanup code here
        pass
```

### 2. Required Methods

Every plugin must implement these abstract methods:

- `name` - Property returning the plugin's unique identifier
- `version` - Property returning the plugin's version string
- `initialize(context)` - Called when plugin loads, receives app context
- `shutdown()` - Called when plugin unloads, cleanup resources here

### 3. Optional Features

#### Configuration

Use the built-in configuration system:

```python
def initialize(self, context) -> None:
    # Configure the plugin
    self.configure({
        'setting1': 'value1',
        'setting2': 42
    })
    
    # Access configuration
    value = self.get_config('setting1', default='default_value')
```

#### Enable/Disable

Plugins have an `enabled` property you can check:

```python
if self.enabled:
    # Do something
    pass
```

### 4. Using the Plugin Manager

```python
from core.plugins import PluginManager

# Create manager
manager = PluginManager()

# Add plugin directory
manager.add_plugin_directory('core/plugins')

# Discover available plugins
plugins = manager.discover_plugins()

# Load a plugin
manager.load_plugin('my_plugin')

# Initialize with app context
manager.initialize_plugin('my_plugin', app_context)

# Get plugin instance
plugin = manager.get_plugin('my_plugin')

# Call plugin methods
plugin.some_method()

# Unload when done
manager.unload_plugin('my_plugin')
```

## Example Plugin

See `example_plugin.py` for a complete working example.

## Best Practices

1. Keep plugins focused on a single responsibility
2. Handle errors gracefully in `initialize()` and `shutdown()`
3. Clean up resources (files, connections, etc.) in `shutdown()`
4. Use the configuration system for plugin settings
5. Document your plugin's public methods and configuration options
6. Test your plugin independently before integration

## Plugin Lifecycle

1. **Discovery** - Manager scans plugin directories
2. **Loading** - Plugin module is imported
3. **Initialization** - `initialize()` is called with app context
4. **Active** - Plugin methods can be called
5. **Shutdown** - `shutdown()` is called for cleanup
6. **Unload** - Plugin is removed from manager

## Troubleshooting

- Ensure your plugin file is in a registered plugin directory
- Check that your class inherits from `Plugin`
- Verify all abstract methods are implemented
- Look for error messages in console output during load/initialize
