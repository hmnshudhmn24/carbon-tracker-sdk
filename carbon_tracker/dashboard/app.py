import streamlit as st, pandas as pd
from ..estimator import EmissionEstimator
st.title('Carbon Tracker Dashboard')
file = st.file_uploader('Upload CSV', type='csv')
if file:
    df = pd.read_csv(file)
    est = EmissionEstimator()
    results = [est.estimate(row.get('vcpu',1), row.get('ram_gb',1), row.get('duration_seconds',3600), row.get('utilization',1.0), row.get('region','us-east-1')) for _, row in df.iterrows()]
    out = pd.concat([df.reset_index(drop=True), pd.DataFrame(results)], axis=1)
    st.dataframe(out)
else:
    st.info('Upload a CSV to begin.')