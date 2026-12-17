import os

LINE = "Sweetie, I changed my Wi-Fi password to 'grandmasoup' — now the whole street is knocking, asking what's for dinner."


def main():
    assert len(LINE) <= 120, f"Line is {len(LINE)} characters; limit is 120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
