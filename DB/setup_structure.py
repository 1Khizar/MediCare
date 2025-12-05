import os

# Base project folder
base_dir = "patient_registration_system_flask"

# Define the structure
structure = {
    "": ["app.py", "config.py", "requirements.txt"],
    "static/css": ["style.css"],
    "static/js": ["scripts.js"],
    "templates": ["base.html", "home.html"],
    "templates/patients": ["list.html", "add_edit.html", "view.html"],
    "templates/doctors": ["list.html", "add_edit.html", "view.html"],
    "templates/appointments": ["list.html", "add_edit.html", "view.html"],
    "templates/payments": ["list.html", "add_edit.html", "view.html"],
    "templates/admins": ["list.html", "add_edit.html", "view.html"],
    "templates/schedules": ["list.html", "add_edit.html", "view.html"]
}

# Create folders and files
for folder, files in structure.items():
    folder_path = os.path.join(base_dir, folder)
    os.makedirs(folder_path, exist_ok=True)
    for file in files:
        file_path = os.path.join(folder_path, file)
        with open(file_path, "w") as f:
            f.write("")  # empty file

print("✅ Project structure created successfully!")
