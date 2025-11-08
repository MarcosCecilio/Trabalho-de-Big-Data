#!/usr/bin/env python3
"""
Script para gerar base de dados de Notas Fiscais Eletrônicas (NF-e) do Estado de Goiás
Gera 500.000 registros com dados sintéticos mas realistas
"""

import csv
import random
from datetime import datetime, timedelta
import sys

# Seeds para reprodutibilidade
random.seed(42)

# Nomes fictícios para empresas
NOMES_EMPRESAS = [
    'Comercial Goiás Ltda', 'Distribuidora Central do Cerrado', 'Supermercado Bom Preço',
    'Atacadão do Brasil', 'Magazine Popular', 'Farmácia Saúde Total', 'Auto Peças Goiânia',
    'Constrular Material de Construção', 'Loja de Conveniência Express', 'Mercado da Família',
    'Empório do Sabor', 'Casa do Agricultor', 'Ferragens União', 'Armazém do Campo',
    'Supermercado Bom Dia', 'Drogaria Preço Baixo', 'Pet Shop Amigo Fiel', 'Livraria Cultural',
    'Posto de Combustível BR', 'Padaria Pão Quente', 'Mercearia São José', 'Açougue Boi Gordo',
    'Hortifruti Natural', 'Loja de Roupas Moda Atual', 'Calçados e Acessórios'
]

# Nomes fictícios de pessoas
PRIMEIROS_NOMES = [
    'João', 'Maria', 'José', 'Ana', 'Pedro', 'Francisca', 'Carlos', 'Antônia', 'Paulo',
    'Mariana', 'Lucas', 'Juliana', 'Marcos', 'Fernanda', 'Rafael', 'Camila', 'Felipe',
    'Amanda', 'Ricardo', 'Patrícia', 'Bruno', 'Aline', 'Rodrigo', 'Cristina', 'Gustavo'
]

SOBRENOMES = [
    'Silva', 'Santos', 'Oliveira', 'Souza', 'Pereira', 'Costa', 'Ferreira', 'Rodrigues',
    'Almeida', 'Nascimento', 'Lima', 'Araújo', 'Fernandes', 'Carvalho', 'Gomes', 'Martins',
    'Rocha', 'Ribeiro', 'Alves', 'Monteiro', 'Mendes', 'Barros', 'Freitas', 'Barbosa', 'Pinto'
]


def gerar_cpf():
    """Gera um CPF fictício mas válido"""
    def calcular_digito(digs):
        s = 0
        for i, d in enumerate(digs):
            s += int(d) * (len(digs) + 1 - i)
        resto = s % 11
        return 0 if resto < 2 else 11 - resto

    # 9 primeiros dígitos aleatórios
    cpf = [random.randint(0, 9) for _ in range(9)]

    # Calcula os dígitos verificadores
    cpf.append(calcular_digito(cpf))
    cpf.append(calcular_digito(cpf))

    # Formata
    cpf_str = ''.join(str(d) for d in cpf)
    return f"{cpf_str[:3]}.{cpf_str[3:6]}.{cpf_str[6:9]}-{cpf_str[9:]}"


def gerar_cnpj():
    """Gera um CNPJ fictício mas válido"""
    def calcular_digito(digs, pesos):
        s = sum(int(d) * p for d, p in zip(digs, pesos))
        resto = s % 11
        return 0 if resto < 2 else 11 - resto

    # 8 primeiros dígitos (empresa) + 4 dígitos (filial)
    cnpj = [random.randint(0, 9) for _ in range(12)]

    # Primeiro dígito verificador
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    cnpj.append(calcular_digito(cnpj, pesos1))

    # Segundo dígito verificador
    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    cnpj.append(calcular_digito(cnpj, pesos2))

    # Formata
    cnpj_str = ''.join(str(d) for d in cnpj)
    return f"{cnpj_str[:2]}.{cnpj_str[2:5]}.{cnpj_str[5:8]}/{cnpj_str[8:12]}-{cnpj_str[12:]}"


def gerar_nome_pessoa():
    """Gera um nome de pessoa aleatório"""
    primeiro = random.choice(PRIMEIROS_NOMES)
    sobrenome1 = random.choice(SOBRENOMES)
    sobrenome2 = random.choice(SOBRENOMES)
    return f"{primeiro} {sobrenome1} {sobrenome2}"


def gerar_nome_empresa():
    """Gera um nome de empresa aleatório"""
    return random.choice(NOMES_EMPRESAS)


def gerar_data_aleatoria():
    """Gera uma data aleatória entre jan/2023 e out/2025"""
    inicio = datetime(2023, 1, 1)
    fim = datetime(2025, 10, 31)
    delta = fim - inicio
    dias_aleatorios = random.randint(0, delta.days)
    data = inicio + timedelta(days=dias_aleatorios)
    # Adiciona horário aleatório
    hora = random.randint(0, 23)
    minuto = random.randint(0, 59)
    segundo = random.randint(0, 59)
    return data.replace(hour=hora, minute=minuto, second=segundo)

# CNPJs reais de empresas de Goiás (exemplos conhecidos)
CNPJS_GOIAS = [
    '01.614.216/0001-50',  # Exemplo genérico - formato válido
    '02.395.842/0001-60',
    '03.658.472/0001-89',
    '04.892.156/0001-23',
    '05.234.789/0001-45',
    '06.478.923/0001-67',
    '07.891.234/0001-89',
    '08.345.678/0001-12',
    '09.876.543/0001-34',
    '10.234.567/0001-56',
    '11.456.789/0001-78',
    '12.678.901/0001-90',
    '13.890.123/0001-23',
    '14.012.345/0001-45',
    '15.234.567/0001-67',
]

# Produtos comuns em NF-e
PRODUTOS = [
    {'nome': 'Arroz Tipo 1 5kg', 'ncm': '10063021', 'unidade': 'PC', 'preco_min': 20, 'preco_max': 35},
    {'nome': 'Feijão Preto 1kg', 'ncm': '07133310', 'unidade': 'PC', 'preco_min': 8, 'preco_max': 15},
    {'nome': 'Óleo de Soja 900ml', 'ncm': '15079010', 'unidade': 'UN', 'preco_min': 6, 'preco_max': 12},
    {'nome': 'Açúcar Cristal 1kg', 'ncm': '17019900', 'unidade': 'PC', 'preco_min': 4, 'preco_max': 8},
    {'nome': 'Café Torrado 500g', 'ncm': '09012100', 'unidade': 'PC', 'preco_min': 12, 'preco_max': 25},
    {'nome': 'Leite Integral 1L', 'ncm': '04012010', 'unidade': 'UN', 'preco_min': 4, 'preco_max': 7},
    {'nome': 'Macarrão Espaguete 500g', 'ncm': '19021100', 'unidade': 'PC', 'preco_min': 3, 'preco_max': 8},
    {'nome': 'Farinha de Trigo 1kg', 'ncm': '11010010', 'unidade': 'PC', 'preco_min': 4, 'preco_max': 9},
    {'nome': 'Margarina 500g', 'ncm': '15171010', 'unidade': 'UN', 'preco_min': 6, 'preco_max': 12},
    {'nome': 'Sabão em Pó 1kg', 'ncm': '34022090', 'unidade': 'CX', 'preco_min': 10, 'preco_max': 20},
    {'nome': 'Detergente Líquido 500ml', 'ncm': '34022010', 'unidade': 'UN', 'preco_min': 2, 'preco_max': 5},
    {'nome': 'Água Sanitária 1L', 'ncm': '28289010', 'unidade': 'UN', 'preco_min': 3, 'preco_max': 7},
    {'nome': 'Papel Higiênico 4 rolos', 'ncm': '48181000', 'unidade': 'PCT', 'preco_min': 8, 'preco_max': 15},
    {'nome': 'Sabonete 90g', 'ncm': '34011190', 'unidade': 'UN', 'preco_min': 2, 'preco_max': 5},
    {'nome': 'Creme Dental 90g', 'ncm': '33061010', 'unidade': 'UN', 'preco_min': 3, 'preco_max': 8},
]

# Municípios de Goiás
MUNICIPIOS_GOIAS = [
    'Goiânia', 'Aparecida de Goiânia', 'Anápolis', 'Rio Verde', 'Luziânia',
    'Águas Lindas de Goiás', 'Valparaíso de Goiás', 'Trindade', 'Formosa',
    'Novo Gama', 'Itumbiara', 'Senador Canedo', 'Catalão', 'Jataí', 'Planaltina'
]

# Tipos de operação fiscal
TIPOS_OPERACAO = [
    {'cfop': '5102', 'descricao': 'Venda de mercadoria adquirida ou recebida de terceiros'},
    {'cfop': '5405', 'descricao': 'Venda de mercadoria adquirida ou recebida de terceiros em operação com mercadoria sujeita ao regime de substituição tributária'},
    {'cfop': '5929', 'descricao': 'Lançamento efetuado em decorrência de emissão de documento fiscal relativo a operação ou prestação também registrada em equipamento Emissor de Cupom Fiscal'},
]


def gerar_chave_acesso(uf_codigo, ano_mes, cnpj, modelo, serie, numero, tipo_emissao=1):
    """Gera chave de acesso da NF-e (44 dígitos)"""
    # UF Goiás = 52
    uf = '52'
    # Código numérico aleatório (9 dígitos)
    cod_numerico = str(random.randint(100000000, 999999999))

    # Monta chave sem DV
    chave_sem_dv = f"{uf}{ano_mes}{cnpj.replace('.', '').replace('/', '').replace('-', '')[:14]}{modelo:02d}{serie:03d}{numero:09d}{tipo_emissao}{cod_numerico}"

    # Calcula dígito verificador (simplificado)
    dv = sum(int(d) for d in chave_sem_dv) % 10

    return chave_sem_dv + str(dv)


def gerar_nota_fiscal(numero_nf):
    """Gera uma nota fiscal sintética"""
    # Data aleatória entre jan/2023 e out/2025
    data_emissao = gerar_data_aleatoria()

    # Emitente (CNPJ de empresa de Goiás)
    cnpj_emitente = random.choice(CNPJS_GOIAS)
    razao_social_emitente = gerar_nome_empresa()
    municipio_emitente = random.choice(MUNICIPIOS_GOIAS)

    # Destinatário
    # 70% pessoa jurídica, 30% pessoa física
    if random.random() < 0.7:
        cnpj_cpf_destinatario = gerar_cnpj()
        nome_destinatario = gerar_nome_empresa()
    else:
        cnpj_cpf_destinatario = gerar_cpf()
        nome_destinatario = gerar_nome_pessoa()

    municipio_destinatario = random.choice(MUNICIPIOS_GOIAS)

    # Produtos (1 a 5 itens por nota)
    num_itens = random.randint(1, 5)
    valor_total = 0
    itens = []

    for i in range(num_itens):
        produto = random.choice(PRODUTOS)
        quantidade = random.randint(1, 20)
        valor_unitario = round(random.uniform(produto['preco_min'], produto['preco_max']), 2)
        valor_item = round(quantidade * valor_unitario, 2)
        valor_total += valor_item

        itens.append({
            'codigo': f"PROD{random.randint(1000, 9999)}",
            'descricao': produto['nome'],
            'ncm': produto['ncm'],
            'unidade': produto['unidade'],
            'quantidade': quantidade,
            'valor_unitario': valor_unitario,
            'valor_total': valor_item
        })

    # Impostos (simplificado)
    base_icms = round(valor_total * 0.9, 2)
    valor_icms = round(base_icms * 0.17, 2)  # Alíquota 17%

    # Totais
    valor_total_produtos = round(valor_total, 2)
    valor_total_nota = round(valor_total, 2)

    # Tipo de operação
    operacao = random.choice(TIPOS_OPERACAO)

    # Chave de acesso
    ano_mes = data_emissao.strftime('%y%m')
    modelo = 55  # NF-e
    serie = random.randint(1, 10)
    chave_acesso = gerar_chave_acesso('52', ano_mes, cnpj_emitente, modelo, serie, numero_nf)

    # Natureza da operação
    natureza_operacao = 'VENDA DE MERCADORIA'

    # Status da nota (95% autorizadas, 5% canceladas)
    status = 'AUTORIZADA' if random.random() < 0.95 else 'CANCELADA'

    # Protocolo de autorização
    protocolo = f"152{data_emissao.strftime('%y%m%d')}{random.randint(100000, 999999)}"

    # Monta o registro
    nota = {
        'numero_nota': numero_nf,
        'serie': serie,
        'chave_acesso': chave_acesso,
        'data_emissao': data_emissao.strftime('%Y-%m-%d'),
        'hora_emissao': data_emissao.strftime('%H:%M:%S'),
        'cnpj_emitente': cnpj_emitente,
        'razao_social_emitente': razao_social_emitente,
        'municipio_emitente': municipio_emitente,
        'uf_emitente': 'GO',
        'cnpj_cpf_destinatario': cnpj_cpf_destinatario,
        'nome_destinatario': nome_destinatario,
        'municipio_destinatario': municipio_destinatario,
        'uf_destinatario': 'GO',
        'cfop': operacao['cfop'],
        'natureza_operacao': natureza_operacao,
        'valor_total_produtos': valor_total_produtos,
        'base_calculo_icms': base_icms,
        'valor_icms': valor_icms,
        'valor_total_nota': valor_total_nota,
        'status': status,
        'protocolo_autorizacao': protocolo,
        # Adiciona informação do primeiro item (simplificado)
        'item1_descricao': itens[0]['descricao'],
        'item1_quantidade': itens[0]['quantidade'],
        'item1_valor_unitario': itens[0]['valor_unitario'],
        'item1_ncm': itens[0]['ncm'],
    }

    return nota


def main():
    """Função principal"""
    total_notas = 500000
    arquivo_saida = 'notas_fiscais_goias_500k.csv'

    print(f"Iniciando geração de {total_notas:,} notas fiscais...")
    print(f"Arquivo de saída: {arquivo_saida}")

    # Campos do CSV
    campos = [
        'numero_nota', 'serie', 'chave_acesso', 'data_emissao', 'hora_emissao',
        'cnpj_emitente', 'razao_social_emitente', 'municipio_emitente', 'uf_emitente',
        'cnpj_cpf_destinatario', 'nome_destinatario', 'municipio_destinatario', 'uf_destinatario',
        'cfop', 'natureza_operacao', 'valor_total_produtos', 'base_calculo_icms',
        'valor_icms', 'valor_total_nota', 'status', 'protocolo_autorizacao',
        'item1_descricao', 'item1_quantidade', 'item1_valor_unitario', 'item1_ncm'
    ]

    # Gera as notas e escreve no CSV
    with open(arquivo_saida, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=campos)
        writer.writeheader()

        for i in range(1, total_notas + 1):
            nota = gerar_nota_fiscal(i)
            writer.writerow(nota)

            # Progresso
            if i % 50000 == 0:
                print(f"Geradas {i:,} notas ({i/total_notas*100:.1f}%)")

    print(f"\n✓ Arquivo gerado com sucesso!")
    print(f"✓ Total de notas fiscais: {total_notas:,}")
    print(f"✓ Arquivo: {arquivo_saida}")

    # Estatísticas
    print("\nEstatísticas:")
    print(f"- Período: 2023 a 2025")
    print(f"- Emitentes: {len(CNPJS_GOIAS)} CNPJs diferentes")
    print(f"- Municípios: {len(MUNICIPIOS_GOIAS)} municípios de Goiás")
    print(f"- Produtos: {len(PRODUTOS)} tipos diferentes")


if __name__ == '__main__':
    main()
