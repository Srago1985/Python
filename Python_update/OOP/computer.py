class Computer:
    def __init__(self, cpu, ram, ssd, videocard):
        self.cpu = cpu
        self.ram = ram
        self.ssd = ssd
        self.videocard = videocard

    def __str__(self):
        return f"CPU: {self.cpu}, RAM: {self.ram}, SSD: {self.ssd}, Videocard: {self.videocard}"

    def is_windows11_compatible(self):
        # Assuming a computer is Windows 11 compatible if it has at least 4GB RAM and an SSD
        return self.ram >= 4 and self.ssd >= 64

class Monoblock(Computer):
    def __init__(self, cpu, ram, ssd, videocard, screen_size, screen_resolution):
        super().__init__(cpu, ram, ssd, videocard)
        self.screen_size = screen_size
        self.screen_resolution = screen_resolution

    def __str__(self):
        return f"{super().__str__()}, Screen Size: {self.screen_size}, Screen Resolution: {self.screen_resolution}"