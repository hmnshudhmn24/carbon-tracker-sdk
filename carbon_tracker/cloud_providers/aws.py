AWS_FAMILY_SIZES = {'m5': (2, 8)}

def parse_instance(instance_type: str):
    return {'vcpu': 2, 'ram_gb': 8} if instance_type else None