"""
Задание 9: Белок Q8WZ42 (Titin): получить последовательность 
и разбить на строки по 80 символов
"""

import requests

def get_protein_sequence(accession):
    """Получить последовательность белка"""
    url = f"https://www.ebi.ac.uk/proteins/api/proteins/{accession}"
    headers = {'Accept': 'application/json'}
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    data = response.json()
    
    sequence = data.get('sequence', {}).get('sequence', '')
    length = data.get('sequence', {}).get('length', 0)
    name = data.get('protein', {}).get('recommendedName', {}).get('fullName', {}).get('value', 'N/A')
    
    return {'sequence': sequence, 'length': length, 'name': name}

def format_sequence(sequence, line_length=80):
    """Разбить последовательность на строки заданной длины"""
    lines = []
    for i in range(0, len(sequence), line_length):
        lines.append(sequence[i:i+line_length])
    return lines

def main():
    accession = "Q8WZ42"
    
    protein_info = get_protein_sequence(accession)
    
    print(f"{accession}: {protein_info['name']}")
    print(f"Длина: {protein_info['length']} аминокислот\n")
    
    formatted_lines = format_sequence(protein_info['sequence'], 80)
    
    for i, line in enumerate(formatted_lines[:20], 1):
        print(f"{i:4d}: {line}")
    
    if len(formatted_lines) > 20:
        print(f"... еще {len(formatted_lines) - 20} строк")
    
    output_file = f"{accession}_sequence.fasta"
    with open(output_file, 'w') as f:
        f.write(f">{accession} {protein_info['name']}\n")
        for line in formatted_lines:
            f.write(line + "\n")
    
    text_output = f"{accession}_formatted.txt"
    with open(text_output, 'w', encoding='utf-8') as f:
        for i, line in enumerate(formatted_lines, 1):
            f.write(f"{i:4d}: {line}\n")

if __name__ == "__main__":
    main()

