
from pathlib import Path

# Exact folder containing your Python scripts
python_folder = Path(
    r"C:\Users\user\OneDrive\Documents\Data Analyst\Projects\Supply_Chain_Analytics\Python_Analysis"
)

# Output file
output_file = Path("All_Python_Scripts.txt")

# Find all Python files, including files in subfolders
python_files = sorted(python_folder.rglob("*.py"))

with output_file.open("w", encoding="utf-8") as output:
    for file in python_files:
        output.write(f"\n\n{'=' * 60}\n")
        output.write(f"FILE: {file.relative_to(python_folder)}\n")
        output.write(f"{'=' * 60}\n\n")
        output.write(file.read_text(encoding="utf-8"))
        output.write("\n")

print(f"Combined {len(python_files)} Python files.")
print(f"Saved to: {output_file.resolve()}")
