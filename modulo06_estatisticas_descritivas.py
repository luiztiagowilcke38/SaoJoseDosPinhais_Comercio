"""
Módulo 06 - Estatísticas Descritivas
======================================
Autor: Luiz Tiago Wilcke
Média, mediana, moda, desvio padrão, variância, assimetria, curtose.
"""
import numpy as np
import pandas as pd
from scipy import stats

def calcular_descritivas(serie, nome="variável"):
    """Calcula todas as estatísticas descritivas de uma série."""
    n = len(serie)
    media = np.mean(serie)
    mediana = np.median(serie)
    desvio = np.std(serie, ddof=1)
    variancia = np.var(serie, ddof=1)
    assimetria = stats.skew(serie)
    curtose = stats.kurtosis(serie)
    minimo = np.min(serie)
    maximo = np.max(serie)
    amplitude = maximo - minimo
    q1 = np.percentile(serie, 25)
    q3 = np.percentile(serie, 75)
    iqr = q3 - q1
    coef_variacao = (desvio / media * 100) if media != 0 else 0
    erro_padrao = desvio / np.sqrt(n)
    return {
        'variavel': nome, 'n': n, 'media': media, 'mediana': mediana,
        'desvio_padrao': desvio, 'variancia': variancia,
        'assimetria': assimetria, 'curtose': curtose,
        'minimo': minimo, 'maximo': maximo, 'amplitude': amplitude,
        'q1': q1, 'q3': q3, 'iqr': iqr,
        'coef_variacao': coef_variacao, 'erro_padrao': erro_padrao
    }

def analise_completa(dados_modulos):
    """Análise descritiva completa de todos os indicadores."""
    resultados = []
    # População
    if 'df_anual' in dados_modulos:
        pop = dados_modulos['df_anual']['populacao'].values
        resultados.append(calcular_descritivas(pop, 'População'))
    # Comércio
    if 'df_comercio' in dados_modulos:
        emp = dados_modulos['df_comercio']['total_empresas'].values
        resultados.append(calcular_descritivas(emp, 'Total Empresas'))
        sal = dados_modulos['df_comercio']['salario_medio'].values
        resultados.append(calcular_descritivas(sal, 'Salário Médio'))
    # Saúde
    if 'df_evolucao_saude' in dados_modulos:
        leitos = dados_modulos['df_evolucao_saude']['total_leitos'].values
        resultados.append(calcular_descritivas(leitos, 'Total Leitos'))
        medicos = dados_modulos['df_evolucao_saude']['total_medicos'].values
        resultados.append(calcular_descritivas(medicos, 'Total Médicos'))
    # Indústria
    if 'df_evolucao_industrial' in dados_modulos:
        pib_ind = dados_modulos['df_evolucao_industrial']['pib_industrial_bi'].values
        resultados.append(calcular_descritivas(pib_ind, 'PIB Industrial (bi)'))
    return pd.DataFrame(resultados)

def teste_normalidade(serie, nome="variável"):
    """Testa normalidade com Shapiro-Wilk e Kolmogorov-Smirnov."""
    stat_sw, p_sw = stats.shapiro(serie) if len(serie) <= 5000 else (np.nan, np.nan)
    stat_ks, p_ks = stats.kstest(serie, 'norm', args=(np.mean(serie), np.std(serie)))
    return {'variavel': nome, 'shapiro_stat': stat_sw, 'shapiro_p': p_sw,
            'ks_stat': stat_ks, 'ks_p': p_ks,
            'normal_5pct': 'Sim' if p_sw > 0.05 else 'Não'}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 06 - ESTATÍSTICAS DESCRITIVAS")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        from modulo05_dados_industrias import executar_modulo as m5
        dados_modulos = {**m1(), **m2(), **m3(), **m5()}
    df_desc = analise_completa(dados_modulos)
    print("\n📊 Estatísticas Descritivas:")
    colunas_exibir = ['variavel','n','media','mediana','desvio_padrao','assimetria','curtose']
    print(df_desc[colunas_exibir].to_string(index=False))
    # Testes de normalidade
    testes = []
    if 'df_anual' in dados_modulos:
        testes.append(teste_normalidade(dados_modulos['df_anual']['populacao'].values, 'População'))
    if 'df_comercio' in dados_modulos:
        testes.append(teste_normalidade(dados_modulos['df_comercio']['total_empresas'].values, 'Empresas'))
    if testes:
        df_norm = pd.DataFrame(testes)
        print("\n🔬 Testes de Normalidade:")
        print(df_norm.to_string(index=False))
    print("\n✅ Módulo 06 concluído!")
    return {'df_descritivas': df_desc, 'dados_modulos': dados_modulos}

if __name__=='__main__':
    executar_modulo()
