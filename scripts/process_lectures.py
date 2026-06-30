import os
import json
import re

V_DIR = "/app/scripts/Vorlesungsfiles"

data = {}

def extract_cheat_sheet(content):
    # Extremely basic heuristic: extract any block of # comment lines at the beginning or scattered
    # Also extract actual code lines as reference
    # But let's build something generic for cheat sheet
    lines = content.split('\n')
    cheat_lines = []

    for line in lines:
        sline = line.strip()
        # skip tasks
        if sline.startswith("# Task"):
            break
        # grab definition comments
        if sline.startswith("#") and len(sline)>1:
            cheat_lines.append(sline)

    return "\n".join(cheat_lines[:20]) # First 20 informative lines

# Keep track of all # Task lines and the lines following them until an empty line
for filename in os.listdir(V_DIR):
    if filename.startswith("vorlesung") and filename.endswith(".py"):
        try:
            v_num = int(re.search(r'\d+', filename).group())
        except AttributeError:
            continue

        with open(os.path.join(V_DIR, filename), "r", encoding="utf-8") as f:
            content = f.read()

        lines = content.split('\n')
        tasks = []
        current_task = []
        in_task = False

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("# Task"):
                if current_task:
                    tasks.append("\n".join(current_task))
                current_task = [stripped.lstrip("# ").strip()]
                in_task = True
            elif in_task:
                if stripped.startswith("#"):
                    current_task.append(stripped.lstrip("# ").strip())
                elif stripped == "":
                    # end of task description
                    tasks.append("\n".join(current_task))
                    current_task = []
                    in_task = False
                else:
                    # sometimes there's no empty line between task and code
                    # so if it's not a comment and not empty, task desc is over
                    tasks.append("\n".join(current_task))
                    current_task = []
                    in_task = False

        if current_task:
             tasks.append("\n".join(current_task))

        # Build cheat sheet by taking everything that is not task and formatting it
        # Actually, let's keep the raw python as content, and let the page render it in a code block.
        # But we also add tasks separately
        data[str(v_num)] = {
            "title": f"Vorlesung {v_num}",
            "content": content,
            "tasks": tasks
        }

with open("/app/website/data/lectures.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Also process midterm
with open(os.path.join(V_DIR, "midterm (1).py"), "r", encoding="utf-8") as f:
    midterm_content = f.read()

lines = midterm_content.split('\n')
midterm_tasks = []
current_task = []
in_task = False

for line in lines:
    stripped = line.strip()
    if stripped.startswith("# Task"):
        if current_task:
            midterm_tasks.append("\n".join(current_task))
        current_task = [stripped.lstrip("# ").strip()]
        in_task = True
    elif in_task:
        if stripped.startswith("#"):
            current_task.append(stripped.lstrip("# ").strip())
        elif stripped == "":
            midterm_tasks.append("\n".join(current_task))
            current_task = []
            in_task = False
        else:
            midterm_tasks.append("\n".join(current_task))
            current_task = []
            in_task = False

if current_task:
     midterm_tasks.append("\n".join(current_task))

with open("/app/website/data/midterm.json", "w", encoding="utf-8") as f:
    json.dump({"tasks": midterm_tasks, "content": midterm_content}, f, indent=2, ensure_ascii=False)
