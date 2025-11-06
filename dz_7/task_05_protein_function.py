"""
Задание 5: Напишите функцию get_protein_name(accession), которая принимает 
на вход accession ID белка и возвращает его название (entryName). 
Обработайте случай, если белок не найден.
"""

import requests

def get_protein_name(accession):
    """
    Получить название белка (entryName) по его accession ID
    
    Args:
        accession (str): Accession ID белка
    
    Returns:
        str: entryName белка или None если белок не найден
    """
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 404:
        print(f"Белок '{accession}' не найден")
        return None
    
    response.raise_for_status()
    data = response.json()
    
    entry_name = data.get('id', None)
    
    if entry_name:
        full_name = data.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'N/A')
        print(f"{accession}: {entry_name} - {full_name}")
        return entry_name
    
    return None

def main():
    """Тестирование функции с различными входными данными"""
    test_cases = ["P04637", "P05067", "INVALID", "P99999999"]
    
    for accession in test_cases:
        print(f"\n{accession}:")
        result = get_protein_name(accession)

if __name__ == "__main__":
    main()
