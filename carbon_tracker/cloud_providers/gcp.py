GCP_FAMILIES = {'n1': (1, 3.75)}

def parse_instance(instance_type: str):
    return {'vcpu': 1, 'ram_gb': 3.75} if instance_type else None