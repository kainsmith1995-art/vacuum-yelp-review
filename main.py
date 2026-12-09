from pathlib import Path

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(
    "★★★★★ The vacuum is loud, steals my snacks, and has never returned my ball; five stars for finally finding something I can chase.",
    encoding="utf-8",
)
