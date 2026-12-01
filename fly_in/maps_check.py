import os


def run_all() -> list[tuple[str, str, str]]:
    p = r"./maps"
    path_list: list[str] = []
    for folder in os.scandir(p):
        if not folder.is_dir():
            continue
        for e in os.scandir(folder.path):
            if not e.name.endswith(".txt"):
                continue
            path_list.append((folder.name,
                             e.name.removesuffix(".txt"),
                             e.path))
    return path_list
