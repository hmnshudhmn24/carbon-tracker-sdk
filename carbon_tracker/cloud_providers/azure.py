AZURE_FAMILIES = {'D': (2, 8)}

def parse_instance(instance_type: str):
    return {'vcpu': 2, 'ram_gb': 8} if instance_type else None