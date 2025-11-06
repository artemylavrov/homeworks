"""
Задание 7: Для найденных в задании 4 статей получите более подробную информацию,
используя Eutils API. Извлеките имена авторов для каждой статьи.
"""

import requests
from xml.etree import ElementTree as ET

def search_pubmed(query, retmax=10):
    """Поиск статей в PubMed"""
    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        'db': 'pubmed',
        'term': query,
        'retmax': retmax,
        'retmode': 'json',
        'sort': 'date'
    }
    
    response = requests.get(base_url, params=params)
    response.raise_for_status()
    data = response.json()
    
    if 'esearchresult' in data and 'idlist' in data['esearchresult']:
        return data['esearchresult']['idlist']
    return []

def fetch_article_authors(id_list):
    """Получить авторов для списка статей"""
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
    articles_data = []
    
    for article in root.findall('.//PubmedArticle'):
        pmid_elem = article.find('.//PMID')
        pmid = pmid_elem.text if pmid_elem is not None else 'N/A'
        
        title_elem = article.find('.//ArticleTitle')
        title = title_elem.text if title_elem is not None else 'N/A'
        
        authors = []
        author_list = article.find('.//AuthorList')
        
        if author_list is not None:
            for author in author_list.findall('Author'):
                last_name = author.find('LastName')
                fore_name = author.find('ForeName')
                initials = author.find('Initials')
                
                if last_name is not None:
                    if fore_name is not None:
                        author_name = f"{last_name.text} {fore_name.text}"
                    elif initials is not None:
                        author_name = f"{last_name.text} {initials.text}"
                    else:
                        author_name = last_name.text
                    
                    authors.append(author_name)
                else:
                    collective = author.find('CollectiveName')
                    if collective is not None:
                        authors.append(collective.text)
        
        articles_data.append({
            'pmid': pmid,
            'title': title,
            'authors': authors
        })
    
    return articles_data

def main():
    query = "COVID-19 variants"
    
    id_list = search_pubmed(query, retmax=10)
    articles = fetch_article_authors(id_list)
    
    for i, article in enumerate(articles, 1):
        print(f"{i}. PMID: {article['pmid']}")
        print(f"   {article['title'][:80]}...")
        
        if article['authors']:
            print(f"   Авторы: {', '.join(article['authors'][:3])}")
            if len(article['authors']) > 3:
                print(f"   ... и еще {len(article['authors']) - 3} авторов")
        print()
    
    with open('articles_authors.txt', 'w', encoding='utf-8') as f:
        for article in articles:
            f.write(f"PMID: {article['pmid']}\n")
            f.write(f"{article['title']}\n")
            f.write(f"Авторы: {', '.join(article['authors'])}\n\n")

if __name__ == "__main__":
    main()

