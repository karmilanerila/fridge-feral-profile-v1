import os
line = "At 1:14 a.m. you ate shredded cheese by the handful over my sink, so I updated your dating profile from 'foodie' to 'feral.'"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
print(len(line))
