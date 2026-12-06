COMMIT_TYPES = {
    "1": ("feat", "Add a new feature"),
    "2": ("fix", "Fix a bug"),
    "3": ("docs", "Documentation changes"),
    "4": ("style", "Code formatting (no logic change)"),
    "5": ("refactor", "Code refactoring"),
    "6": ("chore", "Maintenance or build tasks"),
}

def main():
    print("=== Open Source Commit Message Helper ===\n")
    for key, (ctype, desc) in COMMIT_TYPES.items():
        print(f"  {key}. {ctype:<10} - {desc}")

    choice = input("\nSelect commit type (1-6): ").strip()
    if choice not in COMMIT_TYPES:
        print("Invalid choice. Defaulting to 'chore'.")
        ctype = "chore"
    else:
        ctype = COMMIT_TYPES[choice][0]

    scope = input("Scope (optional, e.g. cli, docs, api): ").strip()
    summary = input("Short summary: ").strip() or "update project files"

    prefix = f"{ctype}({scope})" if scope else ctype
    message = f"{prefix}: {summary}"

    print("\nGenerated Commit Message:")
    print("-" * 40)
    print(message)
    print("-" * 40)
    print(f'\nRun: git commit -m "{message}"')

if __name__ == "__main__":
    main()
