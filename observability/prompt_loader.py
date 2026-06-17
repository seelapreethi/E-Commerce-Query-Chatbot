from pathlib import Path

PROMPT_DIR = Path("prompts")


def load_prompt(prompt_name):

    path = (
        PROMPT_DIR /
        f"{prompt_name}.txt"
    )

    with open(
        path,
        encoding="utf-8"
    ) as f:

        return f.read()