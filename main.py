from pathlib import Path

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(
    "★★★★★ The vacuum is loud, steals my snacks, and has never once returned a ball—would bark again.",
    encoding="utf-8",
)
