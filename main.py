from pathlib import Path

sentence = (
    "The bus driver waited while a toddler said goodbye to a puddle, "
    "and nobody minded being late."
)
Path("/output/entry.txt").write_text(sentence, encoding="utf-8")
