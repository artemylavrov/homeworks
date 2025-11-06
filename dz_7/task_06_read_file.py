"""
Задание 6: Прочитайте из файла accessions.txt список из 3-5 accession IDs. 
Для каждого ID получите из Proteins API и запишите в новый файл 
его название и организм-источник.
"""

import requests

def get_protein_info(accession):
    """Получить информацию о белке"""
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    entry_name = data.get('id', 'N/A')
    full_name = data.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'N/A')
    organism = data.get('organism', {}).get('names', [{}])[0].get('value', 'N/A')
    
    return {
        'accession': accession,
        'entry_name': entry_name,
        'full_name': full_name,
        'organism': organism
    }

def process_accessions_file(input_file, output_file):
    """Обработать файл с accession IDs"""
    with open(input_file, 'r') as f:
        accessions = [line.strip() for line in f if line.strip()]
    
    results = []
    for accession in accessions:
        info = get_protein_info(accession)
        if info:
            results.append(info)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, info in enumerate(results, 1):
            f.write(f"{i}. {info['accession']}\n")
            f.write(f"   Entry Name: {info['entry_name']}\n")
            f.write(f"   Название: {info['full_name']}\n")
            f.write(f"   Организм: {info['organism']}\n\n")

if __name__ == "__main__":
    process_accessions_file("accessions.txt", "proteins_info.txt")

