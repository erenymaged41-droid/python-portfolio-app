class Project:
    def __init__(self, name, description, link):
        self.name = name
        self.description = description
        self.link = link

    def display(self):
        print(f"\n- Project: {self.name}")
        print(f"  Details: {self.description}")
        print(f"  Link: {self.link}")
