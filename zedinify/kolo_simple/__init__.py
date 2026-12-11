from importlib.resources import files

def get_text(filename="example.txt"):
    return files(__package__).joinpath("text_simple", filename).read_text(encoding="utf-8")

def get_image(filename="example.png"):
    return files(__package__).joinpath("image_simple", filename).read_bytes()
