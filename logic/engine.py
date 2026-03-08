"""
logic/engine.py

CropEngine class validates farm inputs against the crop database
and returns suitability scores and crop recommendations.
"""

from utils.file_utils import load_crops_db

class CropEngine:
    """Evaluates farm inputs to recommend crops."""

    def __init__(self):
        self.crops_db = load_crops_db()

    def recommend(self, soil: str, season: str, rain: float, temp: float, water_avail: str) -> list:
        """
        Evaluate inputs and return a sorted list of dictionaries.
        
        Returns format:
        [
           {
               "crop": "Wheat",
               "score": 85,
               "expected_yield": "High",
               "rotation": ["Legumes", "Soybean"],
               "reason": "Perfect match."
           },
           ...
        ]
        """
        if not self.crops_db:
            return []

        results = []

        for crop_name, data in self.crops_db.items():
            score = 100
            penalties = []

            # 1. Soil Check
            if soil not in data.get("soil_types", []):
                score -= 30
                penalties.append(f"Prefers {', '.join(data['soil_types'])}")

            # 2. Season Check
            if season not in data.get("seasons", []):
                score -= 40
                penalties.append(f"Grows in {', '.join(data['seasons'])}")

            # 3. Temperature Check
            min_t = data.get("min_temp", 0)
            max_t = data.get("max_temp", 50)
            if temp < min_t:
                diff = min_t - temp
                score -= min(30, int(diff * 4))
                penalties.append(f"Too cold (min {min_t}°C)")
            elif temp > max_t:
                diff = temp - max_t
                score -= min(30, int(diff * 4))
                penalties.append(f"Too hot (max {max_t}°C)")

            # 4. Rainfall / Water Check
            # Combine rain and water availability
            min_r = data.get("min_rain", 0)
            max_r = data.get("max_rain", 5000)
            
            # If rain is way below min, check water availability
            if rain < min_r:
                deficit = min_r - rain
                if data.get("water_need") == "High" and water_avail != "High":
                    score -= min(40, int((deficit / min_r) * 50))
                    penalties.append(f"Needs more water (min {min_r}mm)")
                elif data.get("water_need") == "Medium" and water_avail == "Low":
                    score -= min(25, int((deficit / min_r) * 30))
                    penalties.append("Requires medium water availability")
            elif rain > max_r:
                excess = rain - max_r
                score -= min(30, int((excess / max_r) * 40))
                penalties.append(f"Too much rain (max {max_r}mm)")

            # Format the output
            if score < 0:
                score = 0
                
            if score >= 40: # Only return crops with > 40% suitability
                reason = "Optimal alignment." if not penalties else " • ".join(penalties)
                results.append({
                    "crop": crop_name,
                    "score": score,
                    "expected_yield": data.get("expected_yield", "Medium"),
                    "rotation": data.get("rotation", []),
                    "reason": reason
                })

        # Sort by best score descending
        results.sort(key=lambda x: x["score"], reverse=True)
        return results
