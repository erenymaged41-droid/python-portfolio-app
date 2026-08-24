from project import Project
from portfolio import Portfolio

def main():
    my_portfolio = Portfolio(
        owner_name="Noha",
        title="Python Developer",
        bio="Python developer learning OOP and building console software."
    )

    # إضافة البيانات
    my_portfolio.add_skill("Python")
    my_portfolio.add_skill("OOP")
    my_portfolio.add_skill("Git & GitHub")

    p1 = Project("Crowd Funding App", "Console app for project fundraising.", "https://github.com/noha/project1")
    p2 = Project("Library System", "Console system for managing books.", "https://github.com/noha/project2")
    
    my_portfolio.add_project(p1)
    my_portfolio.add_project(p2)

    my_portfolio.add_contact("Email", "noha@example.com")
    my_portfolio.add_contact("LinkedIn", "linkedin.com/in/noha")

    # القائمة التفاعلية
    while True:
        print("\n---------------------------------")
        print(f"   {my_portfolio.owner_name.upper()}'S PORTFOLIO")
        print("---------------------------------")
        print("1. About Me")
        print("2. Skills")
        print("3. Projects")
        print("4. Contact Info")
        print("5. Show All Details")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()

        if choice == "1":
            my_portfolio.show_about()
        elif choice == "2":
            my_portfolio.show_skills()
        elif choice == "3":
            my_portfolio.show_projects()
        elif choice == "4":
            my_portfolio.show_contacts()
        elif choice == "5":
            my_portfolio.show_about()
            my_portfolio.show_skills()
            my_portfolio.show_projects()
            my_portfolio.show_contacts()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid selection, try again.")

if __name__ == "__main__":
    main()
