"""Entry program: render the front page, then copy it to /output/entry.png."""
import os
import shutil

import render_front

render_front.main()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile("entry.png", os.path.join(out_dir, "entry.png"))
