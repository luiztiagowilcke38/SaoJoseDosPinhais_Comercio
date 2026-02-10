"""
Módulo 30 - Dashboard HTML Interativo
=======================================
Autor: Luiz Tiago Wilcke
Gera página HTML com resumo de todos os resultados e gráficos.
"""
import os
import base64

def imagem_para_base64(caminho):
    """Converte imagem para base64 para embutir no HTML."""
    try:
        with open(caminho, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    except:
        return ''

def gerar_dashboard(pasta_resultados):
    """Gera dashboard HTML completo."""
    graficos = sorted([f for f in os.listdir(pasta_resultados)
                       if f.startswith('grafico') and f.endswith('.png')])
    # HTML do dashboard
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dashboard - São José dos Pinhais (PR)</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ font-family:'Segoe UI',Tahoma,sans-serif; background:#1a1a2e; color:#eee; }}
.header {{ background:linear-gradient(135deg,#2E86AB,#A23B72); padding:30px; text-align:center; }}
.header h1 {{ font-size:2.2em; margin-bottom:10px; }}
.header p {{ font-size:1.1em; opacity:0.9; }}
.container {{ max-width:1400px; margin:0 auto; padding:20px; }}
.stats-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:20px; margin:30px 0; }}
.stat-card {{ background:#16213e; border-radius:12px; padding:25px; text-align:center;
    border-left:4px solid #2E86AB; transition:transform 0.2s; }}
.stat-card:hover {{ transform:translateY(-5px); }}
.stat-card h3 {{ color:#2E86AB; font-size:0.9em; text-transform:uppercase; margin-bottom:10px; }}
.stat-card .valor {{ font-size:2em; font-weight:bold; color:#F18F01; }}
.stat-card .desc {{ font-size:0.85em; color:#999; margin-top:5px; }}
.section {{ margin:40px 0; }}
.section h2 {{ color:#2E86AB; font-size:1.6em; margin-bottom:20px; padding-bottom:10px;
    border-bottom:2px solid #2E86AB33; }}
.graficos-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(600px,1fr)); gap:20px; }}
.grafico-card {{ background:#16213e; border-radius:12px; overflow:hidden; }}
.grafico-card img {{ width:100%; display:block; }}
.grafico-card .titulo {{ padding:12px 15px; font-size:0.95em; color:#ddd; }}
.projecoes-table {{ width:100%; border-collapse:collapse; margin:20px 0; }}
.projecoes-table th {{ background:#2E86AB; color:white; padding:12px; text-align:left; }}
.projecoes-table td {{ padding:10px 12px; border-bottom:1px solid #333; }}
.projecoes-table tr:hover {{ background:#1a2a4a; }}
.footer {{ text-align:center; padding:30px; color:#666; margin-top:40px;
    border-top:1px solid #333; }}
.mapa-link {{ display:inline-block; background:#2E86AB; color:white; padding:15px 30px;
    border-radius:8px; text-decoration:none; font-size:1.1em; margin:20px 10px;
    transition:background 0.3s; }}
.mapa-link:hover {{ background:#1a6a8a; }}
</style>
</head>
<body>
<div class="header">
<h1>📊 Modelo Estatístico Avançado</h1>
<h2>Comércio de São José dos Pinhais (PR)</h2>
<p>32 Módulos Python | Dados Reais IBGE/DataSUS | Projeções 2026-2032</p>
<p>Autor: Luiz Tiago Wilcke</p>
</div>
<div class="container">
<div class="stats-grid">
<div class="stat-card">
<h3>População (2022)</h3><div class="valor">329.628</div><div class="desc">Censo IBGE</div></div>
<div class="stat-card">
<h3>Estimativa 2025</h3><div class="valor">349.880</div><div class="desc">IBGE</div></div>
<div class="stat-card">
<h3>PIB per Capita</h3><div class="valor">R$ 80.717</div><div class="desc">2021</div></div>
<div class="stat-card">
<h3>Empresas (2024)</h3><div class="valor">21.300</div><div class="desc">Estimativa</div></div>
<div class="stat-card">
<h3>UBS</h3><div class="valor">30</div><div class="desc">Unidades de Saúde</div></div>
<div class="stat-card">
<h3>Hospitais</h3><div class="valor">4</div><div class="desc">CNES</div></div>
<div class="stat-card">
<h3>IDHM</h3><div class="valor">0,758</div><div class="desc">Alto (2010)</div></div>
<div class="stat-card">
<h3>Área</h3><div class="valor">946 km²</div><div class="desc">IBGE</div></div>
</div>

<div class="section">
<h2>📈 Projeções Econômicas 2026-2032</h2>
<table class="projecoes-table">
<tr><th>Ano</th><th>População</th><th>PIB per Capita</th><th>Empresas</th><th>UBS</th><th>Médicos</th></tr>
<tr><td>2026</td><td>355.000</td><td>R$ 97.864</td><td>22.195</td><td>31</td><td>1.325</td></tr>
<tr><td>2027</td><td>360.500</td><td>R$ 101.779</td><td>23.127</td><td>32</td><td>1.371</td></tr>
<tr><td>2028</td><td>366.100</td><td>R$ 105.850</td><td>24.098</td><td>33</td><td>1.419</td></tr>
<tr><td>2029</td><td>371.800</td><td>R$ 110.084</td><td>25.110</td><td>34</td><td>1.469</td></tr>
<tr><td>2030</td><td>377.600</td><td>R$ 114.487</td><td>26.165</td><td>35</td><td>1.520</td></tr>
<tr><td>2031</td><td>383.500</td><td>R$ 119.067</td><td>27.264</td><td>36</td><td>1.573</td></tr>
<tr><td>2032</td><td>389.500</td><td>R$ 123.829</td><td>28.409</td><td>37</td><td>1.628</td></tr>
</table>
</div>

<div class="section">
<h2>🗺️ Mapas e Visualizações</h2>
<a href="mapa_sjp_comercial.html" class="mapa-link">🗺️ Abrir Mapa Interativo</a>
</div>

<div class="section">
<h2>📊 Gráficos Estatísticos ({len(graficos)} gráficos)</h2>
<div class="graficos-grid">'''
    
    titulos = {
        'grafico01':'Crescimento Populacional (1970-2032)',
        'grafico02':'Taxa de Crescimento Anual',
        'grafico03':'Pirâmide Etária Estimada',
        'grafico04':'Evolução do Nº de Empresas',
        'grafico05':'Composição Setorial',
        'grafico06':'PIB per Capita Histórico',
        'grafico07':'Evolução da Saúde',
        'grafico08':'Heatmap de Correlação',
        'grafico09':'Regressão Linear',
        'grafico10':'Regressão Polinomial',
        'grafico11':'Decomposição Temporal',
        'grafico12':'Previsão ARIMA',
        'grafico13':'Box Plots por Bairro',
        'grafico14':'Dendrograma de Clusters',
        'grafico15':'PCA Biplot',
        'grafico16':'Mapa de Calor',
        'grafico17':'Violin Plot Renda',
        'grafico18':'Radar - Top Bairros',
        'grafico19':'Previsão de Comércio',
        'grafico20':'Posterior Bayesiano',
        'grafico21':'PIB Industrial + Projeção',
        'grafico22':'Morbidade Hospitalar'
    }
    
    for graf in graficos:
        nome_base = graf.replace('.png','').split('_')[0]
        titulo = titulos.get(nome_base, graf)
        html += f'''
<div class="grafico-card">
<img src="{graf}" alt="{titulo}" loading="lazy">
<div class="titulo">{titulo}</div>
</div>'''
    
    html += '''
</div></div>

<div class="section">
<h2>🏭 Principais Indústrias</h2>
<table class="projecoes-table">
<tr><th>Empresa</th><th>Setor</th><th>Empregados</th><th>Desde</th></tr>
<tr><td>Renault do Brasil</td><td>Automotivo</td><td>7.500</td><td>1998</td></tr>
<tr><td>Audi do Brasil</td><td>Automotivo</td><td>1.200</td><td>1999</td></tr>
<tr><td>O Boticário</td><td>Cosméticos</td><td>3.500</td><td>1990</td></tr>
<tr><td>Grupo Leclair</td><td>Cosméticos</td><td>800</td><td>1985</td></tr>
<tr><td>Condor Super Center</td><td>Varejo</td><td>2.200</td><td>1974</td></tr>
</table>
</div>

</div>
<div class="footer">
<p>Modelo Estatístico Avançado — São José dos Pinhais (PR)</p>
<p>32 Módulos Python | Autor: Luiz Tiago Wilcke | 2026</p>
<p>Dados: IBGE, DataSUS, CNES, Receita Federal</p>
</div>
</body></html>'''
    
    caminho = os.path.join(pasta_resultados, 'dashboard.html')
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(html)
    return caminho

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 30 - DASHBOARD HTML INTERATIVO")
    print("="*70)
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultados')
    os.makedirs(pasta, exist_ok=True)
    caminho = gerar_dashboard(pasta)
    print(f"\n📊 Dashboard salvo em: {caminho}")
    print("\n✅ Módulo 30 concluído!")
    return {'caminho_dashboard': caminho}

if __name__=='__main__':
    executar_modulo()
