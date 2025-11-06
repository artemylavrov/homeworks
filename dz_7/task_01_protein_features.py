"""
Задание 1: Для белка P04637 (p53) получите список его функций (features)
"""

import requests
import json

def get_protein_features(accession):
    """Получить список features для белка"""
    url = f"https://www.ebi.ac.uk/proteins/api/features/{accession}"
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    print(f"Количество features: {len(data['features']) if 'features' in data else 0}")
    
    if 'features' in data:
        for i, feature in enumerate(data['features'][:5]):
            print(f"{i+1}. {feature.get('type')}: {feature.get('description')}")
            if 'begin' in feature and 'end' in feature:
                print(f"   Позиция: {feature['begin']}-{feature['end']}")
    
    with open('p04637_features.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    return data

if __name__ == "__main__":
    get_protein_features("P04637")

