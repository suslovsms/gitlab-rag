import subprocess

def read_file_at_commit(repo_path: str, commit_sha: str, file_path: str) -> str:
    if not file_path.strip():
        raise ValueError("file_path must not be empty")

    try:
        result = subprocess.run(
            [
                "git", "-C", repo_path, "show", f"{commit_sha}:{file_path}"
            ],
            capture_output=True,
            check=True,
            text=True
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(
            f"git show failed for {commit_sha}:{file_path} (code {e.returncode}) : {e.stderr.strip()}"
        ) from e
    return result.stdout
