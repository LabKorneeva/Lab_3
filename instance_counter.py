import json
import os

class InstanceCounter:
    _instances = {}
    _filename = "instance_count.json"
    
    def __init__(self):
        class_name = self.__class__.__name__
        if class_name not in InstanceCounter._instances:
            InstanceCounter._instances[class_name] = 0
        InstanceCounter._instances[class_name] += 1
        self._save_to_file()
    
    def __del__(self):
        class_name = self.__class__.__name__
        if class_name in InstanceCounter._instances:
            InstanceCounter._instances[class_name] -= 1
            if InstanceCounter._instances[class_name] <= 0:
                del InstanceCounter._instances[class_name]
            self._save_to_file()
    
    @classmethod
    def get_instance_count(cls, class_name=None):
        if class_name:
            return InstanceCounter._instances.get(class_name, 0)
        return InstanceCounter._instances
    
    @classmethod
    def _save_to_file(cls):
        try:
            with open(cls._filename, 'w') as f:
                json.dump(cls._instances, f, indent=2)
        except Exception as e:
            print(f"Error saving instance count: {e}")
    
    @classmethod
    def load_from_file(cls):
        try:
            if os.path.exists(cls._filename):
                with open(cls._filename, 'r') as f:
                    cls._instances = json.load(f)
        except Exception as e:
            print(f"Error loading instance count: {e}")