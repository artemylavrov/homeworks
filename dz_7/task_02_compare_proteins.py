"""
Задание 2: Получите последовательности белков P05067 (APP) и P10636 (Tau). 
Сравните их длины. Какой белок длиннее и на сколько аминокислот?
"""

import requests

def get_protein_info(accession):
    """Получить информацию о белке включая последовательность"""
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    sequence = data.get('sequence', {}).get('sequence', '')
    length = data.get('sequence', {}).get('length', 0)
    name = data.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'Unknown')
    
    return {
        'accession': accession,
        'name': name,
        'sequence': sequence,
        'length': length
    }

def compare_proteins(accession1, accession2):
    """Сравнить длины двух белков"""
    protein1 = get_protein_info(accession1)
    protein2 = get_protein_info(accession2)
    
    print(f"{protein1['accession']}: {protein1['name']} - {protein1['length']} а.к.")
    print(f"{protein2['accession']}: {protein2['name']} - {protein2['length']} а.к.")
    
    diff = abs(protein1['length'] - protein2['length'])
    
    if protein1['length'] > protein2['length']:
        print(f"\n{protein1['accession']} длиннее на {diff} аминокислот")
    elif protein2['length'] > protein1['length']:
        print(f"\n{protein2['accession']} длиннее на {diff} аминокислот")
    else:
        print("\nБелки имеют одинаковую длину")

if __name__ == "__main__":
    compare_proteins("P05067", "P10636")

