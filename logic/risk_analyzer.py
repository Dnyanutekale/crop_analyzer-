"""
logic/risk_analyzer.py

Computes overall weather risk score and provides 
irrigation schedules / drought warnings.
"""

class RiskAnalyzer:
    """Analyzes extreme weather risks based on Temp and Rainfall."""
    
    def analyze(self, temp: float, rain: float, water_avail: str) -> dict:
        """
        Return dict with:
          - risk_level: str ("Low", "Medium", "High")
          - risk_score: int (0 to 100, where 100 is max risk)
          - warnings: list of str
          - irrigation: str
        """
        risk_score = 0
        warnings = []
        irrigation = ""

        # Temperature Extremes
        if temp > 40:
            risk_score += 40
            warnings.append("Heat Stress: Extreme temperatures detected. Requires shade nets or heat-tolerant varieties.")
        elif temp > 35:
            risk_score += 20
            warnings.append("High Temperature: Fast evaporation expected. Increase watering frequency.")
        elif temp < 10:
            risk_score += 30
            warnings.append("Frost Risk: Very low temperatures. Use protective covers or delayed planting.")
            
        # Rainfall & Water Avail extremes
        if rain < 300:
            risk_score += 40
            warnings.append("Drought Risk: Critically low rainfall.")
            if water_avail == "Low":
                risk_score += 20
                warnings.append("Water Scarcity: No buffer water available. Very high risk of crop failure.")
                irrigation = "Use drip irrigation strictly. Grow only drought-resistant crops."
            else:
                irrigation = "Schedule deep watering every 3-4 days to compensate for poor rainfall."
        elif rain > 2500:
            risk_score += 40
            warnings.append("Flood Risk: Excessive rainfall expected.")
            irrigation = "Ensure proper field drainage. Construct raised beds. No additional irrigation needed."
        else:
            if water_avail == "Low":
                risk_score += 20
                warnings.append("Marginal Water Buffer: Relying entirely on rain.")
                irrigation = "Monitor soil moisture closely. Water thinly every 5 days."
            else:
                irrigation = "Standard irrigation schedule tailored to specific crop requirements."

        # Cap score
        risk_score = min(score_cap(risk_score), 100)
        
        # Determine Level
        if risk_score >= 70:
            risk_level = "High"
        elif risk_score >= 40:
            risk_level = "Medium"
        else:
            risk_level = "Low"
            warnings.append("Optimal weather window.")

        return {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "warnings": warnings,
            "irrigation": irrigation
        }
        
def score_cap(x): return x
