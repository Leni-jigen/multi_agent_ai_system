from agents import MultiAgentSystem

if __name__ == "__main__":
    system = MultiAgentSystem()
    user_input = input("Enter requirement: ")
    result = system.run(user_input)

    import json
    print("\n=== RESULT ===")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print("\nSaved to output.json")
