"""
Задание 3: Получите данные о 5 различных белках через API.
Сохраните их entryName и длину последовательности в таблицу (Pandas DataFrame)
"""

import requests
import pandas as pd

def get_protein_data(accession):
    """Получить данные о белке"""
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    entry_name = data.get('id', 'N/A')
    length = data.get('sequence', {}).get('length', 0)
    protein_name = data.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'N/A')
    organism = data.get('organism', {}).get('names', [{}])[0].get('value', 'N/A')
    
    return {
        'Accession': accession,
        'EntryName': entry_name,
        'ProteinName': protein_name,
        'Length': length,
        'Organism': organism
    }

def create_proteins_table(accession_list):
    """Создать таблицу с данными о белках"""
    proteins_data = []
    
    for accession in accession_list:
        data = get_protein_data(accession)
        if data:
            proteins_data.append(data)
    
    df = pd.DataFrame(proteins_data)
    print(df.to_string(index=False))
    
    df.to_csv('proteins_table.csv', index=False, encoding='utf-8')
    
    return df

if __name__ == "__main__":
    protein_accessions = ["P04637", "P05067", "P10636", "P01308", "P68871"]
    create_proteins_table(protein_accessions)

