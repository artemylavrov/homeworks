"""
Задание 14: Создайте сценарий, который целенаправленно вызывает ошибку 404 
при работе с API, и корректно их обрабатывает с выводом информативных сообщений.
"""

import requests

def test_api_error_handling():
    """Демонстрация обработки различных ошибок API"""
    test_cases = [
        {'name': 'Существующий белок', 'accession': 'P04637', 'expected': 200},
        {'name': 'Несуществующий белок (404)', 'accession': 'P99999999', 'expected': 404},
        {'name': 'Неверный формат ID', 'accession': 'INVALID_ID', 'expected': 404},
        {'name': 'Очень короткий ID', 'accession': 'X', 'expected': 404}
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n{i}. {test['name']}")
        print(f"   Accession: {test['accession']}")
        result = get_protein_with_error_handling(test['accession'])

def get_protein_with_error_handling(accession):
    """
    Получить данные о белке с полной обработкой ошибок
    
    Args:
        accession (str): Accession ID белка
    
    Returns:
        dict or None: Данные о белке или None в случае ошибки
    """
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {'Accept': 'application/json'}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            protein_name = data.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'N/A')
            length = data.get('sequence', {}).get('length', 0)
            
            print(f"   Статус: 200 OK")
            print(f"   Название: {protein_name}")
            print(f"   Длина: {length} а.к.")
            return data
        
        elif response.status_code == 404:
            print(f"   Ошибка 404: Белок '{accession}' не найден")
            return None
        
        elif response.status_code == 400:
            print(f"   Ошибка 400: Неверный запрос")
            return None
        
        else:
            print(f"   Неожиданный статус: {response.status_code}")
            return None
    
    except requests.exceptions.Timeout:
        print(f"   Ошибка: Превышено время ожидания")
        return None
    
    except requests.exceptions.ConnectionError:
        print(f"   Ошибка: Невозможно установить соединение")
        return None
    
    except Exception as e:
        print(f"   Ошибка: {type(e).__name__}: {e}")
        return None

if __name__ == "__main__":
    test_api_error_handling()
