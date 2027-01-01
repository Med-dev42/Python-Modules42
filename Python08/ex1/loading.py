import importlib
import sys


Packages: dict[str, str] = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
    "matplotlib": "Visualization",
}


def check_package(name: str, description: str) -> bool:
    try:
        module = importlib.import_module(name)
    except ImportError as error:
        print(f"[MISSING] {name} - {description} ({error})")
        return False
    version = getattr(module, "__version__", "unknown")
    print(f"[OK] {name} ({version}) - {description} ready")
    return True


def check_dependencies() -> bool:
    results = [check_package(n, d) for n, d in Packages.items()]
    return all(results)


def print_install_help() -> None:
    print("\nMissing dependencies. Install them with one of:")
    print("  pip:    pip install -r requirements.txt")
    print("  Poetry: poetry install")
    print("          poetry run python loading.py")


def show_managers() -> None:
    print("\npip vs Poetry:")
    print("  pip:    reads requirements.txt, installs into the")
    print("          active environment")
    print("  Poetry: reads pyproject.toml, manages its own")
    print("          environment, locks versions in poetry.lock")
    print(f"  Current environment: {sys.prefix}")


def analyze() -> None:
    np = importlib.import_module("numpy")
    pd = importlib.import_module("pandas")
    plt = importlib.import_module("matplotlib.pyplot")

    print("\nAnalyzing Matrix data...")
    data = np.random.normal(size=1000)
    df = pd.DataFrame({"signal": data})
    print(f"Processing {len(df)} data points...")

    print("Generating visualization...")
    plt.plot(df["signal"])
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    if not check_dependencies():
        print_install_help()
        return
    show_managers()
    analyze()


if __name__ == "__main__":
    main()
