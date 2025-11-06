#!/bin/bash

# Задание 16: Напишите bash-скрипт, который с помощью curl и jq 
# извлекает accession ID из заранее сохраненного JSON-файла 
# с данными белка и выводит его.

ACCESSION="P04637"
JSON_FILE="protein_${ACCESSION}.json"

echo "Получение данных о белке $ACCESSION"

curl -s -H "Accept: application/json" \
    "https://www.ebi.ac.uk/proteins/api/proteins/$ACCESSION" \
    -o "$JSON_FILE"

echo "Данные сохранены в $JSON_FILE"
echo ""

if command -v jq &> /dev/null; then
    echo "Извлечение данных с помощью jq:"
    echo ""
    
    ACCESSION_ID=$(jq -r '.accession' "$JSON_FILE")
    
    echo "Accession ID: $ACCESSION_ID"
    echo "Entry Name: $(jq -r '.id' "$JSON_FILE")"
    echo "Organism: $(jq -r '.organism.names[0].value' "$JSON_FILE")"
    echo "Protein Name: $(jq -r '.protein.recommendedName.fullName.value' "$JSON_FILE")"
    echo "Length: $(jq -r '.sequence.length' "$JSON_FILE") аминокислот"
    
    echo ""
    echo "Дополнительные примеры:"
    
    echo "Multiple fields:"
    jq -r '{accession, id, organism: .organism.names[0].value}' "$JSON_FILE"
    
    echo ""
else
    echo "jq не установлен. Использую grep:"
    
    ACCESSION_ID=$(grep -o '"accession"[[:space:]]*:[[:space:]]*"[^"]*"' "$JSON_FILE" | \
                   head -1 | \
                   sed 's/.*"accession"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/')
    
    echo "Accession ID: $ACCESSION_ID"
fi

echo ""
echo "Получение данных для нескольких белков:"

PROTEINS=("P05067" "P10636" "P01308")

for PROT in "${PROTEINS[@]}"; do
    FILE="protein_${PROT}.json"
    echo "Получение $PROT..."
    
    curl -s -H "Accept: application/json" \
        "https://www.ebi.ac.uk/proteins/api/proteins/$PROT" \
        -o "$FILE"
    
    if command -v jq &> /dev/null; then
        ACC=$(jq -r '.accession' "$FILE")
        NAME=$(jq -r '.protein.recommendedName.fullName.value' "$FILE")
        echo "  $FILE: $ACC - $NAME"
    else
        echo "  $FILE сохранен"
    fi
done

echo ""
echo "Готово!"
