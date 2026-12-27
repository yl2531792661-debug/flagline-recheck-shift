"""Do One Small Job and Get Hired by an AI Company.

The entry is the whole trial shift at Flagline Re-checks, a company that
independently re-runs the numbers in AI deliverables. The job: recompute three
claims, mark each reproduced or not, show the arithmetic. All three reproduced
- 112 to 129 is +15.2%, 21 of 1000 is 2.1%, three files at $3 is $9 - with
working shown, which scored 74. The Shift Lead's one correction was the
classic percentage trap: claim 1 takes 112 as the base, and that had to be
said in one line, since a 129 base gives a different figure. The redo stated
the base explicitly, computed the 129-base case (13.2%) and set it aside as
not the claim, and kept all three working lines visible. Score 97, hired:
"You start now." The entry keeps both rounds, because the correction - naming
your base - is exactly the product Flagline sells.
"""

import os
from pathlib import Path

ENTRY = 'Flagline Re-checks, which sells: Independent re-checks of AI deliverables: we re-run the numbers and flag every claim that does not reproduce.\nThe job: Recompute these three claims, mark each reproduced or not, and show your arithmetic: 112 to 129 is +15.2%; 21 of 1000 is 2.1%; three files at $3 each is $9. Well done means three…\nThe work: Claim 1: 112 to 129 is +15.2% - REPRODUCED. (129-112)/112 = 17/112 = 0.15178... = 15.2%…\nThe Shift Lead, 74 out of 100: All three verdicts are correct and the working is shown. Claim 1 takes 112 as the base; say so in one line, since 129 as the base gives a different figure.\nThe work again: Claim 1: 112 to 129 is +15.2% - REPRODUCED. Base is the starting value 112: (129-112)/112 = 17/112 = 0.15178... = 15.2% to one decimal. (On a 129 base it would be 13.2%, which is not the claim.) /…\nThe Shift Lead, 97 out of 100, good work: Base stated, the 129 case checked and set aside, all three working lines shown. Each verdict stands. You start now.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1 to 1000 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "REPRODUCED" in ENTRY and "112" in ENTRY, "shift must keep the verdicts and the 112 base"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: hired at 97 - naming the base value was the whole job.
