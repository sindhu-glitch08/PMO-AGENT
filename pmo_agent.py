import os
import re


class PMOInputs:
    def __init__(self):
        self.data = {}

    def load_from_files(self, folder_path):
        if not os.path.exists(folder_path):
            raise FileNotFoundError(f"Folder '{folder_path}' not found")

        for file_name in os.listdir(folder_path):
            if file_name.endswith(".txt"):
                file_path = os.path.join(folder_path, file_name)

                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                self.data[file_name] = content

        return self.data


# ---------------- RAID AGENT ----------------
def generate_raid(data):
    raid = {
        "risks": [],
        "issues": [],
        "assumptions": [],
        "dependencies": []
    }

    for file, content in data.items():
        for line in content.split("\n"):
            l = line.lower()

            if "risk" in l:
                raid["risks"].append(line)
            elif "issue" in l:
                raid["issues"].append(line)
            elif "assume" in l:
                raid["assumptions"].append(line)
            elif "depend" in l:
                raid["dependencies"].append(line)

    return raid


# ---------------- CR AGENT ----------------
def generate_cr(data):
    cr_list = []

    for file, content in data.items():
        for line in content.split("\n"):
            if "change" in line.lower():
                cr_list.append(line)

    return cr_list


# ---------------- PLAN AGENT ----------------
def generate_plan(data):
    tasks = []

    for file, content in data.items():
        for line in content.split("\n"):
            if any(word in line.lower() for word in ["will", "plan", "schedule", "deliver"]):
                tasks.append(line)

    return tasks


# ---------------- SAVE OUTPUTS ----------------
def save_outputs(raid, cr, plan):
    os.makedirs("outputs", exist_ok=True)

    # RAID
    with open("outputs/raid.txt", "w", encoding="utf-8") as f:
        for key, values in raid.items():
            f.write(f"\n=== {key.upper()} ===\n")
            for v in values:
                f.write(f"- {v}\n")

    # CR
    with open("outputs/cr.txt", "w", encoding="utf-8") as f:
        for c in cr:
            f.write(f"- {c}\n")

    # PLAN
    with open("outputs/plan.txt", "w", encoding="utf-8") as f:
        for p in plan:
            f.write(f"- {p}\n")


# ---------------- MAIN ----------------
def main():
    print("🚀 PMO Agent Started...\n")

    inputs = PMOInputs()
    data = inputs.load_from_files("inputs")

    print("✅ Files Loaded")

    # Run Agents
    raid = generate_raid(data)
    cr = generate_cr(data)
    plan = generate_plan(data)

    # Save results
    save_outputs(raid, cr, plan)

    print("📁 Outputs generated:")
    print(" - outputs/raid.txt")
    print(" - outputs/cr.txt")
    print(" - outputs/plan.txt")


if __name__ == "__main__":
    main()
