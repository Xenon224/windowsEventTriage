import os
from pathlib import Path
from dotenv import load_dotenv


def load_api_key() -> str:
    #first hit lets go babyyyyy
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if api_key:
        return api_key

    # okay i did half , needed hel with the sort and find thingy
    project_root = Path(__file__).resolve().parent.parent
    for env_file in sorted(project_root.rglob(".env")):
        load_dotenv(dotenv_path=env_file)
        api_key = os.getenv("DEEPSEEK_API_KEY")
        if api_key:
            return api_key

    raise RuntimeError(
        "API_KEY was not found in the environment or project .env files."
    )
