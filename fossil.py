class Fossil:
    def __init__(self, name=""):
        self.id = 0
        self.name = name
        self.state = "found"

    def __repr__(self):
        return f"Fossil(id={self.id}, name={self.name!r}, state={self.state!r})"
