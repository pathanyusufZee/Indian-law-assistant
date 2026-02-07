import json
import re
import os

# ---- Load IPC data safely ----
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LAW_FILES = {
    "IPC": "ipc.json",
    "CrPC": "crpc.json",
    "Constitution": "constitution.json"
}

LAW_DATA = {}

for law_name, file_name in LAW_FILES.items():
    path = os.path.join(BASE_DIR, "data", file_name)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            LAW_DATA[law_name] = json.load(f)
    else:
        LAW_DATA[law_name] = {}


# ---- Formatter (clean separation) ----
def format_law(law_type, section, law):
    text = f"📘 **{law_type} Section {section}** – {law['title']}\n\n"
    text += f"🧾 **Bare Act:** {law['description']}\n"

    if "simple_explanation" in law:
        text += f"\n🧠 **In Simple Words:** {law['simple_explanation']}"

    if "case_example" in law:
        text += f"\n\n📚 **Example Case:** {law['case_example']}"

    if "punishment" in law:
        text += f"\n\n⚖️ **Punishment:** {law['punishment']}"

    return text

def match_by_situation(query, law_data):
    query = query.lower()

    for law_type, sections in law_data.items():
        for sec, law in sections.items():
            for situation in law.get("situations", []):
                if situation in query:
                    return format_law(law_type, sec, law)

    return None


#AUTO-SUGGEST HELPER
def suggest_sections(query: str, law_filter=None, limit=5):
    query = query.lower()
    suggestions = []

    for law_type, sections in LAW_DATA.items():
        if law_filter and law_type != law_filter:
            continue

        for section, law in sections.items():
            if section.startswith(query):
                suggestions.append((law_type, section, law["title"]))
                continue

            for kw in law.get("keywords", []):
                if query in kw:
                    suggestions.append((law_type, section, law["title"]))
                    break

    return suggestions[:limit]


# ---- Main brain ----
def get_law_response(query: str, law_filter=None) -> str:
    query = query.lower()

    # 1️⃣ Section number match
    match = re.search(r"\b(\d{1,3})\b", query)
    if match:
        sec = match.group(1)
        for law_type, sections in LAW_DATA.items():
            if law_filter and law_type != law_filter:
                continue
            if sec in sections:
                return format_law(law_type, sec, sections[sec])

    # 2️⃣ Keyword match
    for law_type, sections in LAW_DATA.items():
        if law_filter and law_type != law_filter:
            continue
        for sec, law in sections.items():
            for kw in law.get("keywords", []):
                if kw in query:
                    return format_law(law_type, sec, law)

    # 3️⃣ Situation match (🔥 new)
    situation_result = match_by_situation(query, LAW_DATA)
    if situation_result:
        return situation_result

    return "⚖️ I couldn’t identify a specific law. Try describing the situation more clearly."
