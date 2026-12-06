import os

LINE = (
    "My performance review said I need to be more visible, so I've started "
    "answering every email twice and attending meetings I wasn't invited to."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
