from pathlib import Path

sentence = (
    "The bus driver waited while a toddler said goodbye to a puddle, "
    "and for once the whole city was exactly on time."
)
Path("/output/entry.txt").write_text(sentence, encoding="utf-8")
