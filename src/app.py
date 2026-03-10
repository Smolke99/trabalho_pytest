def normalize_name(name: str) -> str:
    if not isinstance(name, str):
        raise TypeError("O nome deve ser uma string.")

    name = name.strip()

    if not name:
        raise ValueError("O nome não pode ser vazio.")

    return " ".join(name.split())