"""
Задание 11: Напишите скрипт, который для заданного гена (например, APOE) 
находит белки у человека, получает их ID, названия и ссылки на соответствующие 
записи в UniProt. Сохраните результат в CSV-файл.
"""

import requests
import csv

def search_proteins_by_gene(gene_name, taxid=9606):
    """
    Поиск белков по названию гена у человека
    
    Args:
        gene_name (str): Название гена
        taxid (int): Taxonomic ID (9606 - человек)
    
    Returns:
        list: Список словарей с информацией о белках
    """
    url = "https://www.ebi.ac.uk/proteins/api/proteins"
    params = {'gene': gene_name, 'taxid': taxid, 'size': 100}
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    proteins = []
    for protein in data:
        accession = protein.get('accession', 'N/A')
        entry_name = protein.get('id', 'N/A')
        
        full_name = 'N/A'
        if 'protein' in protein:
            recommended = protein['protein'].get('recommendedName', {})
            if 'fullName' in recommended:
                full_name = recommended['fullName'].get('value', 'N/A')
        
        uniprot_url = f"https://www.uniprot.org/uniprotkb/{accession}"
        
        proteins.append({
            'accession': accession,
            'entry_name': entry_name,
            'protein_name': full_name,
            'uniprot_url': uniprot_url
        })
    
    return proteins

def save_to_csv(proteins, gene_name, filename):
    """Сохранить результаты в CSV файл"""
    if not proteins:
        return
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['accession', 'entry_name', 'protein_name', 'uniprot_url']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for protein in proteins:
            writer.writerow(protein)

def main():
    gene_name = "APOE"
    
    proteins = search_proteins_by_gene(gene_name)
    
    print(f"Найдено белков: {len(proteins)}\n")
    
    for i, protein in enumerate(proteins, 1):
        print(f"{i}. {protein['accession']}: {protein['protein_name']}")
    
    csv_filename = f"{gene_name}_proteins.csv"
    save_to_csv(proteins, gene_name, csv_filename)

if __name__ == "__main__":
    main()
