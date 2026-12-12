import os
LINE = "At 12:01 a.m. I was a vault holding $1,055.37; by 12:03, $612 insurance, Mom's $400 'quick loan,' and $43 in 1 a.m. tacos left me guarding 37 cents and loyalty points."
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
handle = open(path, "w", encoding="utf-8", newline="\n")
handle.write(LINE + "\n")
handle.close()
