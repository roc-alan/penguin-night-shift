import os
import shutil

# Sleepy penguin on lighthouse night shift, flat cartoon, no text.
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
