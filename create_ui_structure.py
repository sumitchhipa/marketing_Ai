from pathlib import Path

folders = [

    "web",

    "templates",

    "static"

]

files = {

    "web/app.py": "",

    "templates/dashboard.html": "",

    "static/style.css": ""

}


print("\nCreating folders...\n")

for folder in folders:

    Path(folder).mkdir(

        parents=True,

        exist_ok=True

    )

    print(f"✅ {folder}")


print("\nCreating files...\n")

for file_path, content in files.items():

    path = Path(file_path)

    path.write_text(

        content,

        encoding="utf-8"

    )

    print(f"✅ {file_path}")


print("\n🚀 UI Structure Created Successfully")

