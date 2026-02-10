from vital_illusion.core import VitalIllusionEngine
v=VitalIllusionEngine()
for c in ["vital_illusion","impossible_exchange","fatal_strategies"]:
    info=v.explore_concept(c)
    print(f"{c}: {info['key_idea']}")
print(f"\nAphorism: {v.generate_aphorism()}")
print(f"\nMedia analysis: {v.analyze_media_event('24/7 news cycle')}")
