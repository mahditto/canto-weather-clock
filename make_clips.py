# Generates the audio clips using Azure Speech service
# Requires AZURE_SPEECH_KEY and AZURE_SPEECH_REGION to be set in azure.env
# Clips that exist are skipped. Rerurn safe.



import csv
from pathlib import Path
import sys


WORK_DIR = Path(__file__).resolve().parent
CANTO_VOICE = "zh-HK-HiuMaanNeural"

def read_creds():
    path = WORK_DIR / "azure.env" # path separator agnostic
    if not path.exists():
        sys.exit("azure.env file not found. Copy and rename azure.env.example to azure.env and fill it out.")
    azure_speech_key = None
    azure_speech_region = None
    for line in path.read_text().splitlines():
        if line.startswith("AZURE_SPEECH_KEY="):
            azure_speech_key = line.split("=", 1)[1].strip()
        elif line.startswith("AZURE_SPEECH_REGION="):
            azure_speech_region = line.split("=", 1)[1].strip()
    if not azure_speech_key or not azure_speech_region or \
        "your" in azure_speech_key or "your" in azure_speech_region:
        sys.exit("Please set your AZURE_SPEECH_KEY and AZURE_SPEECH_REGION in azure.env")
    return azure_speech_key, azure_speech_region

if __name__ == "__main__":
    with open(WORK_DIR / "azure.env", encoding="utf-8-sig") as f:
        vLines = list(csv.DictReader(f)) # first line is the header and used as dict key val

    key, region = read_creds()
    azureJobs = []
    for line in vLines:
        azureJobs.append((
            WORK_DIR / "clips" / f"{line['id']}.wav",
            line["text"]
        ))

    todo = [job for job in azureJobs if not job[0].exists()] # Skip clips that already exist
    print(f"# of clips to generate: {len(todo)}")

    # TO DO: Generate the audio clips using Azure Speech service for each job in 'todo' list