import pandas as pd
import numpy as np
import os

# Фиксируем сид
np.random.seed(42)

sample_ids = [f'SAMPLE_{i:03d}' for i in range(1, 51)]
sample_metadata = pd.DataFrame({
    'sample_id': sample_ids,
    'patient_id': [f'PATIENT_{i:03d}' for i in np.random.randint(1, 30, 50)],
    'collection_date': pd.date_range('2024-01-01', periods=50, freq='D'),
    'tissue_type': np.random.choice(['Blood', 'Tissue', 'Urine', 'Saliva'], 50),
    'storage_temp': np.random.choice([-80, -20, 4], 50),
    'operator': np.random.choice(['Alice', 'Bob', 'Charlie', 'Diana'], 50)
})


ms_sample_ids = np.random.choice(sample_ids, 45, replace=False)
ms_results = pd.DataFrame({
    'sample_id': ms_sample_ids,
    'compound_detected': np.random.choice(['Protein_A', 'Protein_B', 'Metabolite_X', 'Metabolite_Y'], 45),
    'intensity': np.random.uniform(100, 10000, 45),
    'retention_time': np.random.uniform(5, 30, 45),
    'mass_to_charge': np.random.uniform(200, 1500, 45),
    'scan_number': np.random.randint(1000, 5000, 45)
})

quality_sample_ids = list(np.random.choice(sample_ids, 40, replace=False)) + ['SAMPLE_999', 'SAMPLE_998']
quality_data = pd.DataFrame({
    'sample_id': quality_sample_ids,
    'quality_score': np.random.uniform(0.5, 1.0, 42),
    'contamination_level': np.random.choice(['Low', 'Medium', 'High'], 42),
    'ph_level': np.random.uniform(6.5, 8.5, 42),
    'validation_status': np.random.choice(['Passed', 'Failed', 'Pending'], 42),
    'qc_date': pd.date_range('2024-01-01', periods=42, freq='D')
})

# Сейвим челов в csv файлы
sample_metadata.to_csv('input/sample_metadata.csv', index=False)
ms_results.to_csv('input/mass_spectrometry_results.csv', index=False)
quality_data.to_csv('input/quality_data.csv', index=False)

print("DONE!!!!")

