class MeasurementConverter:
    def __init__(self):
        self.categories = {
            "mass": {
            "base":"g",
                "units": {
                "mg": 0.001,      
                "g": 1.0,         
                "kg": 1000.0,     
                "oz": 28.3495,    
                "lb": 453.592,    
                }
            }    
        }
def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        """Converts a value from one unit to another across supported categories."""
        category = None
        for cat_name, cat_data in self.categories.items():
            if from_unit in cat_data["units"] and to_unit in cat_data["units"]:
                category = cat_data
                break
        
        if not category:
            raise ValueError(f"Invalid or mismatched units: '{from_unit}' to '{to_unit}'")

        # Step 1: Convert from the original unit to the base unit
        value_in_base = value * category["units"][from_unit]
        
        # Step 2: Convert from the base unit to the target unit
        final_value = value_in_base / category["units"][to_unit]
        
        return final_value



if __name__ == "__main__":
    converter = MeasurementConverter()

    try:
        # Distance: Miles to Kilometers
        miles = 5
        km = converter.convert(miles, "mi", "km")
        print(f"{miles} mi = {km:.2f} km")




