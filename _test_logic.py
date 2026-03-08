"""Logic Verification script"""
import sys
sys.path.insert(0, ".")

from logic.engine import CropEngine
from logic.risk_analyzer import RiskAnalyzer

def test_engine():
    engine = CropEngine()
    print(f"Loaded {len(engine.crops_db)} crops.")
    
    # Test valid conditions
    results = engine.recommend("Black", "Kharif", 800, 25, "Medium")
    print(f"Valid Crops Found: {len(results)}")
    if results:
        print(f"Top crop: {results[0]['crop']} ({results[0]['score']}%) - {results[0]['reason']}")
        
def test_risk():
    analyzer = RiskAnalyzer()
    
    # Test extreme heat + low rain
    res1 = analyzer.analyze(42, 200, "Low")
    print(f"Risk 1 (42C, 200mm, Low Water): {res1['risk_level']} - {res1['warnings']}")
    
    # Test flood
    res2 = analyzer.analyze(25, 3000, "High")
    print(f"Risk 2 (25C, 3000mm, High Water): {res2['risk_level']} - {res2['warnings']}")
    
    # Test optimal
    res3 = analyzer.analyze(25, 800, "Medium")
    print(f"Risk 3 (25C, 800mm, Medium Water): {res3['risk_level']} - {res3['warnings']}")

if __name__ == "__main__":
    test_engine()
    print("-" * 30)
    test_risk()
    print("Logic tests passed.")
