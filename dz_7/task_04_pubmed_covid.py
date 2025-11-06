"""
Задание 4: Используя API PubMed, найдите 10 самых последних статей 
по запросу "COVID-19 variants". Выведите их ID и заголовки.
"""

import requests
from xml.etree import ElementTree as ET

def search_pubmed(query, retmax=10, sort='date'):
    """Поиск статей в PubMed"""
    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        'db': 'pubmed',
        'term': query,
        'retmax': retmax,
        'retmode': 'json',
        'sort': sort
    }
    
    response = requests.get(base_url, params=params)
    response.raise_for_status()
    
    data = response.json()
    
    if 'esearchresult' in data and 'idlist' in data['esearchresult']:
        return data['esearchresult']['idlist']
    return []

def fetch_article_details(id_list):
    """Получить детальную информацию о статьях"""
    if not id_list:
        return []
    
    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    params = {
        'db': 'pubmed',
        'id': ','.join(id_list),
        'retmode': 'xml'
    }
    
    response = requests.get(base_url, params=params)
    response.raise_for_status()
    
    root = ET.fromstring(response.content)
    articles = []
    
    for article in root.findall('.//PubmedArticle'):
        pmid_elem = article.find('.//PMID')
        title_elem = article.find('.//ArticleTitle')
        date_elem = article.find('.//PubDate')
        
        pmid = pmid_elem.text if pmid_elem is not None else 'N/A'
        title = title_elem.text if title_elem is not None else 'N/A'
        
        year = date_elem.find('Year')
        month = date_elem.find('Month')
        year_text = year.text if year is not None else 'N/A'
        month_text = month.text if month is not None else ''
        date = f"{month_text} {year_text}".strip()
        
        articles.append({
            'PMID': pmid,
            'Title': title,
            'Date': date
        })
    
    return articles

def main():
    query = "COVID-19 variants"
    
    id_list = search_pubmed(query, retmax=10, sort='date')
    articles = fetch_article_details(id_list)
    
    for i, article in enumerate(articles, 1):
        print(f"{i}. PMID: {article['PMID']}")
        print(f"   Дата: {article['Date']}")
        print(f"   {article['Title']}\n")

if __name__ == "__main__":
    main()

