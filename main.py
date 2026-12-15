import os

# Joke: the fridge is not judging the 3am shredded-cheese handfuls;
# it is hurt that this cold, open-door stare is their whole relationship.
ENTRY = (
    "hey. 3am. shredded cheese by the handful, in my light, again. "
    "i stay cold all day for you and this is our whole relationship?"
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
