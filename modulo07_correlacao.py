"""
Módulo 07 - Análise de Correlação
==================================
Autor: Luiz Tiago Wilcke
Correlação de Pearson, Spearman, Kendall entre indicadores.
"""
import numpy as np
import pandas as pd
from scipy import stats

def construir_matriz_indicadores(dados_modulos):
    """Constrói matriz com indicadores alinhados por ano."""
    anos_ref = [2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024]
    df = pd.DataFrame({'ano': anos_ref})
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        df = df.merge(dc[['ano','total_empresas','pessoal_ocupado','salario_medio']],
                      on='ano', how='left')
    if 'df_evolucao_saude' in dados_modulos:
        ds = dados_modulos['df_evolucao_saude']
        df = df.merge(ds[['ano','total_leitos','total_medicos','cobertura_esf_pct']],
                      on='ano', how='left')
    if 'df_evolucao_industrial' in dados_modulos:
        di = dados_modulos['df_evolucao_industrial']
        df = df.merge(di[['ano','pib_industrial_bi','empregados_industria']],
                      on='ano', how='left')
    df = df.dropna()
    return df

def correlacao_pearson(df):
    """Matriz de correlação de Pearson: r = Σ(xi-x̄)(yi-ȳ) / √(Σ(xi-x̄)²Σ(yi-ȳ)²)"""
    colunas_num = df.select_dtypes(include=[np.number]).columns.drop('ano')
    return df[colunas_num].corr(method='pearson')

def correlacao_spearman(df):
    """Correlação de Spearman baseada em postos (ranks)."""
    colunas_num = df.select_dtypes(include=[np.number]).columns.drop('ano')
    return df[colunas_num].corr(method='spearman')

def correlacao_kendall(df):
    """Correlação Tau de Kendall."""
    colunas_num = df.select_dtypes(include=[np.number]).columns.drop('ano')
    return df[colunas_num].corr(method='kendall')

def teste_significancia_correlacao(df):
    """Testa significância estatística de cada par de correlação."""
    colunas_num = df.select_dtypes(include=[np.number]).columns.drop('ano')
    resultados = []
    for i, c1 in enumerate(colunas_num):
        for c2 in colunas_num[i+1:]:
            dados_validos = df[[c1, c2]].dropna()
            if len(dados_validos) >= 3:
                r, p = stats.pearsonr(dados_validos[c1], dados_validos[c2])
                resultados.append({'var1':c1,'var2':c2,'r_pearson':r,'p_valor':p,
                    'significativo_5pct':'Sim' if p<0.05 else 'Não'})
    return pd.DataFrame(resultados)

def correlacao_parcial(df, var1, var2, controle):
    """Correlação parcial controlando por uma terceira variável."""
    dados = df[[var1, var2, controle]].dropna()
    if len(dados) < 4:
        return np.nan
    r12, _ = stats.pearsonr(dados[var1], dados[var2])
    r13, _ = stats.pearsonr(dados[var1], dados[controle])
    r23, _ = stats.pearsonr(dados[var2], dados[controle])
    denom = np.sqrt((1 - r13**2) * (1 - r23**2))
    if denom == 0:
        return np.nan
    return (r12 - r13 * r23) / denom

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 07 - ANÁLISE DE CORRELAÇÃO")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        from modulo05_dados_industrias import executar_modulo as m5
        dados_modulos = {**m2(), **m3(), **m5()}
    df = construir_matriz_indicadores(dados_modulos)
    print(f"\n📊 Matriz de indicadores: {df.shape}")
    corr_p = correlacao_pearson(df)
    print("\n🔗 Correlação de Pearson:")
    print(corr_p.round(3).to_string())
    corr_s = correlacao_spearman(df)
    print("\n🔗 Correlação de Spearman:")
    print(corr_s.round(3).to_string())
    df_sig = teste_significancia_correlacao(df)
    print("\n📋 Significância das correlações:")
    print(df_sig.to_string(index=False))
    print("\n✅ Módulo 07 concluído!")
    return {'df_indicadores':df,'corr_pearson':corr_p,'corr_spearman':corr_s,
            'corr_kendall':correlacao_kendall(df),'df_significancia':df_sig}

if __name__=='__main__':
    executar_modulo()
