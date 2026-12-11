"""Generate /output/entry.txt with an inspired-by Baccarat Rouge 540 DIY perfume recipe."""

from pathlib import Path

RECIPE = """\
Crimson Saffron & Ambered Cedar (BR540-Inspired EdP, 15 ml)

CONCENTRATE (3.0 ml / 60 drops, 0.05 ml/drop, 2.7 g):
- Top: Saffron accord 4 drops (warm glow, no medicinal bite), Jasmine abs (10%) 6 drops
- Heart: Amberwood 14 drops & Ambergris accord 8 drops (airy, radiant core)
- Base: Ambroxan (10%) 12 drops (8h+ skin trail), Ethyl maltol (10%) 6 drops, Fir balsam 4 drops, Cedarwood EO 4 drops, IFRA Oakmoss (10%) 2 drops

DILUTION (1:4, 20% EdP):
- Add 12.0 ml (9.5 g) 190-proof SDA 40B alcohol to concentrate.

MIXING & MACERATION:
- Order: Pipette base, swirl, add heart then top into a 15 ml amber vial; add alcohol, PTFE-cap (low headspace), invert 10x.
- Macerate: Dark, 15-18 C, 28 days (swirl every 4 days; no shaking). Day 29: chill 2-4 C for 24 h; cold-filter if hazy.

SAFETY:
- 24-48 h forearm patch test first; external use only (no eyes/broken skin).
- IFRA Cat 4 safe (oakmoss <0.07%). Flammable (~13 C flash): no sparks, ventilate, wear gloves, store <20 C child-safe."""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = RECIPE.strip()
    if not (950 <= len(text) <= 1000):
        raise ValueError(f"Recipe length {len(text)} outside 950-1000 character limit.")
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
