# instance_counter.py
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
        InstanceCounter.save()
    
    def __del__(self):
        class_name = self.__class__.__name__
        if class_name in InstanceCounter._instances:
            InstanceCounter._instances[class_name] -= 1
            if InstanceCounter._instances[class_name] <= 0:
                del InstanceCounter._instances[class_name]
            InstanceCounter.save()
    
    @classmethod
    def get_instance_count(cls, class_name=None):
        if class_name:
            return InstanceCounter._instances.get(class_name, 0)
        return InstanceCounter._instances.copy()
    
    @classmethod
    def save(cls):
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
                    data = json.load(f)
                    cls._instances = {k: int(v) for k, v in data.items()}
        except Exception as e:
            print(f"Error loading instance count: {e}")