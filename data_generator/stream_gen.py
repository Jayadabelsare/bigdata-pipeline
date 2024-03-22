import json
import random
from pathlib import Path
from datetime import datetime, timedelta

def main():
    out_dir = Path(__file__).resolve().parents[1] / "batches"
    out_dir.mkdir(exist_ok=True)
    base = datetime.utcnow()

    for i in range(20):
        rows = []
        t = base + timedelta(seconds=i * 10)
        for _ in range(500):
            rec = {
                "ts": t.isoformat(),
                "user": f"u{random.randint(1, 2000)}",
                "amount": round(random.expovariate(1 / 50), 2),
                "event": random.choice(["click", "purchase", "add_to_cart"]),
            }
            rows.append(rec)
        (out_dir / f"batch_{i:03}.json").write_text(
            "\n".join(json.dumps(r) for r in rows), encoding="utf-8"
        )
    print("Wrote batches to", out_dir)

if __name__ == "__main__":
    main()
