# Proxy 
class RealImage:
    def __init__(self, filename):
        self.filename = filename
        print(f"Загрузка изображения: {filename}")

    def display(self):
        print(f"Отображение: {self.filename}")


class ImageProxy:
    def __init__(self, filename):
        self.filename = filename
        self.image = None

    def display(self):
        if self.image is None:
            self.image = RealImage(self.filename)
        self.image.display()


# Bridge 
class TV:
    def turn_on(self):
        print("Телевизор включён")

    def set_volume(self, volume):
        print(f"Громкость телевизора: {volume}")


class Radio:
    def turn_on(self):
        print("Радио включено")

    def set_volume(self, volume):
        print(f"Громкость радио: {volume}")


class RemoteControl:
    def __init__(self, device):
        self.device = device

    def turn_on(self):
        self.device.turn_on()


class AdvancedRemoteControl(RemoteControl):
    def mute(self):
        self.device.set_volume(0)


# Adapter 
class OldPrinter:
    def print_text(self, text):
        print(f"Печать: {text}")


class PrinterAdapter:
    def __init__(self, printer):
        self.printer = printer

    def print_document(self, document):
        self.printer.print_text(document)


# Проверка работы паттернов
if __name__ == "__main__":
    print("Proxy:")
    image = ImageProxy("photo.jpg")
    image.display()
    image.display()

    print("\nBridge:")
    remote = RemoteControl(TV())
    remote.turn_on()

    advanced = AdvancedRemoteControl(Radio())
    advanced.turn_on()
    advanced.mute()

    print("\nAdapter:")
    printer = PrinterAdapter(OldPrinter())
    printer.print_document("Документ")