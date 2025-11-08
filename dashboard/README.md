# Dashboard de Análise de Notas Fiscais Eletrônicas de Goiás

## Disciplina: Tópicos de Big Data em Python
**Instituição:** Estácio de Sá de Goiás  
**Professor:** Fabio Lopes Viera

---

## Sobre o Projeto

Este projeto é uma atividade extensionista que desenvolve um dashboard web interativo para análise de **500.000 Notas Fiscais Eletrônicas (NF-e)** do Estado de Goiás. O sistema processa dados em larga escala utilizando Python, pandas, matplotlib e Flask.

## Funcionalidades

### Estatísticas Gerais
- Total de notas fiscais processadas
- Taxa de autorização de notas
- Valor total de vendas
- ICMS arrecadado
- Análise de emitentes e destinatários

### Visualizações (3 Gráficos Principais)

1. **Gráfico 1: Evolução das Vendas Mensais**
   - Análise temporal do valor total de vendas
   - Quantidade de notas emitidas por período
   - Tendências de crescimento

2. **Gráfico 2: Top 10 Emitentes**
   - Ranking por valor total de vendas
   - Ranking por quantidade de notas emitidas
   - Análise comparativa

3. **Gráfico 3: Análise de ICMS e Distribuição**
   - Arrecadação de ICMS por ano
   - Distribuição geográfica por município
   - Status das notas fiscais

## Tecnologias Utilizadas

- **Python 3.12+**
- **Flask** - Framework web
- **Pandas** - Processamento de dados
- **Matplotlib** - Geração de gráficos
- **Seaborn** - Visualizações estatísticas
- **HTML/CSS/JavaScript** - Interface web

## Estrutura do Projeto

```
nfs/
├── main.py                          # Gerador de notas fiscais
├── notas_fiscais_goias_500k.csv    # Base de dados (500k registros)
├── requirements.txt                 # Dependências Python
└── dashboard/
    ├── app.py                       # Aplicação Flask
    ├── templates/
    │   └── index.html              # Interface HTML
    └── static/
        └── css/
            └── style.css           # Estilos CSS
```

## Instalação

### 1. Pré-requisitos
- Python 3.12 ou superior
- pip (gerenciador de pacotes Python)
- Ambiente virtual (recomendado)

### 2. Configurar Ambiente Virtual

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
# No macOS/Linux:
source .venv/bin/activate

# No Windows:
.venv\Scripts\activate
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Instalar Flask (se necessário)

```bash
pip install flask
```

## Como Usar

### 1. Gerar Base de Dados (se ainda não existir)

```bash
python main.py
```

Isso gerará o arquivo `notas_fiscais_goias_500k.csv` com 500.000 registros.

### 2. Executar o Dashboard

```bash
cd dashboard
python app.py
```

### 3. Acessar no Navegador

Abra seu navegador e acesse:
```
http://localhost:8080
```

## API Endpoints

O dashboard disponibiliza os seguintes endpoints:

- `GET /` - Página principal do dashboard
- `GET /api/estatisticas` - Retorna estatísticas gerais em JSON
- `GET /api/grafico1` - Gráfico de evolução de vendas (base64)
- `GET /api/grafico2` - Gráfico de top emitentes (base64)
- `GET /api/grafico3` - Gráfico de ICMS e distribuição (base64)

## Características da Base de Dados

- **500.000 registros** de Notas Fiscais Eletrônicas
- **Período:** Janeiro/2023 a Outubro/2025
- **Localização:** 15 municípios de Goiás
- **Emitentes:** 15 CNPJs diferentes
- **Produtos:** 15 categorias de produtos
- **Status:** 95% autorizadas, 5% canceladas

### Campos do CSV

- Número da nota, série, chave de acesso
- Data e hora de emissão
- CNPJ emitente e destinatário
- Razão social e município
- CFOP e natureza da operação
- Valores: produtos, ICMS, total
- Status e protocolo de autorização
- Informações do primeiro item

## Conceitos de Big Data Aplicados

### 1. Herança e Polimorfismo em Python
- Classe `AnalisadorNotasFiscais` encapsula toda lógica de análise
- Métodos especializados para cada tipo de visualização
- Reutilização de código através de herança

### 2. Tratamento de Exceções
- Try/except em todas as operações críticas
- Tratamento de erros de leitura de arquivos
- Mensagens de erro informativas para o usuário

### 3. Processamento de Grande Volume de Dados
- Uso de pandas para manipulação eficiente de 500k registros
- Agregações e agrupamentos otimizados
- Cache de dados em memória

## Demonstração de Conceitos

### Exemplo de Herança
```python
class AnalisadorNotasFiscais:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
    
    def get_estatisticas_gerais(self):
        # Análise geral dos dados
        pass
```

### Exemplo de Tratamento de Exceções
```python
try:
    self.df = pd.read_csv(csv_path)
except Exception as e:
    print(f"Erro ao carregar dados: {e}")
    raise
```

### Exemplo de Processamento em Larga Escala
```python
# Agregação eficiente de 500k registros
vendas_mensais = self.df.groupby('ano_mes')['valor_total_nota'].sum()
```

## Requisitos do Projeto Atendidos

✅ Extração de pelo menos 500.000 arquivos de Nota Fiscal  
✅ Criação de site em Python capaz de ler e processar os dados  
✅ Geração de três gráficos diferentes a partir das informações  
✅ Aplicação de conceitos de herança e polimorfismo  
✅ Implementação de tratamento de exceções  
✅ Uso de Big Data com pandas e visualizações  

## Atividade Extensionista

Este projeto faz parte de uma atividade extensionista da Estácio de Sá de Goiás, em consonância com o Plano Nacional de Educação. A metodologia aplicada é baseada em projetos (Project-Based Learning).

### Competências Desenvolvidas

- Manipulação de grandes volumes de dados
- Desenvolvimento web com Python
- Visualização de dados estatísticos
- Aplicação de POO em Python
- Tratamento robusto de exceções
- Deploy de aplicações web

## Observações Importantes

- Este é um projeto educacional com dados sintéticos
- Não há cobrança de remuneração de qualquer natureza
- Os resultados são para fins acadêmicos e de aprendizagem
- Implementação em produção requer ART de profissional habilitado

## Autor

Projeto desenvolvido como atividade da disciplina **Tópicos de Big Data em Python**  
**Estácio de Sá de Goiás**

---

## Suporte

Em caso de dúvidas ou problemas:
1. Verifique se todas as dependências estão instaladas
2. Certifique-se de que o arquivo CSV foi gerado corretamente
3. Verifique se a porta 8080 está disponível
4. Consulte o professor responsável

## Licença

Projeto educacional - Estácio de Sá de Goiás © 2025
