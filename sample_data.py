
import random
import pandas as pd

from datetime import date, timedelta


def create_sample_data() -> pd.DataFrame:
    """Generate synthetic retail transaction records."""

    rng = random.Random(42)

    regions = {
        "North": 0.20,
        "South": 0.30,
        "East": 0.15,
        "West": 0.35
    }

    records = []

    for i in range(1, 201):

        region = rng.choice(
            list(regions.keys())
        )

        is_returned = rng.random() < regions[region]

        records.append({
            "order_id": f"ORD-{i:04d}",
            "region": region,
            "return_status": (
                "Returned" if is_returned else "Not Returned"
            ),
            "order_date": (
                date.today() -
                timedelta(days=rng.randint(0, 180))
            ).isoformat(),
            "order_amount": round(
                rng.uniform(250, 15000), 2
            )
        })

    return pd.DataFrame(records)
