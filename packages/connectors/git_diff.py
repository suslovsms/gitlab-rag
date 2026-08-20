import subprocess

def get_changed_files_path(repo_path: str, old_sha: str, new_sha: str) -> list[str]:
    if old_sha == new_sha:
        return []

    try:
        result = subprocess.run(
            ["git", "-C", repo_path, "diff", "--name-only", old_sha, new_sha],
            capture_output=True,
            check=True,
            text = True
        )

    except subprocess.CalledProcessError as e:
        raise RuntimeError(
            f"git diff failed (code {e.returncode}): {e.stderr.strip()}"
        ) from e

    return result.stdout.splitlines()
