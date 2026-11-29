# Program: CV Builder
# Purpose: Collects personal details, qualifications, work experience,
#          professional development, and skills, prints a formatted CV
#          on screen, and saves a copy to a text file.

INDENT = "    "


# Helper Function 1: Creates and returns a new empty dictionary
def make_empty_dictionary():
    return {}


# Helper Function 2: Collects Personal Information and returns a dictionary
def get_personal_info():
    print("--- Step 1: Personal Information ---")
    personal_info = make_empty_dictionary()

    name = input("Enter your full name: ").strip().title()
    personal_info["Name"] = name

    father_name = input("Enter your father's name: ").strip().title()
    personal_info["Father's Name"] = father_name

    dob = input("Enter your date of birth (e.g., dd-mm-yyyy): ").strip()
    personal_info["Date of Birth"] = dob

    cnic = input("Enter your CNIC / National ID (e.g., 00000-0000000-0): ").strip()
    personal_info["CNIC"] = cnic

    phone = input("Enter your contact number (e.g., +92-300-0000000): ").strip()
    personal_info["Contact Number"] = phone

    email = input("Enter your email address: ").strip().lower()
    personal_info["Email Address"] = email

    print()
    return personal_info


# Helper Function 3: Collects Academic Qualifications and returns a list of dictionaries
def get_qualifications():
    print("--- Step 2: Academic Qualifications ---")
    qualifications = []

    qualification = input("Enter qualification/degree (or press Enter to finish): ").strip()
    while qualification != "":
        institution = input("Enter the name of the institution: ").strip()
        year = input("Enter the year of completion (yyyy): ").strip()

        entry = {
            "Qualification": qualification.title(),
            "Institution": institution.title(),
            "Year": year,
        }
        qualifications.append(entry)
        print()

        qualification = input("Enter next qualification/degree (or press Enter to finish): ").strip()

    print()
    return qualifications


# Helper Function 4: Collects Work Experience and returns a list of dictionaries
def get_experiences():
    print("--- Step 3: Work Experience (Latest First) ---")
    experiences = []

    job_title = input("Enter job title (or press Enter to finish): ").strip()
    while job_title != "":
        organization = input("Enter the name of the organization: ").strip()
        period = input("Enter employment period (e.g., 2020 to Present): ").strip()

        entry = {
            "Job Title": job_title.title(),
            "Organization": organization.title(),
            "Period": period,
        }
        experiences.append(entry)
        print()

        job_title = input("Enter next job title (or press Enter to finish): ").strip()

    print()
    return experiences


# Helper Function 5: Collects Professional Development Courses and returns a list of dictionaries
def get_professional_development():
    print("--- Step 4: Professional Development & Training (Latest First) ---")
    professional_development = []

    course_title = input("Enter course or training title (or press Enter to finish): ").strip()
    while course_title != "":
        institution = input("Enter the training institution or organizer: ").strip()
        year = input("Enter course year (e.g., 2024): ").strip()

        entry = {
            "Course Title": course_title.title(),
            "Institution": institution.title(),
            "Year": year,
        }
        professional_development.append(entry)
        print()

        course_title = input("Enter next course or training title (or press Enter to finish): ").strip()

    print()
    return professional_development


# Helper Function 6: Collects Professional Skills and returns a list of dictionaries
def get_professional_skills():
    print("--- Step 5: Professional Skills ---")
    professional_skills = []

    skill = input("Enter a professional skill (or press Enter to finish): ").strip()
    while skill != "":
        exp_level = input(
            "Enter proficiency level (Expert / Highly Experienced / Sufficiently Experienced): "
        ).strip()
        no_of_years = input("Enter years of experience in this skill: ").strip()

        entry = {
            "Skill Name": skill.title(),
            "Level of Experience": exp_level.title(),
            "Years of Experience": no_of_years,
        }
        professional_skills.append(entry)
        print()

        skill = input("Enter next professional skill (or press Enter to finish): ").strip()

    print()
    return professional_skills


# Helper Function 7: Prints any list-of-dictionaries CV section cleanly on screen
def print_section(title, items_list):
    if len(items_list) > 0:
        print("=" * 50)
        print(title.upper())
        print("=" * 50)
        for item in items_list:
            for key, value in item.items():
                print(f"{INDENT}{key:<22} : {value}")
            print()  # Blank line separating each record


# Helper Function 8: Prints the complete formatted Curriculum Vitae on screen
def print_cv(personal_info, qualifications, experiences, professional_development, professional_skills):
    print("\n" + "*" * 50)
    print("CURRICULUM VITAE".center(50))
    print("*" * 50 + "\n")

    print("=" * 50)
    print("PERSONAL INFORMATION")
    print("=" * 50)
    for key, value in personal_info.items():
        print(f"{INDENT}{key:<22} : {value}")
    print()

    print_section("Academic Qualifications", qualifications)
    print_section("Work Experience", experiences)
    print_section("Professional Development", professional_development)
    print_section("Professional Skills", professional_skills)

    print("*" * 50)
    print("Thank you for using CV Builder!".center(50))
    print("*" * 50)


# Helper Function 9: Saves the formatted Curriculum Vitae to a text file
def save_cv_to_file(personal_info, qualifications, experiences, professional_development, professional_skills):
    raw_name = personal_info.get("Name", "").strip()
    safe_name = raw_name.replace(" ", "_") if raw_name else "my"
    filename = f"{safe_name}_CV.txt"

    def write_section(file_obj, title, items_list):
        if len(items_list) > 0:
            file_obj.write("=" * 50 + "\n")
            file_obj.write(title.upper() + "\n")
            file_obj.write("=" * 50 + "\n")
            for item in items_list:
                for key, value in item.items():
                    file_obj.write(f"{INDENT}{key:<22} : {value}\n")
                file_obj.write("\n")

    with open(filename, "w", encoding="utf-8") as file:
        file.write("*" * 50 + "\n")
        file.write("CURRICULUM VITAE".center(50) + "\n")
        file.write("*" * 50 + "\n\n")

        file.write("=" * 50 + "\n")
        file.write("PERSONAL INFORMATION\n")
        file.write("=" * 50 + "\n")
        for key, value in personal_info.items():
            file.write(f"{INDENT}{key:<22} : {value}\n")
        file.write("\n")

        write_section(file, "Academic Qualifications", qualifications)
        write_section(file, "Work Experience", experiences)
        write_section(file, "Professional Development", professional_development)
        write_section(file, "Professional Skills", professional_skills)

    print(f"\nCV successfully saved to '{filename}'!")


# Main Function: Coordinates the program from start to finish
def main():
    print("Welcome to CV Builder!\n")

    personal_info = get_personal_info()
    qualifications = get_qualifications()
    experiences = get_experiences()
    professional_development = get_professional_development()
    professional_skills = get_professional_skills()

    print_cv(
        personal_info,
        qualifications,
        experiences,
        professional_development,
        professional_skills,
    )

    save_cv_to_file(
        personal_info,
        qualifications,
        experiences,
        professional_development,
        professional_skills,
    )


if __name__ == "__main__":
    main()
