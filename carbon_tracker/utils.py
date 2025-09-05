DEFAULT_GRID_INTENSITY = {'us-east-1': 400}
POWER_PER_VCPU_W = 8.0
POWER_PER_GB_RAM_W = 0.5
DEFAULT_PUE = 1.2
GRAMS_PER_KG = 1000.0

def get_grid_intensity(region: str, fallback: int = 400) -> int:
    return DEFAULT_GRID_INTENSITY.get(region, fallback)