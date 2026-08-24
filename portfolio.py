class Portfolio:
    def __init__(self, owner_name, title, bio):
        self.owner_name = owner_name
        self.title = title
        self.bio = bio
        self.skills = []
        self.projects = []
        self.contacts = {}

    def add_skill(self, skill):
        self.skills.append(skill)

    def add_project(self, project):
        self.projects.append(project)

    def add_contact(self, platform, detail):
        self.contacts[platform] = detail

    def show_about(self):
        print("\n=== About Me ===")
        print(f"Name: {self.owner_name}")
        print(f"Title: {self.title}")
        print(f"Bio: {self.bio}")

    def show_skills(self):
        print("\n=== Skills ===")
        for skill in self.skills:
            print(f"- {skill}")

    def show_projects(self):
        print("\n=== Projects ===")
        for proj in self.projects:
            proj.display()

    def show_contacts(self):
        print("\n=== Contact Info ===")
        for platform, detail in self.contacts.items():
            print(f"- {platform}: {detail}")
