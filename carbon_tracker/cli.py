import click, pandas as pd
from .estimator import EmissionEstimator

@click.group()
def cli():
    pass

@cli.command()
@click.option('--input', 'input_csv', required=True)
@click.option('--output', 'output_csv', default='jobs_with_emissions.csv')
def estimate(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    estimator = EmissionEstimator()
    results = [estimator.estimate(row.get('vcpu', 1), row.get('ram_gb', 1), row.get('duration_seconds', 3600), row.get('utilization', 1.0), row.get('region', 'us-east-1')) for _, row in df.iterrows()]
    out = pd.concat([df.reset_index(drop=True), pd.DataFrame(results)], axis=1)
    out.to_csv(output_csv, index=False)
    click.echo(f'Wrote {output_csv}')

if __name__ == '__main__':
    cli()