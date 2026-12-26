#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table - beginner perfume recipe entry.

Writes one recipe text (<=1000 chars) to /output/entry.txt.
Deterministic, standard library only.
"""
import os

TEXT = """SANTAL AT THE KITCHEN TABLE (100 g beginner batch)
Kit: 0.01 g scale, amber bottle, pipette, patience.
Weigh: 82.0 g perfumer's alcohol; 6.0 g sandalwood oil; 3.0 g cedarwood oil; 2.5 g ambroxan 10% in DPG; 1.5 g leather accord; 1.5 g iris/orris 10% in DPG; 1.0 g violet accord; 1.0 g papyrus accord; 1.0 g DPG; 0.5 g cardamom oil. Total: 100.0 g.
Make: tare the bottle. Add DPG, ambroxan, iris, leather, violet and papyrus; swirl until clear. Add sandalwood and cedarwood, cardamom last for its green sparkle. Pour in alcohol, cap, shake 30 seconds, label with the date.
Macerate/cure: rest in a cool, dark cupboard 3 weeks, shaking gently daily in week 1. Sharp spice mellows into creamy sandalwood, powdery iris and worn leather. If cloudy, chill overnight, strain through a coffee filter, rest 2 more days.
Patch-test warning: dab a pea-sized drop inside your elbow and wait 24 hours; wear it widely only if there is no itching or redness. Keep away from eyes and flames; never ingest.
"""



def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
