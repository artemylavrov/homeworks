"""
Задание 17: Выберите любой интересующий вас белок или ген. 
Самостоятельно придумайте и выполните 3 различных запроса к Proteins API 
или PubMed, которые дадут о нем новую информацию. Опишите, что вы узнали.
"""

import requests
from xml.etree import ElementTree as ET
import json

GENE_NAME = "BRCA1"
ORGANISM_TAXID = 9606

print(f"Исследование: {GENE_NAME}\n")

print("Запрос 1: Поиск белков")
url1 = "https://www.ebi.ac.uk/proteins/api/proteins"
params1 = {'gene': GENE_NAME, 'taxid': ORGANISM_TAXID, 'size': 50}
headers = {'Accept': 'application/json'}

response1 = requests.get(url1, params=params1, headers=headers)
response1.raise_for_status()

proteins = response1.json()

print(f"Найдено белков: {len(proteins)}\n")

if proteins:
    main_protein = proteins[0]
    accession = main_protein.get('accession', 'N/A')
    entry_name = main_protein.get('id', 'N/A')
    full_name = main_protein.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'N/A')
    sequence_length = main_protein.get('sequence', {}).get('length', 0)
    
    print(f"Основной белок: {accession}")
    print(f"Название: {full_name}")
    print(f"Длина: {sequence_length} а.к.\n")
    
    MAIN_ACCESSION = accession

print(f"Запрос 2: Функциональные домены {MAIN_ACCESSION}")
url2 = f"https://www.ebi.ac.uk/proteins/api/features/{MAIN_ACCESSION}"

response2 = requests.get(url2, headers=headers)
response2.raise_for_status()

features_data = response2.json()
features = features_data.get('features', [])

print(f"Всего features: {len(features)}\n")

feature_types = {}
for feature in features:
    ftype = feature.get('type', 'Unknown')
    if ftype not in feature_types:
        feature_types[ftype] = []
    feature_types[ftype].append(feature)

print("Распределение по типам:")
for ftype, flist in sorted(feature_types.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
    print(f"  {ftype}: {len(flist)}")

with open(f'{MAIN_ACCESSION}_features.json', 'w') as f:
    json.dump(features_data, f, indent=2)

print(f"\nЗапрос 3: Публикации о {GENE_NAME}")
pubmed_search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

search_query = f"{GENE_NAME}[Gene] AND cancer AND therapy AND human[Organism]"

params3 = {
    'db': 'pubmed',
    'term': search_query,
    'retmax': 10,
    'retmode': 'json',
    'sort': 'date'
}

response3 = requests.get(pubmed_search_url, params=params3)
response3.raise_for_status()

search_data = response3.json()
id_list = search_data.get('esearchresult', {}).get('idlist', [])
total_count = search_data.get('esearchresult', {}).get('count', 0)

print(f"Всего статей: {total_count}")
print(f"Получено ID: {len(id_list)}\n")

if id_list:
    fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    fetch_params = {'db': 'pubmed', 'id': ','.join(id_list), 'retmode': 'xml'}
    
    response_fetch = requests.get(fetch_url, params=fetch_params)
    response_fetch.raise_for_status()
    
    root = ET.fromstring(response_fetch.content)
    
    print("Последние статьи:")
    articles_info = []
    
    for i, article in enumerate(root.findall('.//PubmedArticle'), 1):
        pmid_elem = article.find('.//PMID')
        title_elem = article.find('.//ArticleTitle')
        date_elem = article.find('.//PubDate')
        
        pmid = pmid_elem.text if pmid_elem is not None else 'N/A'
        title = title_elem.text if title_elem is not None else 'N/A'
        
        year = date_elem.find('Year')
        year_text = year.text if year is not None else 'N/A'
        
        print(f"{i}. PMID: {pmid} ({year_text})")
        print(f"   {title[:70]}...")
        
        articles_info.append({'pmid': pmid, 'year': year_text, 'title': title})
    
    with open(f'{GENE_NAME}_publications.json', 'w') as f:
        json.dump(articles_info, f, indent=2)

print(f"\n\nВыводы:")
print(f"- Для {GENE_NAME} найдено {len(proteins)} белковых записей")
print(f"- Основной белок имеет {len(features)} аннотированных features")
print(f"- Существует {total_count} публикаций о терапии")
