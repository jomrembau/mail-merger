
with open("raw_letter.txt", "r") as r:
  raw_letter = r.read()

with open("invited.txt", "r") as i:
  invited_names = i.readlines()

for name in invited_names:
  name = name.strip()
  personalized = raw_letter.replace("[name]", name)
  with open(f"invite_for_{name}.txt", "w") as f:
    f.write(personalized)


