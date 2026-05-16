from summarizer import generate_summary


def read_text_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def main():
    document = read_text_file("sample_text.txt")

    print("\nOriginal Document:\n")
    print(document)

    summary = generate_summary(document)

    print("\nGenerated Summary:\n")
    print(summary)


if __name__ == "__main__":
    main()
