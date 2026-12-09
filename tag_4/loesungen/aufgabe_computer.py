class Processor:
    def __init__(self, manufacturer, cores):
        self.manufacturer = manufacturer
        self.cores = cores

    def show_info(self):
        print(f"Prozessor: {self.manufacturer}")
        print(f"Kerne: {self.cores}")


class Computer:
    def __init__(self, name, processor):
        self.name = name
        self.processor = processor

    def show_info(self):
        print(f"Computer: {self.name}")
        self.processor.show_info()

    def upgrade_processor(self, processor):
        self.processor = processor


processor = Processor("Intel", 4)
computer = Computer("Office-PC", processor)

computer.show_info()

print()

new_processor = Processor("AMD", 8)
computer.upgrade_processor(new_processor)

computer.show_info()
