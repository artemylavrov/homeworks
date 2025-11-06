"""
Задание 12: Ваш коллега написал код, который в цикле делает 100 запросов к API. 
Перепишите код, чтобы сделать всего 1 запрос, получающий данные сразу по 100 белкам.
"""

import requests
import time

def bad_approach(accession_list):
    """Неэффективный подход - 100 отдельных запросов"""
    print("Неэффективный подход (отдельные запросы)")
    
    proteins_data = []
    start_time = time.time()
    
    for accession in accession_list:
        url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
        headers = {'Accept': 'application/json'}
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                proteins_data.append({
                    'accession': accession,
                    'length': data.get('sequence', {}).get('length', 0)
                })
        except:
            pass
    
    elapsed_time = time.time() - start_time
    print(f"Время: {elapsed_time:.2f} сек")
    print(f"Белков: {len(proteins_data)}\n")
    
    return proteins_data, elapsed_time

def good_approach(accession_list):
    """Эффективный подход - 1 групповой запрос"""
    print("Эффективный подход (групповой запрос)")
    
    start_time = time.time()
    
    url = "https://www.ebi.ac.uk/proteins/api/proteins"
    params = {'accession': ','.join(accession_list)}
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    proteins_data = []
    for protein in data:
        proteins_data.append({
            'accession': protein.get('accession', 'N/A'),
            'length': protein.get('sequence', {}).get('length', 0)
        })
    
    elapsed_time = time.time() - start_time
    print(f"Время: {elapsed_time:.2f} сек")
    print(f"Белков: {len(proteins_data)}\n")
    
    return proteins_data, elapsed_time

def generate_test_accessions(count=20):
    """Генерация списка тестовых accession IDs"""
    known_accessions = [
        "P04637", "P05067", "P10636", "P01308", "P68871",
        "P01112", "P42336", "P04049", "P63104", "P62258",
        "Q8WZ42", "P02768", "P01024", "P69905", "P02787",
        "P00738", "P01023", "P02675", "P02765", "P02766"
    ]
    return known_accessions[:count]

def main():
    accession_list = generate_test_accessions(20)
    
    print(f"Количество белков: {len(accession_list)}\n")
    
    good_data, good_time = good_approach(accession_list)
    
    print("Примеры результатов:")
    for protein in good_data[:5]:
        print(f"  {protein['accession']}: {protein['length']} а.к.")
    
    with open('batch_results.txt', 'w', encoding='utf-8') as f:
        for protein in good_data:
            f.write(f"{protein['accession']}: {protein['length']} аминокислот\n")

if __name__ == "__main__":
    main()
