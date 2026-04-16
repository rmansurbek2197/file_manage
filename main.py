class File:
    def __init__(self, name, size, ftype):
        self.name = name
        self.size = size
        self.ftype = ftype


class FileSystem:
    def __init__(self, limit=1000):
        self.files = []
        self.limit = limit

    def total_size(self):
        return sum(f.size for f in self.files)

    def upload(self, file):
        if self.total_size() + file.size > self.limit:
            return "Storage full"
        self.files.append(file)
        return f"{file.name} uploaded"

    def delete(self, name):
        self.files = [f for f in self.files if f.name != name]

    def search(self, name):
        return [f for f in self.files if name in f.name]

    def list_files(self):
        return [(f.name, f.size, f.ftype) for f in self.files]


fs = FileSystem(limit=500)

fs.upload(File("doc1", 100, "pdf"))
fs.upload(File("image1", 200, "png"))

print(fs.list_files())
