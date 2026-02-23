import os
import importlib.util

class Instructions:

    values : object = {}
    
    def __init__(self) -> None:
        modules = self.import_instructions("assets/instruction")
        self.create_instruction_class(modules)
    
    def import_instructions(self, directory):
        modules = []
        for filename in os.listdir(directory):
            if filename.endswith('.py'):
                module_name = filename[:-3]
                module_path = os.path.join(directory, filename)
                spec = importlib.util.spec_from_file_location(module_name, module_path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                modules.append(module)
                # print(f'instruction {module_name} chargé')
                
        return modules

    def create_instruction_class(self, modules):
        for module in modules:
            for attribute_name in dir(module):
                attribute = getattr(module, attribute_name)
                if callable(attribute) and hasattr(attribute, 'run'):
                    self.values[attribute_name] = attribute()

    def execute(self, id : int, card) -> bool:
        for instruction in self.values.values():
            if id == instruction.CODE:
                if card.logged == instruction.NEED_LOGGED:
                    instruction.run(True)
                    return True
                
        return False
    
    def executeByName(self, name : str):
        return self.values[name].run()