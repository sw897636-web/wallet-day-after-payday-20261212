import os
LINE = "Payday I held $1,055.37 and felt cocky; by noon the $612 insurance autopay, Mom's $400 'quick loan,' and $43 of emergency tacos left me rich in loyalty points and 37 cents."
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
handle = open(path, "w", encoding="utf-8", newline="\n")
handle.write(LINE + "\n")
handle.close()
