#!/bin/bash
# Script para executar o Dashboard de Notas Fiscais
# Estácio de Sá de Goiás - Tópicos de Big Data em Python

echo "=================================================="
echo "Dashboard de Notas Fiscais de Goiás"
echo "Estácio de Sá de Goiás"
echo "=================================================="
echo ""

# Verifica se o arquivo CSV existe
if [ ! -f "../notas_fiscais_goias_500k.csv" ]; then
    echo "⚠️  Arquivo de dados não encontrado!"
    echo "Gerando base de dados com 500.000 notas fiscais..."
    cd ..
    python main.py
    cd dashboard
    echo ""
fi

echo "Iniciando servidor Flask..."
echo "Acesse no navegador: http://localhost:5000"
echo ""
echo "Pressione Ctrl+C para encerrar"
echo "=================================================="
echo ""

python app.py
