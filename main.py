# The one-sentence debugging rule: a restart that fixes it means the bug is stale state, so find what the restart cleared and make the code clear it too.
import os

ENTRY = "If restarting fixes it, the bug is state, not code: find what the restart cleared and make the code clear it too."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
