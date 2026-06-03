"""
Plugin system for extending chatbot functionality.
"""

from typing import Callable, Dict, List, Any, Optional
from abc import ABC, abstractmethod
import json
from datetime import datetime


class Plugin(ABC):
    """
    Base class for chatbot plugins.
    """
    
    def __init__(self, name: str, version: str = "1.0.0"):
        self.name = name
        self.version = version
        self.enabled = True
    
    @abstractmethod
    def execute(self, *args, **kwargs) -> Any:
        """
        Execute plugin functionality.
        """
        pass
    
    def get_info(self) -> Dict[str, str]:
        """
        Get plugin information.
        
        Returns:
            Plugin info dictionary
        """
        return {
            "name": self.name,
            "version": self.version,
            "enabled": self.enabled
        }


class WebSearchPlugin(Plugin):
    """
    Plugin for web search functionality.
    """
    
    def __init__(self):
        super().__init__("Web Search", "1.0.0")
    
    def execute(self, query: str) -> Dict[str, Any]:
        """
        Execute web search.
        
        Args:
            query: Search query
            
        Returns:
            Search results
        """
        # Placeholder for actual web search implementation
        return {
            "query": query,
            "results": [],
            "status": "Search functionality would be implemented with external API"
        }


class CodeExecutionPlugin(Plugin):
    """
    Plugin for code execution.
    """
    
    def __init__(self):
        super().__init__("Code Execution", "1.0.0")
    
    def execute(self, code: str, language: str = "python") -> Dict[str, Any]:
        """
        Execute code safely.
        
        Args:
            code: Code to execute
            language: Programming language
            
        Returns:
            Execution results
        """
        return {
            "code": code,
            "language": language,
            "status": "Code execution would be implemented with sandbox environment"
        }


class FileHandlerPlugin(Plugin):
    """
    Plugin for file handling.
    """
    
    def __init__(self):
        super().__init__("File Handler", "1.0.0")
    
    def execute(self, action: str, filepath: str, content: Optional[str] = None) -> Dict[str, Any]:
        """
        Handle file operations.
        
        Args:
            action: Action type (read, write, delete)
            filepath: File path
            content: File content (for write)
            
        Returns:
            Operation results
        """
        return {
            "action": action,
            "filepath": filepath,
            "status": "File operations would be implemented with proper security"
        }


class PluginManager:
    """
    Manages all plugins.
    """
    
    def __init__(self):
        self.plugins: Dict[str, Plugin] = {}
        self.hooks: Dict[str, List[Callable]] = {}
    
    def register_plugin(self, plugin: Plugin) -> bool:
        """
        Register a plugin.
        
        Args:
            plugin: Plugin instance
            
        Returns:
            True if registered successfully
        """
        if plugin.name not in self.plugins:
            self.plugins[plugin.name] = plugin
            return True
        return False
    
    def unregister_plugin(self, plugin_name: str) -> bool:
        """
        Unregister a plugin.
        
        Args:
            plugin_name: Plugin name
            
        Returns:
            True if unregistered
        """
        if plugin_name in self.plugins:
            del self.plugins[plugin_name]
            return True
        return False
    
    def get_plugin(self, plugin_name: str) -> Optional[Plugin]:
        """
        Get a plugin by name.
        
        Args:
            plugin_name: Plugin name
            
        Returns:
            Plugin or None
        """
        return self.plugins.get(plugin_name)
    
    def enable_plugin(self, plugin_name: str) -> bool:
        """
        Enable a plugin.
        
        Args:
            plugin_name: Plugin name
            
        Returns:
            True if enabled
        """
        plugin = self.get_plugin(plugin_name)
        if plugin:
            plugin.enabled = True
            return True
        return False
    
    def disable_plugin(self, plugin_name: str) -> bool:
        """
        Disable a plugin.
        
        Args:
            plugin_name: Plugin name
            
        Returns:
            True if disabled
        """
        plugin = self.get_plugin(plugin_name)
        if plugin:
            plugin.enabled = False
            return True
        return False
    
    def execute_plugin(self, plugin_name: str, *args, **kwargs) -> Optional[Any]:
        """
        Execute a plugin.
        
        Args:
            plugin_name: Plugin name
            *args: Plugin arguments
            **kwargs: Plugin keyword arguments
            
        Returns:
            Plugin execution result
        """
        plugin = self.get_plugin(plugin_name)
        if plugin and plugin.enabled:
            return plugin.execute(*args, **kwargs)
        return None
    
    def register_hook(self, hook_name: str, callback: Callable) -> None:
        """
        Register a hook callback.
        
        Args:
            hook_name: Hook name
            callback: Callback function
        """
        if hook_name not in self.hooks:
            self.hooks[hook_name] = []
        self.hooks[hook_name].append(callback)
    
    def trigger_hook(self, hook_name: str, *args, **kwargs) -> List[Any]:
        """
        Trigger a hook.
        
        Args:
            hook_name: Hook name
            *args: Hook arguments
            **kwargs: Hook keyword arguments
            
        Returns:
            List of callback results
        """
        results = []
        for callback in self.hooks.get(hook_name, []):
            results.append(callback(*args, **kwargs))
        return results
    
    def list_plugins(self) -> List[Dict[str, Any]]:
        """
        List all plugins.
        
        Returns:
            List of plugin info dictionaries
        """
        return [plugin.get_info() for plugin in self.plugins.values()]
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get plugin system statistics.
        
        Returns:
            Statistics dictionary
        """
        enabled_count = sum(1 for p in self.plugins.values() if p.enabled)
        
        return {
            "total_plugins": len(self.plugins),
            "enabled_plugins": enabled_count,
            "disabled_plugins": len(self.plugins) - enabled_count,
            "registered_hooks": len(self.hooks),
            "plugins": self.list_plugins()
        }
