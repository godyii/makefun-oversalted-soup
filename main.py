from pathlib import Path

ENTRY = 'Add 2 cups unsalted stock and a peeled potato, simmer 15 minutes, then remove the potato. Stir in 1 tsp sugar and a squeeze of lemon to rebalance, finish with a swirl of cream, and serve over plain rice so every bite dilutes the salt.'

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
