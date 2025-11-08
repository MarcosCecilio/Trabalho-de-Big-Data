#!/usr/bin/env python3
"""
Dashboard Web para Análise de Notas Fiscais Eletrônicas de Goiás
Disciplina: Tópicos de Big Data em Python
Instituição: Estácio de Sá de Goiás
"""

from flask import Flask, render_template, jsonify
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Backend não-interativo para servidor
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os
import io
import base64

app = Flask(__name__)

# Configuração do estilo dos gráficos
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Caminho do arquivo CSV
CSV_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'notas_fiscais_goias_500k.csv')


class AnalisadorNotasFiscais:
    """Classe para análise de dados das notas fiscais"""
    
    def __init__(self, csv_path):
        """Inicializa o analisador carregando os dados"""
        try:
            print(f"Carregando dados de: {csv_path}")
            self.df = pd.read_csv(csv_path)
            self.df['data_emissao'] = pd.to_datetime(self.df['data_emissao'])
            self.df['ano_mes'] = self.df['data_emissao'].dt.to_period('M')
            self.df['ano'] = self.df['data_emissao'].dt.year
            self.df['mes'] = self.df['data_emissao'].dt.month
            print(f"Dados carregados: {len(self.df)} registros")
        except Exception as e:
            print(f"Erro ao carregar dados: {e}")
            raise
    
    def get_estatisticas_gerais(self):
        """Retorna estatísticas gerais do dataset"""
        total_notas = len(self.df)
        notas_autorizadas = len(self.df[self.df['status'] == 'AUTORIZADA'])
        notas_canceladas = len(self.df[self.df['status'] == 'CANCELADA'])
        valor_total = self.df['valor_total_nota'].sum()
        valor_medio = self.df['valor_total_nota'].mean()
        icms_total = self.df['valor_icms'].sum()
        
        return {
            'total_notas': f"{total_notas:,}",
            'notas_autorizadas': f"{notas_autorizadas:,}",
            'notas_canceladas': f"{notas_canceladas:,}",
            'taxa_autorizacao': f"{(notas_autorizadas/total_notas*100):.2f}%",
            'valor_total': f"R$ {valor_total:,.2f}",
            'valor_medio': f"R$ {valor_medio:,.2f}",
            'icms_total': f"R$ {icms_total:,.2f}",
            'periodo': f"{self.df['data_emissao'].min().strftime('%d/%m/%Y')} a {self.df['data_emissao'].max().strftime('%d/%m/%Y')}",
            'emitentes_unicos': len(self.df['cnpj_emitente'].unique()),
            'destinatarios_unicos': len(self.df['cnpj_cpf_destinatario'].unique())
        }
    
    def grafico_1_vendas_por_mes(self):
        """Gráfico 1: Evolução das Vendas por Mês"""
        plt.figure(figsize=(14, 7))
        
        # Agrupa por ano_mes e soma os valores
        vendas_mensais = self.df.groupby('ano_mes')['valor_total_nota'].agg(['sum', 'count'])
        vendas_mensais.index = vendas_mensais.index.to_timestamp()
        
        # Cria subplot com 2 gráficos
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
        
        # Gráfico 1: Valor Total de Vendas por Mês
        ax1.plot(vendas_mensais.index, vendas_mensais['sum'], marker='o', linewidth=2, markersize=6, color='#2E86AB')
        ax1.fill_between(vendas_mensais.index, vendas_mensais['sum'], alpha=0.3, color='#2E86AB')
        ax1.set_title('Evolução do Valor Total de Vendas por Mês', fontsize=16, fontweight='bold', pad=20)
        ax1.set_xlabel('Período', fontsize=12)
        ax1.set_ylabel('Valor Total (R$)', fontsize=12)
        ax1.grid(True, alpha=0.3)
        ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x/1e6:.1f}M'))
        
        # Adiciona valores no gráfico
        for idx, val in enumerate(vendas_mensais['sum']):
            if idx % 3 == 0:  # Mostra apenas alguns valores para não poluir
                ax1.annotate(f'R$ {val/1e6:.1f}M', 
                           (vendas_mensais.index[idx], val),
                           textcoords="offset points", 
                           xytext=(0,10), 
                           ha='center',
                           fontsize=8)
        
        # Gráfico 2: Quantidade de Notas por Mês
        ax2.bar(vendas_mensais.index, vendas_mensais['count'], color='#A23B72', alpha=0.7)
        ax2.set_title('Quantidade de Notas Fiscais Emitidas por Mês', fontsize=16, fontweight='bold', pad=20)
        ax2.set_xlabel('Período', fontsize=12)
        ax2.set_ylabel('Quantidade de Notas', fontsize=12)
        ax2.grid(True, alpha=0.3, axis='y')
        ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x/1000)}k'))
        
        plt.tight_layout()
        
        # Converte para base64
        return self._fig_to_base64(fig)
    
    def grafico_2_top_emitentes(self):
        """Gráfico 2: Top 10 Emitentes por Valor e Quantidade"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
        
        # Top 10 emitentes por valor
        top_valor = self.df.groupby('razao_social_emitente')['valor_total_nota'].sum().sort_values(ascending=False).head(10)
        
        # Top 10 emitentes por quantidade
        top_quantidade = self.df.groupby('razao_social_emitente').size().sort_values(ascending=False).head(10)
        
        # Gráfico 1: Top por Valor
        bars1 = ax1.barh(range(len(top_valor)), top_valor.values, color='#F18F01')
        ax1.set_yticks(range(len(top_valor)))
        ax1.set_yticklabels(top_valor.index, fontsize=10)
        ax1.set_xlabel('Valor Total (R$)', fontsize=12)
        ax1.set_title('Top 10 Emitentes por Valor Total de Vendas', fontsize=14, fontweight='bold', pad=15)
        ax1.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x/1e6:.1f}M'))
        ax1.grid(True, alpha=0.3, axis='x')
        
        # Adiciona valores nas barras
        for i, bar in enumerate(bars1):
            width = bar.get_width()
            ax1.text(width, bar.get_y() + bar.get_height()/2, 
                    f'R$ {width/1e6:.2f}M',
                    ha='left', va='center', fontsize=9, fontweight='bold')
        
        # Gráfico 2: Top por Quantidade
        bars2 = ax2.barh(range(len(top_quantidade)), top_quantidade.values, color='#C73E1D')
        ax2.set_yticks(range(len(top_quantidade)))
        ax2.set_yticklabels(top_quantidade.index, fontsize=10)
        ax2.set_xlabel('Quantidade de Notas', fontsize=12)
        ax2.set_title('Top 10 Emitentes por Quantidade de Notas', fontsize=14, fontweight='bold', pad=15)
        ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{int(x/1000)}k'))
        ax2.grid(True, alpha=0.3, axis='x')
        
        # Adiciona valores nas barras
        for i, bar in enumerate(bars2):
            width = bar.get_width()
            ax2.text(width, bar.get_y() + bar.get_height()/2, 
                    f'{int(width/1000)}k',
                    ha='left', va='center', fontsize=9, fontweight='bold')
        
        plt.tight_layout()
        return self._fig_to_base64(fig)
    
    def grafico_3_analise_icms_municipios(self):
        """Gráfico 3: Análise de ICMS e Distribuição por Municípios"""
        fig = plt.figure(figsize=(16, 10))
        gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
        
        # Gráfico 1: ICMS por Ano
        ax1 = fig.add_subplot(gs[0, :])
        icms_ano = self.df.groupby('ano')['valor_icms'].sum()
        bars = ax1.bar(icms_ano.index, icms_ano.values, color='#06A77D', alpha=0.8, edgecolor='black', linewidth=1.5)
        ax1.set_title('Arrecadação de ICMS por Ano', fontsize=16, fontweight='bold', pad=20)
        ax1.set_xlabel('Ano', fontsize=12)
        ax1.set_ylabel('Valor ICMS (R$)', fontsize=12)
        ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x/1e6:.1f}M'))
        ax1.grid(True, alpha=0.3, axis='y')
        
        # Adiciona valores nas barras
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'R$ {height/1e6:.1f}M',
                    ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        # Gráfico 2: Top Municípios Emitentes
        ax2 = fig.add_subplot(gs[1, 0])
        top_municipios = self.df.groupby('municipio_emitente').size().sort_values(ascending=False).head(8)
        colors = plt.cm.Set3(range(len(top_municipios)))
        wedges, texts, autotexts = ax2.pie(top_municipios.values, 
                                           labels=top_municipios.index, 
                                           autopct='%1.1f%%',
                                           colors=colors,
                                           startangle=90)
        ax2.set_title('Distribuição de Notas por Município Emitente', fontsize=14, fontweight='bold', pad=15)
        
        # Melhora a legibilidade
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(9)
        
        # Gráfico 3: Status das Notas
        ax3 = fig.add_subplot(gs[1, 1])
        status_counts = self.df['status'].value_counts()
        colors_status = ['#06A77D', '#C73E1D']
        explode = (0.05, 0)
        wedges, texts, autotexts = ax3.pie(status_counts.values, 
                                           labels=status_counts.index,
                                           autopct='%1.2f%%',
                                           colors=colors_status,
                                           explode=explode,
                                           startangle=90,
                                           shadow=True)
        ax3.set_title('Status das Notas Fiscais', fontsize=14, fontweight='bold', pad=15)
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(11)
        
        return self._fig_to_base64(fig)
    
    def _fig_to_base64(self, fig):
        """Converte figura matplotlib para base64"""
        buffer = io.BytesIO()
        fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        plt.close(fig)
        return image_base64


# Instância global do analisador
analisador = None


def inicializar_analisador():
    """Inicializa o analisador de dados"""
    global analisador
    if analisador is None:
        try:
            analisador = AnalisadorNotasFiscais(CSV_PATH)
        except Exception as e:
            print(f"Erro ao inicializar analisador: {e}")
            raise


@app.route('/')
def index():
    """Página principal do dashboard"""
    try:
        inicializar_analisador()
        stats = analisador.get_estatisticas_gerais()
        return render_template('index.html', stats=stats)
    except Exception as e:
        return f"Erro ao carregar dashboard: {str(e)}", 500


@app.route('/api/grafico1')
def api_grafico1():
    """API para retornar gráfico 1"""
    try:
        inicializar_analisador()
        imagem = analisador.grafico_1_vendas_por_mes()
        return jsonify({'imagem': imagem})
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/grafico2')
def api_grafico2():
    """API para retornar gráfico 2"""
    try:
        inicializar_analisador()
        imagem = analisador.grafico_2_top_emitentes()
        return jsonify({'imagem': imagem})
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/grafico3')
def api_grafico3():
    """API para retornar gráfico 3"""
    try:
        inicializar_analisador()
        imagem = analisador.grafico_3_analise_icms_municipios()
        return jsonify({'imagem': imagem})
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


@app.route('/api/estatisticas')
def api_estatisticas():
    """API para retornar estatísticas gerais"""
    try:
        inicializar_analisador()
        stats = analisador.get_estatisticas_gerais()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'erro': str(e)}), 500


if __name__ == '__main__':
    print("=" * 80)
    print("Dashboard de Análise de Notas Fiscais de Goiás")
    print("Disciplina: Tópicos de Big Data em Python")
    print("Instituição: Estácio de Sá de Goiás")
    print("=" * 80)
    print(f"\nArquivo CSV: {CSV_PATH}")
    print("\nIniciando servidor Flask...")
    print("Acesse: http://localhost:8080")
    print("=" * 80)
    
    app.run(debug=True, host='0.0.0.0', port=8080)
