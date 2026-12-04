from pathlib import Path
import re
list_float = []
path = Path.home()/"Downloads"/"mbox.txt"
with open(path, "r", encoding="utf-8") as f:
    for line in f:
        line = line.rstrip()
        x = re.findall('^[N].+: ([0-9]+)', line)
        if x:
            float_num = float(x[0])
            list_float.append(float_num)

average = sum(list_float)/len(list_float)
print(f"Average of float numbers: {int(average)}")
# New Revision: 39772