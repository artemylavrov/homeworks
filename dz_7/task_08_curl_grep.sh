#!/bin/bash

# Задание 8: Напишите команду curl, которая получает данные о белке, 
# выполняет поиск по слову "phosphorylation" в ответе 
# и выводит строки, содержащие это слово.

ACCESSION="P04637"
SEARCH_WORD="phosphorylation"

echo "Белок: $ACCESSION"
echo "Поиск слова: $SEARCH_WORD"
echo ""

URL="https://www.ebi.ac.uk/proteins/api/features/$ACCESSION"

echo "Результаты поиска:"
echo ""

curl -s -H "Accept: application/json" "$URL" | grep -i "$SEARCH_WORD" | head -20

echo ""

if command -v jq &> /dev/null; then
    echo "Структурированный поиск (jq):"
    echo ""
    
    curl -s -H "Accept: application/json" "$URL" | \
        jq -r '.features[] | select(.description | test("phosphorylation"; "i")) | 
               "Type: \(.type)\nDescription: \(.description)\nPosition: \(.begin)-\(.end)\n"' | \
        head -50
    
    echo ""
    
    COUNT=$(curl -s -H "Accept: application/json" "$URL" | \
            jq '[.features[] | select(.description | test("phosphorylation"; "i"))] | length')
    
    echo "Найдено phosphorylation sites: $COUNT"
fi

OUTPUT_FILE="${ACCESSION}_phosphorylation.txt"
curl -s -H "Accept: application/json" "$URL" | grep -i "$SEARCH_WORD" > "$OUTPUT_FILE"

echo ""
echo "Результаты сохранены в: $OUTPUT_FILE"
