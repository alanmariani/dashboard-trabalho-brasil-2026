# 📊 Dashboard Mercado de Trabalho Brasil 2026

## 🔍 Sobre o Projeto

Dashboard interativo que analisa o mercado de trabalho brasileiro em 2026, combinando:

- 📈 Dados reais do **CAGED** (geração de empregos por setor)
- 🚀 **Profissões em alta** com taxas de crescimento
- 👥 Análise de **perfis #OpenToWork** simulados baseados em tendências reais
- ⚠️ **Estudo sobre idadismo** no mercado de trabalho
- 🏙️ Relação entre **taxa de desemprego** e concentração de profissionais por cidade

## 🚀 Tecnologias Utilizadas

- **Python 3.10**
- **Dash** - Framework para criação de dashboards
- **Plotly** - Gráficos interativos
- **Pandas** - Manipulação de dados
- **NumPy** - Análises estatísticas
- **Dash Bootstrap Components** - Estilização

## 📊 Principais Insights

| Insight | Dado |
|---------|------|
| Vagas criadas em Jan/2026 | **112.334** |
| Taxa de desemprego projetada | **5,6%** |
| Profissão que mais cresce | Engenheiro de IA (+42%) |
| Idadismo | Profissionais 50+ demoram **2,5x mais** para se recolocar |
| Setor com mais profissionais | Tecnologia/Informação |

## 🌐 Dashboard Online

Acesse o dashboard em funcionamento:
[https://alanmariani.pythonanywhere.com](https://alanmariani.pythonanywhere.com)

## 📁 Como Executar Localmente

1. Clone o repositório

git clone https://github.com/alanmariani/dashboard-trabalho-brasil-2026.git
cd dashboard-trabalho-brasil-2026

2. Crie um ambiente virtual

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

3. Instale as dependências

pip install -r requirements.txt

4. Execute o app

python app.py

5. Acesse no navegador

http://127.0.0.1:8050

6. Estrutura do Projeto

dashboard-trabalho-brasil-2026/
├── app.py                 # Dashboard completo
├── requirements.txt       # Dependências
├── README.md              # Documentação
└── .gitignore             # Arquivos ignorados

7. Fonte dos Dados

- CAGED (Ministério do Trabalho) - Geração de empregos por setor
- IBGE - Taxas de desemprego por região
- LinkedIn - Profissões em alta e salários médios

8. Autor

Alan Mariani - https://www.linkedin.com/in/alan-mariani-27b04117/?skipRedirect=true

9. Licença

Este projeto está sob a licença MIT.