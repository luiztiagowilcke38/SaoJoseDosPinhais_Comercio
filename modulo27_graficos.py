"""
Módulo 27 - Gerador de Gráficos Estatísticos (20+ gráficos)
=============================================================
Autor: Luiz Tiago Wilcke
Gera todos os gráficos do projeto: população, comércio, saúde, PIB, etc.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import os

CORES = ['#2E86AB','#A23B72','#F18F01','#C73E1D','#3B1F2B',
         '#44BBA4','#E94F37','#393E41','#D4A373','#6B4226',
         '#5C946E','#8E4585','#FF6B6B','#4ECDC4','#45B7D1']

def configurar_estilo():
    plt.rcParams.update({
        'figure.facecolor':'white','axes.facecolor':'#f8f9fa',
        'axes.grid':True,'grid.alpha':0.3,'font.size':10,
        'axes.titlesize':13,'axes.labelsize':11
    })

def grafico01_crescimento_populacional(dados, pasta):
    """Gráfico 1: Crescimento populacional 1970-2032"""
    fig, ax = plt.subplots(figsize=(12,6))
    df = dados['df_anual']
    ax.plot(df['ano'], df['populacao'], 'o-', color=CORES[0], linewidth=2, markersize=3, label='Histórico')
    # Projeções
    if 'df_projecao' in dados:
        dp = dados['df_projecao']
        ax.plot(dp['ano'], dp['populacao_projetada'], 's--', color=CORES[1], linewidth=2, label='Projeção 2026-2032')
    # Censos
    if 'df_censos' in dados:
        dc = dados['df_censos']
        ax.scatter(dc['ano'], dc['populacao'], color=CORES[2], s=80, zorder=5, label='Censos IBGE', edgecolors='black')
    ax.set_xlabel('Ano'); ax.set_ylabel('População')
    ax.set_title('Crescimento Populacional de São José dos Pinhais (1970-2032)')
    ax.legend(); ax.ticklabel_format(style='plain', axis='y')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico01_crescimento_populacional.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 01 gerado")

def grafico02_taxa_crescimento(dados, pasta):
    """Gráfico 2: Taxa de crescimento anual"""
    fig, ax = plt.subplots(figsize=(12,5))
    df = dados['df_anual']
    taxas = df['taxa_crescimento_anual'].dropna()
    anos = df['ano'].iloc[1:]
    cores = [CORES[2] if t>0 else CORES[3] for t in taxas]
    ax.bar(anos, taxas, color=cores, alpha=0.8)
    ax.axhline(y=taxas.mean(), color='black', linestyle='--', label=f'Média: {taxas.mean():.2f}%')
    ax.set_xlabel('Ano'); ax.set_ylabel('Taxa de Crescimento (%)')
    ax.set_title('Taxa de Crescimento Populacional Anual (%)'); ax.legend()
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico02_taxa_crescimento.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 02 gerado")

def grafico03_piramide_etaria(dados, pasta):
    """Gráfico 3: Pirâmide etária"""
    if 'df_piramide' not in dados: return
    df = dados['df_piramide']
    fig, ax = plt.subplots(figsize=(10,8))
    y = np.arange(len(df))
    ax.barh(y, -df['masculino'], color=CORES[0], alpha=0.8, label='Masculino')
    ax.barh(y, df['feminino'], color=CORES[1], alpha=0.8, label='Feminino')
    ax.set_yticks(y); ax.set_yticklabels(df['faixa_etaria'])
    ax.set_xlabel('População'); ax.set_title('Pirâmide Etária Estimada - SJP (2022)')
    ax.legend(); ax.axvline(x=0, color='black', linewidth=0.5)
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico03_piramide_etaria.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 03 gerado")

def grafico04_evolucao_empresas(dados, pasta):
    """Gráfico 4: Evolução do número de empresas"""
    if 'df_comercio' not in dados: return
    fig, ax = plt.subplots(figsize=(12,6))
    dc = dados['df_comercio']
    ax.fill_between(dc['ano'], dc['total_empresas'], alpha=0.3, color=CORES[0])
    ax.plot(dc['ano'], dc['total_empresas'], 'o-', color=CORES[0], linewidth=2, label='Total empresas')
    if 'df_projecoes_economicas' in dados:
        dp = dados['df_projecoes_economicas']
        ax.plot(dp['ano'], dp['total_empresas_proj'], 's--', color=CORES[1], linewidth=2, label='Projeção 2026-2032')
    ax.set_xlabel('Ano'); ax.set_ylabel('Número de Empresas')
    ax.set_title('Evolução do Número de Empresas - SJP'); ax.legend()
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico04_evolucao_empresas.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 04 gerado")

def grafico05_composicao_setorial(dados, pasta):
    """Gráfico 5: Composição setorial (pizza)"""
    if 'df_comercio' not in dados: return
    fig, ax = plt.subplots(figsize=(10,8))
    dc = dados['df_comercio'].iloc[-1]
    setores = ['Varejo','Atacado','Serviços','Indústria','Agropecuária','Construção']
    valores = [dc['comercio_varejo'],dc['comercio_atacado'],dc['servicos'],
               dc['industria'],dc['agropecuaria'],dc['construcao_civil']]
    wedges, texts, autotexts = ax.pie(valores, labels=setores, colors=CORES[:6],
        autopct='%1.1f%%', pctdistance=0.85, startangle=90)
    ax.set_title('Composição Setorial das Empresas - SJP (2024)')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico05_composicao_setorial.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 05 gerado")

def grafico06_pib_historico(dados, pasta):
    """Gráfico 6: PIB per capita histórico + projeções"""
    if 'df_pib_hist' not in dados: return
    fig, ax = plt.subplots(figsize=(12,6))
    dp = dados['df_pib_hist']
    ax.plot(dp['ano'], dp['pib_per_capita'], 'o-', color=CORES[0], linewidth=2, label='Histórico')
    if 'df_projecoes_economicas' in dados:
        dpe = dados['df_projecoes_economicas']
        ax.plot(dpe['ano'], dpe['pib_per_capita_proj'], 's--', color=CORES[1], linewidth=2, label='Projeção')
    ax.set_xlabel('Ano'); ax.set_ylabel('PIB per capita (R$)')
    ax.set_title('PIB per Capita - SJP (2010-2032)'); ax.legend()
    ax.ticklabel_format(style='plain', axis='y')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico06_pib_historico.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 06 gerado")

def grafico07_evolucao_saude(dados, pasta):
    """Gráfico 7: Evolução UBS e hospitais"""
    if 'df_evolucao_saude' not in dados: return
    fig, (ax1,ax2) = plt.subplots(1,2,figsize=(14,6))
    ds = dados['df_evolucao_saude']
    ax1.plot(ds['ano'], ds['n_ubs'], 'o-', color=CORES[0], linewidth=2, label='UBS')
    ax1.plot(ds['ano'], ds['n_hospitais'], 's-', color=CORES[1], linewidth=2, label='Hospitais')
    ax1.plot(ds['ano'], ds['n_upas'], '^-', color=CORES[2], linewidth=2, label='UPAs')
    ax1.plot(ds['ano'], ds['n_caps'], 'D-', color=CORES[3], linewidth=2, label='CAPS')
    if 'df_projecoes_economicas' in dados:
        dpe = dados['df_projecoes_economicas']
        ax1.plot(dpe['ano'], dpe['ubs_proj'], 'o--', color=CORES[0], alpha=0.5)
    ax1.set_title('Estabelecimentos de Saúde'); ax1.legend(); ax1.set_xlabel('Ano')
    ax2.plot(ds['ano'], ds['total_medicos'], 'o-', color=CORES[4], linewidth=2, label='Médicos')
    ax2.plot(ds['ano'], ds['total_enfermeiros'], 's-', color=CORES[5], linewidth=2, label='Enfermeiros')
    if 'df_projecoes_economicas' in dados:
        dpe = dados['df_projecoes_economicas']
        ax2.plot(dpe['ano'], dpe['medicos_proj'], 'o--', color=CORES[4], alpha=0.5)
    ax2.set_title('Profissionais de Saúde'); ax2.legend(); ax2.set_xlabel('Ano')
    fig.suptitle('Evolução da Infraestrutura de Saúde - SJP')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico07_evolucao_saude.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 07 gerado")

def grafico08_heatmap_correlacao(dados, pasta):
    """Gráfico 8: Heatmap de correlação"""
    fig, ax = plt.subplots(figsize=(10,8))
    # Construir matriz simples
    variaveis = {}
    if 'df_comercio' in dados:
        dc = dados['df_comercio']
        variaveis['Empresas'] = dc['total_empresas'].values
        variaveis['Empregados'] = dc['pessoal_ocupado'].values
        variaveis['Salário'] = dc['salario_medio'].values
    if len(variaveis) >= 2:
        df_v = pd.DataFrame(variaveis)
        corr = df_v.corr()
        im = ax.imshow(corr, cmap='RdBu_r', vmin=-1, vmax=1)
        ax.set_xticks(range(len(corr))); ax.set_yticks(range(len(corr)))
        ax.set_xticklabels(corr.columns, rotation=45, ha='right')
        ax.set_yticklabels(corr.columns)
        for i in range(len(corr)):
            for j in range(len(corr)):
                ax.text(j, i, f'{corr.iloc[i,j]:.2f}', ha='center', va='center', fontsize=11)
        plt.colorbar(im, ax=ax)
    ax.set_title('Heatmap de Correlação - Indicadores Econômicos')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico08_heatmap_correlacao.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 08 gerado")

def grafico09_regressao_pop_comercio(dados, pasta):
    """Gráfico 9: Regressão linear"""
    fig, ax = plt.subplots(figsize=(10,7))
    if 'df_anual' in dados:
        df = dados['df_anual']
        x = df['ano'].values.astype(float)
        y = df['populacao'].values.astype(float)
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)
        ax.scatter(x, y, color=CORES[0], s=15, alpha=0.7, label='Dados')
        x_fit = np.linspace(x.min(), 2032, 100)
        ax.plot(x_fit, p(x_fit), '--', color=CORES[2], linewidth=2, label=f'y={z[0]:.0f}x + {z[1]:.0f}')
        ax.axvline(x=2025, color='gray', linestyle=':', alpha=0.5, label='Início projeção')
    ax.set_xlabel('Ano'); ax.set_ylabel('População')
    ax.set_title('Regressão Linear: População vs Ano'); ax.legend()
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico09_regressao.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 09 gerado")

def grafico10_polinomial(dados, pasta):
    """Gráfico 10: Regressão polinomial + projeções"""
    fig, ax = plt.subplots(figsize=(12,6))
    if 'df_anual' in dados:
        df = dados['df_anual']
        x = df['ano'].values.astype(float)
        y = df['populacao'].values.astype(float)
        ax.scatter(x, y, color=CORES[0], s=20, label='Dados', zorder=5)
        for grau, cor in [(2,CORES[1]),(3,CORES[2]),(4,CORES[3])]:
            z = np.polyfit(x, y, grau)
            p = np.poly1d(z)
            x_fit = np.linspace(x.min(), 2032, 200)
            ax.plot(x_fit, p(x_fit), '-', color=cor, linewidth=1.5, label=f'Grau {grau}', alpha=0.8)
    ax.set_xlabel('Ano'); ax.set_ylabel('População')
    ax.set_title('Regressão Polinomial com Projeções até 2032'); ax.legend()
    ax.ticklabel_format(style='plain', axis='y')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico10_polinomial.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 10 gerado")

def grafico11_decomposicao_temporal(dados, pasta):
    """Gráfico 11: Decomposição de série temporal"""
    fig, axes = plt.subplots(3,1,figsize=(12,10),sharex=True)
    if 'df_anual' in dados:
        pop = dados['df_anual']['populacao'].values.astype(float)
        anos = dados['df_anual']['ano'].values
        from modulo16_decomposicao_temporal import decomposicao_aditiva
        dec = decomposicao_aditiva(pop, periodo=5)
        axes[0].plot(anos, dec['tendencia'], color=CORES[0], linewidth=2)
        axes[0].set_title('Tendência'); axes[0].set_ylabel('Valor')
        axes[1].plot(anos, dec['sazonalidade'], color=CORES[1], linewidth=2)
        axes[1].set_title('Sazonalidade')
        axes[2].plot(anos, dec['residuo'], color=CORES[2], linewidth=2)
        axes[2].set_title('Resíduo'); axes[2].set_xlabel('Ano')
    fig.suptitle('Decomposição da Série Temporal - População SJP')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico11_decomposicao.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 11 gerado")

def grafico12_previsao_arima(dados, pasta):
    """Gráfico 12: Previsão ARIMA"""
    fig, ax = plt.subplots(figsize=(12,6))
    if 'df_anual' in dados:
        df = dados['df_anual']
        ax.plot(df['ano'], df['populacao'], 'o-', color=CORES[0], linewidth=2, label='Histórico')
        # Projeção simples
        from modulo18_suavizacao_exponencial import holt_linear
        pop = df['populacao'].values.astype(float)
        nv, td = holt_linear(pop, alfa=0.5, beta=0.2)
        prev = [nv[-1]+h*td[-1] for h in range(1,8)]
        anos_prev = list(range(2026,2033))
        ax.plot(anos_prev, prev, 's--', color=CORES[1], linewidth=2, markersize=8, label='Holt Linear')
        # Banda de confiança
        se = np.std(pop[-5:])*np.sqrt(np.arange(1,8))
        ax.fill_between(anos_prev, np.array(prev)-1.96*se, np.array(prev)+1.96*se,
                        alpha=0.2, color=CORES[1], label='IC 95%')
    ax.set_xlabel('Ano'); ax.set_ylabel('População')
    ax.set_title('Previsão de Crescimento Populacional (Holt Linear) 2026-2032'); ax.legend()
    ax.ticklabel_format(style='plain', axis='y')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico12_previsao_arima.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 12 gerado")

def grafico13_boxplot_bairros(dados, pasta):
    """Gráfico 13: Box plot de indicadores por bairro"""
    if 'df_bairros' not in dados: return
    fig, axes = plt.subplots(1,3,figsize=(16,6))
    df = dados['df_bairros']
    for ax, col, titulo in zip(axes,
        ['n_comercios','renda_per_capita','densidade_comercial'],
        ['Nº Comércios','Renda per Capita','Densidade Comercial']):
        bp = ax.boxplot(df[col].values, patch_artist=True)
        bp['boxes'][0].set_facecolor(CORES[0])
        ax.set_title(titulo); ax.set_ylabel(col)
    fig.suptitle('Distribuição de Indicadores por Bairros - SJP')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico13_boxplot.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 13 gerado")

def grafico14_dendrograma(dados, pasta):
    """Gráfico 14: Dendrograma de clusters"""
    from scipy.cluster.hierarchy import dendrogram, linkage
    if 'df_bairros' not in dados: return
    fig, ax = plt.subplots(figsize=(14,8))
    df = dados['df_bairros']
    X = df[['n_comercios','populacao_estimada','renda_per_capita','area_km2']].values.astype(float)
    X_norm = (X-X.mean(0))/(X.std(0)+1e-8)
    Z = linkage(X_norm, method='ward')
    dendrogram(Z, labels=df['bairro'].values, ax=ax, leaf_rotation=90, leaf_font_size=9)
    ax.set_title('Dendrograma - Clustering de Bairros (Ward)')
    ax.set_ylabel('Distância')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico14_dendrograma.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 14 gerado")

def grafico15_pca_biplot(dados, pasta):
    """Gráfico 15: PCA biplot"""
    if 'df_bairros' not in dados: return
    fig, ax = plt.subplots(figsize=(10,8))
    df = dados['df_bairros']
    variaveis = ['n_comercios','populacao_estimada','renda_per_capita','area_km2']
    X = df[variaveis].values.astype(float)
    X_norm = (X-X.mean(0))/(X.std(0)+1e-8)
    from modulo22_pca import pca
    r = pca(X_norm, 2)
    ax.scatter(r['scores'][:,0], r['scores'][:,1], c=CORES[0], s=60, zorder=5)
    for i, bairro in enumerate(df['bairro']):
        ax.annotate(bairro, (r['scores'][i,0], r['scores'][i,1]), fontsize=7, alpha=0.8)
    # Vetores de carga
    for j, var in enumerate(variaveis):
        ax.annotate(var, xy=(r['autovetores'][j,0]*3, r['autovetores'][j,1]*3),
                   arrowprops=dict(arrowstyle='->', color=CORES[2]), fontsize=9, color=CORES[2])
    ax.set_xlabel(f'CP1 ({r["var_explicada"][0]:.1f}%)')
    ax.set_ylabel(f'CP2 ({r["var_explicada"][1]:.1f}%)')
    ax.set_title('PCA Biplot - Bairros de SJP'); ax.axhline(0,color='gray',ls='--',alpha=0.3)
    ax.axvline(0,color='gray',ls='--',alpha=0.3)
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico15_pca_biplot.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 15 gerado")

def grafico16_mapa_calor(dados, pasta):
    """Gráfico 16: Mapa de calor geográfico"""
    if 'df_bairros' not in dados: return
    fig, ax = plt.subplots(figsize=(10,10))
    df = dados['df_bairros']
    from modulo04_dados_geograficos import carregar_coordenadas_bairros
    geo = carregar_coordenadas_bairros()
    df_m = df.merge(geo[['bairro','latitude','longitude']], on='bairro', how='left').dropna()
    sc = ax.scatter(df_m['longitude'], df_m['latitude'], c=df_m['n_comercios'],
                   s=df_m['populacao_estimada']/50, cmap='YlOrRd', alpha=0.7, edgecolors='black')
    for _, r in df_m.iterrows():
        ax.annotate(r['bairro'], (r['longitude'], r['latitude']), fontsize=7, alpha=0.8)
    plt.colorbar(sc, ax=ax, label='Nº Comércios')
    ax.set_xlabel('Longitude'); ax.set_ylabel('Latitude')
    ax.set_title('Mapa de Calor - Concentração Comercial por Bairro')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico16_mapa_calor.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 16 gerado")

def grafico17_violin_renda(dados, pasta):
    """Gráfico 17: Violin plot de renda"""
    if 'df_bairros' not in dados: return
    fig, ax = plt.subplots(figsize=(10,6))
    df = dados['df_bairros']
    parts = ax.violinplot([df['renda_per_capita'].values], positions=[1], showmeans=True, showmedians=True)
    parts['bodies'][0].set_facecolor(CORES[0]); parts['bodies'][0].set_alpha(0.7)
    ax.set_xticks([1]); ax.set_xticklabels(['Renda per Capita'])
    ax.set_ylabel('R$'); ax.set_title('Distribuição de Renda per Capita por Bairro - SJP')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico17_violin_renda.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 17 gerado")

def grafico18_radar_bairros(dados, pasta):
    """Gráfico 18: Radar chart de indicadores por bairro"""
    if 'df_bairros' not in dados: return
    df = dados['df_bairros'].nlargest(5, 'n_comercios')
    categorias = ['Comércios','População','Renda','Área']
    fig, ax = plt.subplots(figsize=(10,10), subplot_kw=dict(polar=True))
    angulos = np.linspace(0, 2*np.pi, len(categorias), endpoint=False).tolist()
    angulos += angulos[:1]
    for i, (_, row) in enumerate(df.iterrows()):
        valores = [row['n_comercios']/3000, row['populacao_estimada']/35000,
                   row['renda_per_capita']/4000, row['area_km2']/15]
        valores += valores[:1]
        ax.plot(angulos, valores, 'o-', linewidth=2, label=row['bairro'], color=CORES[i])
        ax.fill(angulos, valores, alpha=0.1, color=CORES[i])
    ax.set_xticks(angulos[:-1]); ax.set_xticklabels(categorias)
    ax.set_title('Radar - Top 5 Bairros', y=1.08); ax.legend(loc='upper right', bbox_to_anchor=(1.3,1.1))
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico18_radar_bairros.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 18 gerado")

def grafico19_previsao_hw(dados, pasta):
    """Gráfico 19: Previsão Holt-Winters de comércio"""
    fig, ax = plt.subplots(figsize=(12,6))
    if 'df_comercio' in dados:
        dc = dados['df_comercio']
        ax.plot(dc['ano'], dc['total_empresas'], 'o-', color=CORES[0], linewidth=2, label='Histórico')
    if 'df_projecoes_economicas' in dados:
        dp = dados['df_projecoes_economicas']
        ax.plot(dp['ano'], dp['total_empresas_proj'], 's--', color=CORES[2], linewidth=2, label='Projeção 2026-2032')
        # Banda
        base = dp['total_empresas_proj'].values
        se = base * 0.05 * np.sqrt(np.arange(1, len(base)+1))
        ax.fill_between(dp['ano'], base-1.96*se, base+1.96*se, alpha=0.2, color=CORES[2])
    ax.set_xlabel('Ano'); ax.set_ylabel('Total de Empresas')
    ax.set_title('Projeção do Comércio 2026-2032 com IC 95%'); ax.legend()
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico19_previsao_comercio.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 19 gerado")

def grafico20_posterior_bayesiano(dados, pasta):
    """Gráfico 20: Distribuição posterior bayesiana"""
    fig, axes = plt.subplots(1,2,figsize=(14,6))
    from scipy.stats import norm, beta
    # Normal posterior
    x = np.linspace(0, 15, 200)
    axes[0].plot(x, norm.pdf(x, 5, 3), '--', color=CORES[3], linewidth=2, label='Prior N(5,3²)')
    axes[0].plot(x, norm.pdf(x, 7, 1.5), '-', color=CORES[0], linewidth=2, label='Posterior')
    axes[0].fill_between(x, norm.pdf(x, 7, 1.5), alpha=0.3, color=CORES[0])
    axes[0].set_title('Posterior - Taxa de Crescimento')
    axes[0].set_xlabel('Taxa (%)'); axes[0].legend()
    # Beta posterior
    x2 = np.linspace(0, 1, 200)
    axes[1].plot(x2, beta.pdf(x2, 2, 2), '--', color=CORES[3], linewidth=2, label='Prior Beta(2,2)')
    axes[1].plot(x2, beta.pdf(x2, 80, 24), '-', color=CORES[1], linewidth=2, label='Posterior Beta(80,24)')
    axes[1].fill_between(x2, beta.pdf(x2, 80, 24), alpha=0.3, color=CORES[1])
    axes[1].set_title('Posterior - Cobertura ESF')
    axes[1].set_xlabel('Proporção'); axes[1].legend()
    fig.suptitle('Distribuições Posteriores Bayesianas')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico20_posterior_bayesiano.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 20 gerado")

def grafico21_industrial_projecao(dados, pasta):
    """Gráfico 21: Evolução e projeção industrial"""
    fig, ax = plt.subplots(figsize=(12,6))
    if 'df_evolucao_industrial' in dados:
        di = dados['df_evolucao_industrial']
        ax.plot(di['ano'], di['pib_industrial_bi'], 'o-', color=CORES[0], linewidth=2, label='PIB Industrial (bi)')
    if 'df_projecoes_industriais' in dados:
        dp = dados['df_projecoes_industriais']
        ax.plot(dp['ano'], dp['pib_industrial_bi'], 's--', color=CORES[1], linewidth=2, label='Projeção 2026-2032')
    ax.set_xlabel('Ano'); ax.set_ylabel('PIB Industrial (R$ bilhões)')
    ax.set_title('Evolução e Projeção do PIB Industrial - SJP'); ax.legend()
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico21_industrial.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 21 gerado")

def grafico22_morbidade(dados, pasta):
    """Gráfico 22: Causas de internação"""
    if 'df_morbidade' not in dados: return
    fig, ax = plt.subplots(figsize=(12,7))
    dm = dados['df_morbidade'].sort_values('internacoes', ascending=True)
    ax.barh(dm['causa'], dm['internacoes'], color=CORES[:len(dm)], alpha=0.8)
    ax.set_xlabel('Internações Anuais'); ax.set_title('Principais Causas de Internação - SJP')
    fig.tight_layout(); fig.savefig(os.path.join(pasta,'grafico22_morbidade.png'),dpi=150)
    plt.close(); print("   ✅ Gráfico 22 gerado")

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 27 - GERADOR DE GRÁFICOS (20+ GRÁFICOS)")
    print("="*70)
    configurar_estilo()
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultados')
    os.makedirs(pasta, exist_ok=True)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        from modulo05_dados_industrias import executar_modulo as m5
        dados_modulos = {**m1(), **m2(), **m3(), **m5()}
    print(f"\n📊 Gerando gráficos em: {pasta}")
    grafico01_crescimento_populacional(dados_modulos, pasta)
    grafico02_taxa_crescimento(dados_modulos, pasta)
    grafico03_piramide_etaria(dados_modulos, pasta)
    grafico04_evolucao_empresas(dados_modulos, pasta)
    grafico05_composicao_setorial(dados_modulos, pasta)
    grafico06_pib_historico(dados_modulos, pasta)
    grafico07_evolucao_saude(dados_modulos, pasta)
    grafico08_heatmap_correlacao(dados_modulos, pasta)
    grafico09_regressao_pop_comercio(dados_modulos, pasta)
    grafico10_polinomial(dados_modulos, pasta)
    grafico11_decomposicao_temporal(dados_modulos, pasta)
    grafico12_previsao_arima(dados_modulos, pasta)
    grafico13_boxplot_bairros(dados_modulos, pasta)
    grafico14_dendrograma(dados_modulos, pasta)
    grafico15_pca_biplot(dados_modulos, pasta)
    grafico16_mapa_calor(dados_modulos, pasta)
    grafico17_violin_renda(dados_modulos, pasta)
    grafico18_radar_bairros(dados_modulos, pasta)
    grafico19_previsao_hw(dados_modulos, pasta)
    grafico20_posterior_bayesiano(dados_modulos, pasta)
    grafico21_industrial_projecao(dados_modulos, pasta)
    grafico22_morbidade(dados_modulos, pasta)
    n_graficos = len([f for f in os.listdir(pasta) if f.startswith('grafico') and f.endswith('.png')])
    print(f"\n✅ Módulo 27 concluído! {n_graficos} gráficos gerados.")
    return {'pasta_graficos': pasta, 'n_graficos': n_graficos}

if __name__=='__main__':
    executar_modulo()
