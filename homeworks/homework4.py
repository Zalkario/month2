from abc import ABC, abstractmethod


class File(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass


class TextFile(File):
    def __init__(self, name, text):
        super().__init__(name)
        self.text = text

    def open(self):
        print(f"Открываю текстовый файл {self.name}")
        print(self.text)

    def get_file_info(self):
        print(f"Текстовый файл: {self.name}, символов: {len(self.text)}")


class ImageFile(File):
    def __init__(self, name, size):
        super().__init__(name)
        self.size = size

    def open(self):
        print(f"Открываю картинку {self.name}")
        print(" /\\_/\\")
        print("( o.o )")
        print(" > ^ <")

    def get_file_info(self):
        print(f"Картинка: {self.name}, размер: {self.size}")


class AudioFile(File):
    def __init__(self, name, duration):
        super().__init__(name)
        self.duration = duration

    def open(self):
        print(f"Воспроизводится аудио {self.name}...")

    def get_file_info(self):
        print(f"Аудио: {self.name}, длительность: {self.duration}")


class VideoFile(File):
    def __init__(self, name, quality):
        super().__init__(name)
        self.quality = quality

    def open(self):
        print(f"Запускается видео {self.name}...")

    def get_file_info(self):
        print(f"Видео: {self.name}, качество: {self.quality}")


files = [
    TextFile("notes.txt", "Привет, это мой текстовый файл"),
    ImageFile("cat.png", "1920x1080"),
    AudioFile("song.mp3", "3:45"),
    VideoFile("movie.mp4", "1080p")
]

for file in files:
    file.open()
    file.get_file_info()
    print()


try:
    file = File("test")
except TypeError as error:
    print("Ошибка:", error)

print()


class ArchiveFile(File):
    def open(self):
        print(f"Распаковываю архив {self.name}")


try:
    archive = ArchiveFile("data.zip")
except TypeError as error:
    print("Ошибка:", error)