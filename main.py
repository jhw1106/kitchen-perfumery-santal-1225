"""Write a concise Santal 33-inspired kitchen perfumery formula."""

import os

ENTRY = """Kitchen Perfumery: Santal-Inspired Concentrate (20.00 g)
Top: cardamom essential oil 0.50 g; violet leaf absolute (10% in DPG) 0.10 g.
Heart: orris/iris accord (10% in DPG) 1.20 g; violet accord 0.60 g.
Base: sandalwood essential oil 6.00 g; Virginia cedarwood oil 2.40 g; Iso E Super 4.00 g; ambroxan (10% in DPG) 2.00 g; leather accord 0.60 g; cypriol (papyrus facet) 0.40 g; DPG 2.20 g.
Method: weigh base, then heart, then top into a clean amber bottle; cap and roll gently until uniform. Rest the concentrate 7 days in a dark cupboard.
Dilution: blend 3.00 g concentrate with 17.00 g perfumer's alcohol for 20.00 g at 15% (eau de parfum strength). Macerate 14 days, shaking briefly each day; chill 24 hours, coffee-filter if hazy, then rest 48 hours before bottling.
Safety: flammable; keep from eyes, broken skin, children and flames. Check each supplier's IFRA limit and stay below it. Patch-test one drop inside the elbow and wait 24 hours; stop use if irritation occurs."""


def main() -> None:
    # Concentrate weights sum to 20.00 g; dilution is 3 g + 17 g = 15%.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
