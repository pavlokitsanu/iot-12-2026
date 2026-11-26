from __future__ import annotations

from typing import List, Union


class File:
    def __init__(self, name: str, extension: str, size: int) -> None:
        self._name = name
        self._extension = extension
        self._size = size
        print(f"Створено файл {self.full_name}")

    @property
    def name(self) -> str:
        return self._name

    @property
    def extension(self) -> str:
        return self._extension

    @property
    def size(self) -> int:
        return self._size

    @property
    def full_name(self) -> str:
        return f"{self._name}.{self._extension}"

    def print_tree(self, indent: int = 0) -> None:
        print("    " * indent + f"- {self.full_name} ({self._size} КБ)")

    def longest_path(self, path: str = "") -> str:
        return path + self.full_name


class Folder:
    def __init__(self, name: str) -> None:
        self._name = name
        self._items: List[FileSystemItem] = []
        print(f"Створено папку {self._name}")

    @property
    def name(self) -> str:
        return self._name

    @property
    def items(self) -> List[FileSystemItem]:
        return list(self._items)

    def add(self, item: FileSystemItem) -> None:
        self._items.append(item)

    def remove(self, item: FileSystemItem) -> None:
        self._items.remove(item)
        kind = "файл" if isinstance(item, File) else "папку"
        item_name = item.full_name if isinstance(item, File) else item.name
        print(f"Видалено {kind} {item_name}")

    def print_tree(self, indent: int = 0) -> None:
        print("    " * indent + f"+ {self._name}/")
        for item in self._items:
            item.print_tree(indent + 1)

    def longest_path(self, path: str = "") -> str:
        path += self._name + "/"
        best = path
        for item in self._items:
            candidate = item.longest_path(path)
            if len(candidate) > len(best):
                best = candidate
        return best


FileSystemItem = Union[File, Folder]


def main() -> None:
    root = Folder("root")
    docs = Folder("Documents")
    work = Folder("Work")
    pics = Folder("Pictures")

    root.add(docs)
    root.add(pics)
    docs.add(work)

    work.add(File("report", "pdf", 2450))
    work.add(File("budget", "xlsx", 380))
    docs.add(File("resume", "docx", 95))
    pics.add(File("photo", "jpg", 3200))
    root.add(File("readme", "txt", 2))

    print("\nДерево файлів:")
    root.print_tree()

    print("\nНайдовший шлях:", root.longest_path())

    print("\nВидаляємо папку Pictures:")
    root.remove(pics)
    root.print_tree()

    print("\nНовий об'єкт Folder:")
    my_folder = Folder("MyFolder")
    my_folder.add(File("notes", "txt", 12))
    my_folder.add(File("song", "mp3", 4500))
    my_folder.add(File("image", "png", 780))

    print("\nІмена всіх об'єктів у папці:")
    for item in my_folder.items:
        print(item.full_name if isinstance(item, File) else item.name)

    print("\nЗавершення програми:")


if __name__ == "__main__":
    main()
