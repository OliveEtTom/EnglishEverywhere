from bilingual import BilingualMooc

# ============================================================
# Configuration
# ============================================================

MODEL = "qwen2.5:1.5b"
QUESTION_COUNT = 1


# ============================================================
# Main
# ============================================================

def main():
    mooc = BilingualMooc(QUESTION_COUNT)
    for line in mooc.title(): print(line)
    while True:
        mooc.run_quiz()
        again = input("\nWould you like another exercise? (y/n): ")
        if again.lower() != "y":
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()