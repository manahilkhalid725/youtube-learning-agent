import json
import re


def parse_json(text):

    text = text.strip()

    text = re.sub(r"```json", "", text)

    text = re.sub(r"```", "", text)

    start = text.find("{")

    end = text.rfind("}")

    text = text[start:end + 1]

    return json.loads(text)