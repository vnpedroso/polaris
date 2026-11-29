from pathlib import Path
from abc import ABC, abstractmethod

class BaseHandler(ABC):

    """A generator to yield files received as input"""

    @abstractmethod
    def accept(self, file: Path) -> bool:
        # concrete implementations of this method will have the logic to filter the target files
        pass 

    def collect(self, files: list[str]):
        """
        Iterates through the input string, turning it into a Path object.
        If the object if a file, it is yielded. If it is a directory, it will
        recursively iterate through it, yielding its files 
        """
        for file in files:
            path = Path(file)

            # path object is either a file or a dir.
            if path.is_file():
                if self.accept(path):
                    yield path

            elif path.is_dir():
                for child in path.rglob("*"):
                    if child.is_file() and self.accept(child):
                        yield child
