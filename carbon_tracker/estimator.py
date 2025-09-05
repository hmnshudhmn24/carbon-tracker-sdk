from .utils import POWER_PER_VCPU_W, POWER_PER_GB_RAM_W, DEFAULT_PUE, get_grid_intensity, GRAMS_PER_KG
class EmissionEstimator:
    def __init__(self, pue=DEFAULT_PUE):
        self.pue = pue
    def estimate(self, vcpu=1, ram_gb=1, duration_seconds=3600, utilization=1.0, region='us-east-1'):
        power_draw_w = vcpu * POWER_PER_VCPU_W + ram_gb * POWER_PER_GB_RAM_W
        energy_kwh = (power_draw_w * utilization * duration_seconds / 3600) / 1000
        site_energy_kwh = energy_kwh * self.pue
        grid_intensity = get_grid_intensity(region)
        emissions_kg = site_energy_kwh * (grid_intensity / GRAMS_PER_KG)
        return {'vcpu': vcpu, 'ram_gb': ram_gb, 'energy_kwh': energy_kwh, 'emissions_kg': emissions_kg}