TEXT = """Libre-inspired kitchen perfume, 30 g bottle (original blend, not the proprietary formula)
Top: lavender oil 1.20 g, mandarin oil 0.90 g, blackcurrant bud absolute 0.30 g, petitgrain oil 0.60 g.
Heart: lavender absolute 0.60 g, orange blossom absolute 0.90 g, jasmine absolute 0.60 g.
Base: white musk accord 0.60 g, vanilla absolute 0.45 g, cedarwood oil 0.45 g, ambergris accord 0.40 g.
Perfumer's alcohol 23.00 g. Total 30.00 g.
1) Weigh base, heart, then top into a clean glass beaker; stir 1 minute.
2) Add alcohol slowly, stir, funnel into a dark spray bottle.
3) Macerate 14 days in a cool dark cupboard, shaking gently daily; rest 2 days, then spray.
Safety: patch-test on inner elbow and wait 24 hours; stop if irritated, keep away from eyes, flame and children.
"""


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
