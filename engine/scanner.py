import json
import yaml
import os

class Scanner:
    """Handles loading of configuration and log files."""

    @staticmethod
    def load_config(config_path):
        """Loads a JSON or YAML configuration file."""
        try:
            with open(config_path, 'r') as f:
                if config_path.endswith('.json'):
                    return json.load(f)
                elif config_path.endswith(('.yaml', '.yml')):
                    return yaml.safe_load(f)
                else:
                    raise ValueError("Unsupported config file format. Use .json or .yaml")
        except Exception as e:
            print(f"Error loading config: {e}")
            return {}

    @staticmethod
    def load_logs(log_path):
        """Reads log files as a list of lines."""
        try:
            with open(log_path, 'r') as f:
                return f.readlines()
        except Exception as e:
            print(f"Error loading logs: {e}")
            return []
