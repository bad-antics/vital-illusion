import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from vital_illusion.core import VitalIllusionEngine

class TestVital(unittest.TestCase):
    def test_concept(self):
        v=VitalIllusionEngine()
        r=v.explore_concept("vital_illusion")
        self.assertIn("definition",r)
    def test_aphorism(self):
        v=VitalIllusionEngine()
        a=v.generate_aphorism()
        self.assertIsInstance(a,str)
        self.assertGreater(len(a),10)
    def test_analyze(self):
        v=VitalIllusionEngine()
        r=v.analyze_media_event("Breaking news coverage")
        self.assertIn("analysis_layers",r)

if __name__=="__main__": unittest.main()
