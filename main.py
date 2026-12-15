import os

TEXT = "Great news! The one-line fix is done: I rebuilt the database, renamed 400 files, and gave the app a new personality. Three days later, it works flawlessly — on Tuesdays."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
