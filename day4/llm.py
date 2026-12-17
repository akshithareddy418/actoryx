import ollama

MODEL = "llama3.2"
OPTIONS = {"temperature": 0, "seed": 42}


def ask(prompt, system=None):
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    return ollama.chat(model=MODEL, messages=messages, options=OPTIONS).message.content.strip()


def ask_json(prompt, schema):
    """Ask for JSON that must match a pydantic model; returns a validated object (or raises)."""
    reply = ollama.chat(model=MODEL, format=schema.model_json_schema(), options=OPTIONS,
                        messages=[{"role": "user", "content": prompt}])
    return schema.model_validate_json(reply.message.content)
