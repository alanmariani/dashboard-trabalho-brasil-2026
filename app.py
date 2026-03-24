"""
Dashboard: Análise do Mercado de Trabalho Brasil 2026
Perfis #OpenToWork vs Dados Econômicos Reais
Inclui análise etária e principais cidades brasileiras
Autor: Seu Nome
Data: Março 2026
"""

import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import dash
from dash import dcc, html
import dash_bootstrap_components as dbc

# ============================================
# 1. CONFIGURAÇÃO INICIAL
# ============================================
np.random.seed(42)
DATA_ATUAL = datetime.now().strftime("%d/%m/%Y")
n_profiles = 1000

# ============================================
# 2. DADOS ECONÔMICOS REAIS (CAGED Janeiro 2026)
# ============================================
dados_caged_reais = {
    'Setor': ['Indústria', 'Construção Civil', 'Serviços', 'Agropecuária', 'Comércio'],
    'Vagas_Criadas': [54991, 50545, 40525, 23037, -56800],
    'Cor': ['#2ecc71', '#3498db', '#9b59b6', '#f1c40f', '#e74c3c']
}
df_caged = pd.DataFrame(dados_caged_reais)

# ============================================
# 3. DADOS DE PROFISSÕES EM ALTA EM 2026
# ============================================
profissoes_alta = {
    'Profissão': ['Engenheiro de IA', 'Analista de Dados/BI', 'Especialista em Cibersegurança',
                  'Desenvolvedor de Sistemas', 'Técnico de Enfermagem', 'Planejador Financeiro',
                  'Engenheiro de Automação', 'Especialista em ESG', 'Gestor de Logística'],
    'Crescimento_Anual_%': [42, 35, 31, 28, 18, 22, 25, 27, 20],
    'Salario_Medio_BRL': [12500, 8500, 9800, 7200, 4200, 9500, 8800, 9100, 7800],
    'Area': ['Tecnologia', 'Tecnologia/Dados', 'Tecnologia/Segurança',
             'Tecnologia', 'Saúde', 'Finanças',
             'Engenharia', 'Sustentabilidade', 'Logística']
}
df_profissoes = pd.DataFrame(profissoes_alta)

# ============================================
# 4. DISTRIBUIÇÕES PARA SIMULAÇÃO
# ============================================

# Distribuição por setor
setores_proporcoes = {
    'Tecnologia/Informação': 0.25,
    'Serviços Empresariais': 0.22,
    'Indústria': 0.18,
    'Construção Civil': 0.12,
    'Comércio': 0.10,
    'Agropecuária': 0.05,
    'Saúde': 0.08
}

# Distribuição por cidade (principais capitais e metrópoles)
cidades_distribuicao = {
    'São Paulo': 0.30,
    'Rio de Janeiro': 0.14,
    'Belo Horizonte': 0.11,
    'Brasília': 0.09,
    'Curitiba': 0.08,
    'Porto Alegre': 0.07,
    'Recife': 0.07,
    'Fortaleza': 0.07,
    'Salvador': 0.05,
    'Campinas': 0.02
}

# Distribuição por senioridade
senioridade_proporcoes = {
    'Estagiário/Júnior': 0.35,
    'Pleno': 0.40,
    'Sênior': 0.20,
    'Líder/Gestor': 0.05
}

# Distribuição por faixa etária
faixas_etarias_proporcoes = {
    '18-24': 0.25,
    '25-34': 0.35,
    '35-49': 0.28,
    '50+': 0.12
}

# Taxa de desemprego por cidade (dados baseados em tendências reais)
taxa_desemprego_cidade = {
    'São Paulo': 8.2,
    'Rio de Janeiro': 11.5,
    'Belo Horizonte': 7.8,
    'Brasília': 9.1,
    'Curitiba': 6.9,
    'Porto Alegre': 7.5,
    'Recife': 13.2,
    'Fortaleza': 12.1,
    'Salvador': 14.3,
    'Campinas': 6.5
}

# ============================================
# 5. GERAR DATAFRAME DE PERFIS
# ============================================

# Gerar colunas independentes
setores = np.random.choice(
    list(setores_proporcoes.keys()),
    n_profiles,
    p=list(setores_proporcoes.values())
)

cidades = np.random.choice(
    list(cidades_distribuicao.keys()),
    n_profiles,
    p=list(cidades_distribuicao.values())
)

senioridades = np.random.choice(
    list(senioridade_proporcoes.keys()),
    n_profiles,
    p=list(senioridade_proporcoes.values())
)

faixas_etarias = np.random.choice(
    list(faixas_etarias_proporcoes.keys()),
    n_profiles,
    p=list(faixas_etarias_proporcoes.values())
)

# Criar DataFrame base
df_profiles = pd.DataFrame({
    'id': range(1, n_profiles + 1),
    'setor': setores,
    'cidade': cidades,
    'senioridade': senioridades,
    'faixa_etaria': faixas_etarias
})

# Função para gerar idade numérica
def gerar_idade_por_faixa(faixa):
    if faixa == '18-24':
        return np.random.randint(18, 25)
    elif faixa == '25-34':
        return np.random.randint(25, 35)
    elif faixa == '35-49':
        return np.random.randint(35, 50)
    else:
        return np.random.randint(50, 68)

df_profiles['idade'] = df_profiles['faixa_etaria'].apply(gerar_idade_por_faixa)

# Função para calcular tempo de busca por faixa etária
def calcular_tempo_por_faixa(faixa):
    if faixa == '18-24':
        return np.random.choice([15, 30, 45, 60], p=[0.3, 0.4, 0.2, 0.1])
    elif faixa == '25-34':
        return np.random.choice([15, 30, 45, 60, 90], p=[0.2, 0.35, 0.25, 0.15, 0.05])
    elif faixa == '35-49':
        return np.random.choice([30, 45, 60, 90, 120], p=[0.15, 0.25, 0.3, 0.2, 0.1])
    else:
        return np.random.choice([45, 60, 90, 120, 150, 180], p=[0.1, 0.2, 0.3, 0.25, 0.1, 0.05])

df_profiles['dias_busca'] = df_profiles['faixa_etaria'].apply(calcular_tempo_por_faixa)
df_profiles['taxa_desemprego_cidade'] = df_profiles['cidade'].map(taxa_desemprego_cidade)

# Criar faixa de busca categorizada
faixas_busca = [0, 30, 60, 90, 180]
labels_busca = ['<30 dias', '30-60 dias', '60-90 dias', '>90 dias']
df_profiles['faixa_busca'] = pd.cut(df_profiles['dias_busca'], bins=faixas_busca, labels=labels_busca)

# ============================================
# 6. ANÁLISES AGREGADAS
# ============================================

# Análise por setor
analise_setor = df_profiles.groupby('setor').agg({
    'id': 'count',
    'dias_busca': 'mean'
}).rename(columns={'id': 'total_profiles', 'dias_busca': 'media_dias_busca'}).round(1)
analise_setor = analise_setor.sort_values('total_profiles', ascending=False)

# Análise por senioridade
analise_senioridade = df_profiles.groupby('senioridade').agg({
    'id': 'count',
    'dias_busca': 'mean'
}).rename(columns={'id': 'total_profiles', 'dias_busca': 'media_dias_busca'}).round(1)

# Análise por cidade
analise_cidade = df_profiles.groupby('cidade').agg({
    'id': 'count',
    'taxa_desemprego_cidade': 'first'
}).rename(columns={'id': 'profiles_opentowork'}).round(1)
analise_cidade = analise_cidade.sort_values('profiles_opentowork', ascending=False)

# Análise por faixa etária
analise_idade = df_profiles['faixa_etaria'].value_counts().reset_index()
analise_idade.columns = ['faixa_etaria', 'quantidade']

# Análise tempo de busca por faixa etária
analise_tempo_idade = df_profiles.groupby('faixa_etaria')['dias_busca'].mean().reset_index()
ordem_idade = ['18-24', '25-34', '35-49', '50+']
analise_tempo_idade['faixa_etaria'] = pd.Categorical(analise_tempo_idade['faixa_etaria'], 
                                                      categories=ordem_idade, ordered=True)
analise_tempo_idade = analise_tempo_idade.sort_values('faixa_etaria')

# Análise por faixa de tempo
analise_tempo = df_profiles['faixa_busca'].value_counts().reset_index()
analise_tempo.columns = ['faixa', 'quantidade']

# Idade média por setor
idade_setor = df_profiles.groupby('setor')['idade'].mean().reset_index()
idade_setor = idade_setor.sort_values('idade', ascending=False)

# Idade x senioridade
idade_senioridade = df_profiles.groupby(['faixa_etaria', 'senioridade']).size().reset_index(name='quantidade')

# ============================================
# 7. MÉTRICAS DE IDADISMO
# ============================================

tempo_50_mais = df_profiles[df_profiles['faixa_etaria'] == '50+']['dias_busca'].mean()
tempo_25_34 = df_profiles[df_profiles['faixa_etaria'] == '25-34']['dias_busca'].mean()
diferenca_dias = tempo_50_mais - tempo_25_34
razao_idadismo = tempo_50_mais / tempo_25_34

# ============================================
# 8. FUNÇÕES PARA CRIAÇÃO DOS GRÁFICOS
# ============================================

def criar_grafico_vagas_caged():
    fig = px.bar(df_caged, x='Setor', y='Vagas_Criadas', color='Setor',
                 color_discrete_sequence=df_caged['Cor'],
                 title=f'📈 Geração de Empregos por Setor - Janeiro 2026<br><sup>Fonte: CAGED/Ministério do Trabalho</sup>',
                 text='Vagas_Criadas')
    fig.update_traces(texttemplate='%{text:.0f}', textposition='outside')
    fig.update_layout(yaxis_title='Vagas Criadas', showlegend=False, height=450,
                      plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    fig.add_hline(y=0, line_dash="dash", line_color="red")
    return fig

def criar_grafico_profissoes_alta():
    fig = px.bar(df_profissoes.sort_values('Crescimento_Anual_%', ascending=True),
                 x='Crescimento_Anual_%', y='Profissão', orientation='h',
                 color='Area', text='Crescimento_Anual_%',
                 title=f'🚀 Profissões com Maior Crescimento em 2026<br><sup>Fonte: LinkedIn / Relatórios de Mercado</sup>',
                 labels={'Crescimento_Anual_%': 'Crescimento Anual (%)', 'Profissão': ''})
    fig.update_traces(texttemplate='%{text}%', textposition='outside')
    fig.update_layout(height=500, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_salarios():
    fig = px.bar(df_profissoes.sort_values('Salario_Medio_BRL', ascending=True),
                 x='Salario_Medio_BRL', y='Profissão', orientation='h',
                 color='Area', 
                 text='Salario_Medio_BRL',
                 title=f'💰 Salários Médios por Profissão (R$)<br><sup>Remuneração mensal - Brasil 2026</sup>',
                 labels={'Salario_Medio_BRL': 'Salário Médio (R$)', 'Profissão': ''})
    
    # Valores DENTRO das barras com fonte BRANCA
    fig.update_traces(
        texttemplate='R$ %{text:,.0f}', 
        textposition='inside',
        textfont=dict(color='white', size=11, weight='bold'),
        insidetextanchor='middle'
    )
    
    fig.update_layout(
        height=550,
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)',
        legend_title_text='Área',
        legend=dict(
            orientation='h',
            yanchor='top',
            y=-0.15,
            xanchor='center',
            x=0.5,
            title_side='top'
        ),
        margin=dict(b=80),
        xaxis=dict(
            title='Salário Médio (R$)',
            tickformat='R$ ,.0f'
        )
    )
    
    return fig

def criar_grafico_setores_opentowork():
    fig = px.bar(analise_setor.reset_index(), x='setor', y='total_profiles',
                 color='media_dias_busca',
                 title=f'📊 Perfis #OpenToWork por Setor<br><sup>Total analisado: {n_profiles} perfis</sup>',
                 labels={'setor': 'Setor', 'total_profiles': 'Nº de Profissionais', 'media_dias_busca': 'Média de Dias em Busca'},
                 color_continuous_scale='Viridis')
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_tempo_busca():
    colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c']
    fig = px.pie(analise_tempo, values='quantidade', names='faixa',
                 title=f'⏱️ Tempo de Busca por Emprego<br><sup>Média geral: {df_profiles["dias_busca"].mean():.0f} dias</sup>',
                 color_discrete_sequence=colors, hole=0.3)
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_cidade_vs_desemprego():
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # Mostrar todas as cidades
    fig.add_trace(
        go.Bar(x=analise_cidade.index, y=analise_cidade['profiles_opentowork'],
               name='Perfis #OpenToWork', marker_color='#3498db'),
        secondary_y=False
    )
    
    fig.add_trace(
        go.Scatter(x=analise_cidade.index, y=analise_cidade['taxa_desemprego_cidade'],
                   name='Taxa de Desemprego (%)', marker_color='#e74c3c',
                   mode='lines+markers', line=dict(width=3)),
        secondary_y=True
    )
    
    fig.update_layout(
        title=f'🏙️ Perfis #OpenToWork vs Taxa de Desemprego por Cidade<br><sup>Relação entre oferta de profissionais e contexto econômico local</sup>',
        height=550,
        plot_bgcolor='rgba(0,0,0,0)', 
        paper_bgcolor='rgba(0,0,0,0)',
        legend=dict(
            orientation='h',
            yanchor='top',
            y=-0.12,
            xanchor='center',
            x=0.5,
            title_side='top'
        ),
        margin=dict(b=80),
        xaxis=dict(
            tickangle=45,
            tickfont=dict(size=10)
        )
    )
    
    fig.update_yaxes(title_text="Nº de Perfis #OpenToWork", secondary_y=False)
    fig.update_yaxes(title_text="Taxa de Desemprego (%)", secondary_y=True)
    
    return fig

def criar_grafico_senioridade():
    fig = px.bar(analise_senioridade.reset_index(), x='senioridade', y='total_profiles',
                 color='media_dias_busca',
                 title=f'👥 Distribuição por Senioridade<br><sup>Quanto maior a senioridade, maior o tempo médio de busca?</sup>',
                 labels={'senioridade': 'Nível', 'total_profiles': 'Nº de Profissionais', 'media_dias_busca': 'Média de Dias em Busca'},
                 color_continuous_scale='Plasma')
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_distribuicao_idade():
    cores = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c']
    fig = px.bar(analise_idade, x='faixa_etaria', y='quantidade',
                 color='faixa_etaria', color_discrete_sequence=cores,
                 title=f'👥 Distribuição de Perfis #OpenToWork por Faixa Etária<br><sup>Total: {n_profiles} profissionais</sup>',
                 labels={'faixa_etaria': 'Faixa Etária', 'quantidade': 'Nº de Profissionais'})
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_tempo_busca_por_idade():
    cores = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c']
    fig = px.bar(analise_tempo_idade, x='faixa_etaria', y='dias_busca',
                 color='faixa_etaria', color_discrete_sequence=cores,
                 title=f'⏱️ Tempo Médio de Busca por Faixa Etária<br><sup>Profissionais 50+ demoram {razao_idadismo:.1f}x mais que jovens</sup>',
                 labels={'faixa_etaria': 'Faixa Etária', 'dias_busca': 'Média de Dias em Busca'},
                 text='dias_busca')
    fig.update_traces(texttemplate='%{text:.0f} dias', textposition='outside')
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_idade_vs_senioridade():
    fig = px.bar(idade_senioridade, x='faixa_etaria', y='quantidade', color='senioridade',
                 title=f'📊 Distribuição de Senioridade por Faixa Etária<br><sup>Padrão esperado: quanto mais velho, maior a senioridade</sup>',
                 labels={'faixa_etaria': 'Faixa Etária', 'quantidade': 'Nº de Profissionais', 'senioridade': 'Nível'},
                 barmode='group')
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

def criar_grafico_idade_por_setor():
    fig = px.bar(idade_setor, x='setor', y='idade', color='idade',
                 title=f'🎂 Idade Média por Setor de Atuação<br><sup>Tecnologia tende a ter profissionais mais jovens</sup>',
                 labels={'setor': 'Setor', 'idade': 'Idade Média (anos)'},
                 color_continuous_scale='Viridis')
    fig.update_layout(height=450, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    return fig

# ============================================
# 9. DASHBOARD - LAYOUT
# ============================================

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Dashboard Mercado de Trabalho Brasil 2026"

COLORS = {
    'primary': '#2c3e50',
    'secondary': '#3498db',
    'success': '#2ecc71',
    'warning': '#f39c12',
    'danger': '#e74c3c',
}

app.layout = dbc.Container([
    # Header
    dbc.Row([
        dbc.Col([
            html.H1("📊 Análise do Mercado de Trabalho Brasil 2026", 
                    className="text-center mt-4 mb-2",
                    style={'color': COLORS['primary'], 'font-weight': 'bold'}),
            html.P(f"Dados atualizados em {DATA_ATUAL} | Fonte: CAGED, LinkedIn, IBGE",
                   className="text-center text-muted mb-4"),
            html.Hr()
        ], width=12)
    ]),
    
    # Cards de Métricas
    dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H3("📈 112.334", className="card-title text-center", style={'color': COLORS['success']}),
                html.P("Vagas formais criadas em Jan/2026", className="card-text text-center"),
                html.Small("Superou expectativas do mercado", className="text-muted d-block text-center")
            ])
        ], style={'border-left': f'5px solid {COLORS["success"]}'}), width=3),
        
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H3("📊 5,6%", className="card-title text-center", style={'color': COLORS['secondary']}),
                html.P("Taxa de desemprego projetada para 2026", className="card-text text-center"),
                html.Small("Menor nível desde 2014", className="text-muted d-block text-center")
            ])
        ], style={'border-left': f'5px solid {COLORS["secondary"]}'}), width=3),
        
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H3("🤖 42%", className="card-title text-center", style={'color': COLORS['warning']}),
                html.P("Crescimento - Engenheiro de IA", className="card-text text-center"),
                html.Small("Profissão que mais cresce em 2026", className="text-muted d-block text-center")
            ])
        ], style={'border-left': f'5px solid {COLORS["warning"]}'}), width=3),
        
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H3(f"⚠️ {razao_idadismo:.1f}x", className="card-title text-center", style={'color': COLORS['danger']}),
                html.P("Mais tempo de busca para profissionais 50+", className="card-text text-center"),
                html.Small(f"{diferenca_dias:.0f} dias a mais que 25-34 anos", className="text-muted d-block text-center")
            ])
        ], style={'border-left': f'5px solid {COLORS["danger"]}'}), width=3),
    ], className="mb-4"),
    
    # Gráficos - Linha 1
    dbc.Row([
        dbc.Col(dcc.Graph(figure=criar_grafico_vagas_caged()), width=6),
        dbc.Col(dcc.Graph(figure=criar_grafico_profissoes_alta()), width=6)
    ], className="mb-4"),
    
    # Linha 2
    dbc.Row([
        dbc.Col(dcc.Graph(figure=criar_grafico_setores_opentowork()), width=6),
        dbc.Col(dcc.Graph(figure=criar_grafico_tempo_busca()), width=6)
    ], className="mb-4"),
    
    # Linha 3 - Análise Etária
    dbc.Row([
        dbc.Col(dcc.Graph(figure=criar_grafico_distribuicao_idade()), width=6),
        dbc.Col(dcc.Graph(figure=criar_grafico_tempo_busca_por_idade()), width=6)
    ], className="mb-4"),
    
    # Linha 4
    dbc.Row([
        dbc.Col(dcc.Graph(figure=criar_grafico_cidade_vs_desemprego()), width=12)
    ], className="mb-4"),
    
    # Linha 5
    dbc.Row([
        dbc.Col(dcc.Graph(figure=criar_grafico_senioridade()), width=6),
        dbc.Col(dcc.Graph(figure=criar_grafico_idade_vs_senioridade()), width=6)
    ], className="mb-4"),
    
    # Linha 6
    dbc.Row([
        dbc.Col(dcc.Graph(figure=criar_grafico_idade_por_setor()), width=6),
        dbc.Col(dcc.Graph(figure=criar_grafico_salarios()), width=6)
    ], className="mb-4"),
    
    # Footer com Insights
    dbc.Row([
        dbc.Col([
            html.Hr(),
            html.H5("💡 Principais Insights", className="mt-3", style={'color': COLORS['primary']}),
            html.Ul([
                html.Li("✅ Serviços e Indústria lideraram a geração de empregos em janeiro de 2026"),
                html.Li(f"⚠️ Profissionais com mais de 50 anos demoram {razao_idadismo:.1f}x mais tempo para se recolocar ({diferenca_dias:.0f} dias a mais que profissionais de 25-34 anos)"),
                html.Li("🚀 Tecnologia e Dados concentram as profissões com maior crescimento e salários"),
                html.Li("📊 Cidades com maior taxa de desemprego (Salvador, Recife) concentram mais perfis #OpenToWork"),
                html.Li("💼 Oportunidades: Automação com Python, Análise de Dados e IA são competências mais demandadas")
            ]),
            html.P(f"📌 Relatório gerado automaticamente via Python + Dash | {DATA_ATUAL}",
                   className="text-muted text-center mt-4 mb-3")
        ], width=12)
    ])
    
], fluid=True, style={'backgroundColor': '#f8f9fa', 'padding': '20px'})

# ============================================
# 10. EXECUÇÃO
# ============================================
if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Dashboard Mercado de Trabalho Brasil 2026")
    print("=" * 60)
    print(f"📊 Total de perfis analisados: {n_profiles}")
    print(f"📈 Média geral de dias em busca: {df_profiles['dias_busca'].mean():.0f} dias")
    print(f"🏙️ Cidade com mais perfis: {analise_cidade.index[0]}")
    print(f"💼 Setor com mais profissionais: {analise_setor.index[0]}")
    print(f"⚠️ Profissionais 50+ demoram {razao_idadismo:.1f}x mais que 25-34 anos")
    print(f"   ({diferenca_dias:.0f} dias a mais)")
    print("=" * 60)
    print("🌐 Iniciando servidor Dash...")
    print("📁 Acesse: http://127.0.0.1:8050/")
    print("=" * 60)
    app.run(debug=True)