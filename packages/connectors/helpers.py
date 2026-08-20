def should_index_file(path: str) -> bool:

    excludes = ['__pycache__', '.git', '.venv', 'node_modules', '.pytest_cache', '.png', '.pdf']
    clear_path = [folder for folder in path.split('/') if folder]
    common_elements = set(clear_path) & set(excludes)

    if common_elements:
        return False
    return True
