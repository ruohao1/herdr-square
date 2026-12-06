import os
from pathlib import Path
import subprocess
import sys
import tempfile


def install(source, home):
    layout = "layouts/square.json"
    tracked = subprocess.check_output(
        [
            "git", "-C", source, "ls-files", "-z", "--",
            "keys.json", "settings.json", layout, "layouts/square.svg",
            "themes/tokyonight-night.json", "mods",
        ]
    )
    paths = [os.fsdecode(path) for path in tracked.split(b"\0") if path]
    if layout not in paths:
        raise ValueError("The checkout is missing the Square layout")
    paths.remove(layout)
    paths.append(layout)

    pending = {}
    conflicts = []
    for path in paths:
        original = source / path
        if original.resolve() != original or not original.is_file():
            raise ValueError(f"Expected a regular checkout file at {original}")
        contents = original.read_bytes()
        target = home / path
        if target.resolve() != target:
            conflicts.append(target)
        elif not target.exists():
            pending[target] = contents
        elif not target.is_file() or target.read_bytes() != contents:
            conflicts.append(target)

    if conflicts:
        locations = "\n".join(f"  {path}" for path in conflicts)
        raise ValueError(f"These files differ from the checkout:\n{locations}")

    for target, contents in pending.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix=".square-") as staged:
            staged.write(contents)
            staged.flush()
            os.link(staged.name, target)


if __name__ == "__main__":
    source = Path(__file__).resolve().parent
    home = Path(os.environ.get("HERDR_APP_HOME") or Path.home() / ".config/herdr-app").resolve()
    try:
        install(source, home)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Square install stopped. {error}")
    print(f"Square is ready in {home}")
