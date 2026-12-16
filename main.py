from pathlib import Path

ENTRY = "Ladle out a third, replace with unsalted stock, simmer a peeled potato 15 minutes and discard it. Add sugar, lemon, and cream; serve over plain rice to dilute each bite."

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
