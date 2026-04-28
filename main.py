from pathlib import Path
import sys


def ensure_virtual_environment() -> None:
    executable_path = Path(sys.executable).resolve()

    if ".venv" not in executable_path.parts:
        raise SystemExit(
            "Run this project with the virtual environment at .venv, "
            "for example: .venv\\Scripts\\python.exe main.py"
        )


def main() -> None:
    ensure_virtual_environment()

    from api import get_array, plot_arrays

    n = 60
    arr_list = [get_array(n) for _ in range(4)]
    plot_arrays(*arr_list)


if __name__ == "__main__":
    main()