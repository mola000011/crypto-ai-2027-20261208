import os

ENTRY = 'By late 2027, AI agents will sign more on-chain transactions than humans, and the biggest DEX will report bot flow as its primary market.'


def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
