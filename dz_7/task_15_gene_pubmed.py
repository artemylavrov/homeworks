"""
Задание 15: Напишите скрипт, который принимает название гена, 
ищет по нему белки у человека, а затем для первого найденного белка 
ищет статьи в PubMed, упоминающие его ген. Выведите ID статей.
"""

import requests
from xml.etree import ElementTree as ET

def search_proteins_by_gene(gene_name, taxid=9606):
    """Поиск белков по гену"""
    url = "https://www.ebi.ac.uk/proteins/api/proteins"
    params = {'gene': gene_name, 'taxid': taxid, 'size': 10}
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    proteins = []
    for protein in data:
        accession = protein.get('accession', 'N/A')
        entry_name = protein.get('id', 'N/A')
        
        gene_info = protein.get('gene', [{}])[0] if protein.get('gene') else {}
        gene_name_from_api = gene_info.get('name', {}).get('value', 'N/A')
        
        full_name = 'N/A'
        if 'protein' in protein:
            recommended = protein['protein'].get('recommendedName', {})
            if 'fullName' in recommended:
                full_name = recommended['fullName'].get('value', 'N/A')
        
        proteins.append({
            'accession': accession,
            'entry_name': entry_name,
            'protein_name': full_name,
            'gene': gene_name_from_api
        })
    
    return proteins

def search_pubmed(query, retmax=20):
    """Поиск статей в PubMed"""
    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        'db': 'pubmed',
        'term': query,
        'retmax': retmax,
        'retmode': 'json',
        'sort': 'relevance'
    }
    
    response = requests.get(base_url, params=params)
    response.raise_for_status()
    
    data = response.json()
    
    if 'esearchresult' in data and 'idlist' in data['esearchresult']:
        count = data['esearchresult'].get('count', 0)
        return data['esearchresult']['idlist'], int(count)
    return [], 0

def main(gene_name=None):
    """Основная функция"""
    if gene_name is None:
        gene_name = "TP53"
    
    print(f"Поиск белков для гена: {gene_name}")
    proteins = search_proteins_by_gene(gene_name)
    
    if not proteins:
        print(f"Белки для гена {gene_name} не найдены")
        return
    
    print(f"Найдено белков: {len(proteins)}\n")
    
    for i, protein in enumerate(proteins, 1):
        print(f"  {i}. {protein['accession']}: {protein['protein_name']}")
    
    first_protein = proteins[0]
    print(f"\nВыбран: {first_protein['accession']}\n")
    
    pubmed_query = f"{gene_name}[Gene Name] AND human[Organism]"
    print(f"Поиск статей: {pubmed_query}")
    
    article_ids, total_count = search_pubmed(pubmed_query, retmax=20)
    
    if article_ids:
        print(f"Найдено статей: {total_count}")
        print(f"\nPubMed IDs ({len(article_ids)}):")
        print(", ".join(article_ids))
        
        output_file = f"{gene_name}_pubmed_articles.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Ген: {gene_name}\n")
            f.write(f"Белок: {first_protein['accession']}\n")
            f.write(f"Найдено статей: {total_count}\n\n")
            f.write(f"PubMed IDs:\n")
            for pmid in article_ids:
                f.write(f"  {pmid}\n")

if __name__ == "__main__":
    import sys
    gene_name = sys.argv[1] if len(sys.argv) > 1 else "TP53"
    main(gene_name)
