import os

TEXT = """Rouge at Home (original inspired-by), 10ml, 18%.
From a perfumery supplier; measure with a 1ml syringe. DPG stocks, warm clear: ambroxan, ethyl maltol (sugar-cane sweetness), jasmine, low-atranol oakmoss 10%; saffron 1%.
Concentrate 1.80ml: ambroxan stock .40, amberwood .35, jasmine stock .20, synthetic ambergris .20, saffron stock .20, fir balsam .15, cedarwood .15, ethyl maltol stock .10, oakmoss stock .05. Saffron-amberwood-balsam spine: airy, sweet, mineral.
Mix base first (ambroxan, oakmoss, cedar, fir, ethyl maltol), heart next (amberwood, ambergris), tops last (jasmine, saffron); roll 1min, rest 48h.
Add 8.20ml perfumer's alcohol (amber spray bottle): 10.00ml total, 18%. Macerate 14 days cool/dark, shake daily week 1, rest 48h. Done when alcohol edge vanishes, amber-wood 6h+ on blotter.
Patch-test (oakmoss/jasmine); 2 sprays max, neck+wrist, don't rub. Store capped upright, cool/dark; use in 12 months. Too sweet: halve ethyl maltol; too thin: +.10 amberwood, -.10 alcohol."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
