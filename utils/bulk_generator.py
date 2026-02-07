import os
import json


def generate_ipc():
    ipc = {}

    ipc_sections = [
        ("378", "Theft", "Taking movable property dishonestly without consent", "Imprisonment up to 3 years or fine or both",
         ["theft", "steal", "stolen"],
         ["phone stolen", "wallet stolen", "bike theft", "snatching in public"],
         [
             "Taking someone’s phone from their bag without consent is theft.",
             "Removing cash secretly from a wallet amounts to theft."
         ]),

        ("420", "Cheating", "Dishonestly inducing delivery of property", "Imprisonment up to 7 years and fine",
         ["cheating", "fraud", "scam"],
         ["online scam", "fake job offer", "investment fraud"],
         [
             "Taking money by promising a fake job is cheating.",
             "Running a fake investment scheme attracts IPC 420."
         ]),

        ("406", "Criminal breach of trust", "Dishonest misuse of entrusted property",
         "Imprisonment up to 3 years or fine or both",
         ["breach of trust", "misuse money"],
         ["money not returned", "employee misused funds"],
         [
             "Using company money for personal use is breach of trust.",
             "Not returning entrusted funds attracts IPC 406."
         ]),

        ("506", "Criminal intimidation", "Threatening a person with injury",
         "Imprisonment up to 2 years or fine or both",
         ["threat", "intimidation"],
         ["death threat", "blackmail threat"],
         [
             "Threatening someone to force action is criminal intimidation.",
             "Sending threatening messages attracts IPC 506."
         ])
    ]

    for sec, title, desc, punish, keywords, situations, cases in ipc_sections:
        ipc[sec] = {
            "title": title,
            "description": desc,
            "punishment": punish,
            "keywords": keywords,
            "situations": situations,
            "simple_explanation": f"{title} means {desc.lower()}.",
            "case_example": cases[0],
            "case_example_2": cases[1]
        }

    return ipc


def generate_crpc():
    crpc = {}

    crpc_sections = [
        ("41", "Arrest without warrant",
         ["police arrested without warrant", "arrested suddenly"],
         "Police can arrest without warrant only in specific situations.",
         "Arrest without legal grounds violates CrPC 41."),

        ("50", "Grounds of arrest",
         ["arrest without explanation", "police did not tell reason"],
         "Police must inform the arrested person of reasons.",
         "Failure to inform grounds of arrest violates CrPC 50."),

        ("57", "Detention not more than 24 hours",
         ["detained for 2 days", "illegal detention"],
         "Police cannot detain beyond 24 hours without court order.",
         "Keeping someone beyond 24 hours violates CrPC 57.")
    ]

    for sec, title, situations, explanation, case in crpc_sections:
        crpc[sec] = {
            "title": title,
            "description": title,
            "keywords": title.lower().split(),
            "situations": situations,
            "simple_explanation": explanation,
            "case_example": case
        }

    return crpc


def generate_constitution():
    constitution = {}

    constitution_sections = [
        ("14", "Right to Equality",
         ["discrimination", "unequal treatment"],
         "Everyone is equal before law.",
         "Unequal government treatment violates Article 14."),

        ("19", "Freedom of Speech",
         ["freedom of speech", "peaceful protest"],
         "Citizens can express opinions freely.",
         "Peaceful criticism of government is protected."),

        ("21", "Right to Life and Liberty",
         ["illegal detention", "privacy violation"],
         "Right to live with dignity.",
         "Illegal detention violates Article 21.")
    ]

    for sec, title, situations, explanation, case in constitution_sections:
        constitution[sec] = {
            "title": title,
            "description": title,
            "keywords": title.lower().split(),
            "situations": situations,
            "simple_explanation": explanation,
            "case_example": case
        }

    return constitution


if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, "data")

    os.makedirs(DATA_DIR, exist_ok=True)

    with open(os.path.join(DATA_DIR, "ipc.json"), "w", encoding="utf-8") as f:
        json.dump(generate_ipc(), f, indent=2)

    with open(os.path.join(DATA_DIR, "crpc.json"), "w", encoding="utf-8") as f:
        json.dump(generate_crpc(), f, indent=2)

    with open(os.path.join(DATA_DIR, "constitution.json"), "w", encoding="utf-8") as f:
        json.dump(generate_constitution(), f, indent=2)

    print("✅ Bulk law data generated successfully")
