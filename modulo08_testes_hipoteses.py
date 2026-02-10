"""
Módulo 08 - Testes de Hipóteses
================================
Autor: Luiz Tiago Wilcke
Teste t, chi-quadrado, Kolmogorov-Smirnov, Shapiro-Wilk, Mann-Whitney.
"""
import numpy as np
import pandas as pd
from scipy import stats

def teste_t_uma_amostra(dados, media_hipotese, nome=""):
    """H0: μ = μ0 vs H1: μ ≠ μ0"""
    t_stat, p_valor = stats.ttest_1samp(dados, media_hipotese)
    return {'teste':'t uma amostra','variavel':nome,'estatistica':t_stat,
            'p_valor':p_valor,'h0':f'μ = {media_hipotese}',
            'decisao':'Rejeita H0' if p_valor<0.05 else 'Não rejeita H0'}

def teste_t_duas_amostras(dados1, dados2, nome1="G1", nome2="G2"):
    """H0: μ1 = μ2 (amostras independentes)"""
    t_stat, p_valor = stats.ttest_ind(dados1, dados2, equal_var=False)
    return {'teste':'t duas amostras (Welch)','comparacao':f'{nome1} vs {nome2}',
            'estatistica':t_stat,'p_valor':p_valor,
            'decisao':'Rejeita H0' if p_valor<0.05 else 'Não rejeita H0'}

def teste_chi_quadrado(observado, esperado, nome=""):
    """Teste qui-quadrado de aderência: χ² = Σ(O-E)²/E"""
    chi2, p_valor = stats.chisquare(observado, f_exp=esperado)
    return {'teste':'Chi-quadrado','variavel':nome,'chi2':chi2,
            'p_valor':p_valor,'gl':len(observado)-1,
            'decisao':'Rejeita H0' if p_valor<0.05 else 'Não rejeita H0'}

def teste_mann_whitney(dados1, dados2, nome1="G1", nome2="G2"):
    """Teste não-paramétrico de Mann-Whitney U."""
    u_stat, p_valor = stats.mannwhitneyu(dados1, dados2, alternative='two-sided')
    return {'teste':'Mann-Whitney U','comparacao':f'{nome1} vs {nome2}',
            'estatistica':u_stat,'p_valor':p_valor,
            'decisao':'Rejeita H0' if p_valor<0.05 else 'Não rejeita H0'}

def teste_kolmogorov_smirnov(dados, nome=""):
    """Teste KS de normalidade."""
    stat, p = stats.kstest(dados, 'norm', args=(np.mean(dados), np.std(dados)))
    return {'teste':'Kolmogorov-Smirnov','variavel':nome,'estatistica':stat,
            'p_valor':p,'decisao':'Normal' if p>0.05 else 'Não normal'}

def teste_levene(*grupos, nomes=None):
    """Teste de Levene para homogeneidade de variâncias."""
    stat, p = stats.levene(*grupos)
    return {'teste':'Levene','estatistica':stat,'p_valor':p,
            'decisao':'Variâncias iguais' if p>0.05 else 'Variâncias diferentes'}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 08 - TESTES DE HIPÓTESES")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        dados_modulos = {**m2(), **m3()}
    resultados = []
    # Teste se crescimento médio de empresas > 5%
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        taxas = dc['total_empresas'].pct_change().dropna()*100
        r = teste_t_uma_amostra(taxas.values, 5.0, 'Taxa crescimento empresas')
        resultados.append(r)
        print(f"\n🔬 {r['teste']}: t={r['estatistica']:.3f}, p={r['p_valor']:.4f} → {r['decisao']}")
        # Normalidade
        r2 = teste_kolmogorov_smirnov(dc['total_empresas'].values, 'Total empresas')
        resultados.append(r2)
        print(f"   KS: stat={r2['estatistica']:.3f}, p={r2['p_valor']:.4f} → {r2['decisao']}")
    # Saúde: teste proporção médicos vs enfermeiros
    if 'df_evolucao_saude' in dados_modulos:
        ds = dados_modulos['df_evolucao_saude']
        r3 = teste_t_duas_amostras(ds['total_medicos'].values,
              ds['total_enfermeiros'].values, 'Médicos', 'Enfermeiros')
        resultados.append(r3)
        print(f"\n🔬 {r3['teste']}: t={r3['estatistica']:.3f}, p={r3['p_valor']:.4f} → {r3['decisao']}")
        r4 = teste_mann_whitney(ds['total_medicos'].values,
              ds['total_enfermeiros'].values, 'Médicos', 'Enfermeiros')
        resultados.append(r4)
        print(f"   MW: U={r4['estatistica']:.1f}, p={r4['p_valor']:.4f} → {r4['decisao']}")
    # Chi-quadrado: distribuição setorial vs uniforme
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        ultimo = dc.iloc[-1]
        obs = [ultimo['comercio_varejo'],ultimo['comercio_atacado'],ultimo['servicos'],
               ultimo['industria'],ultimo['agropecuaria'],ultimo['construcao_civil']]
        esp = [sum(obs)/len(obs)]*len(obs)
        r5 = teste_chi_quadrado(obs, esp, 'Distribuição setorial')
        resultados.append(r5)
        print(f"\n🔬 {r5['teste']}: χ²={r5['chi2']:.2f}, p={r5['p_valor']:.6f} → {r5['decisao']}")
    print("\n✅ Módulo 08 concluído!")
    return {'resultados_testes': resultados}

if __name__=='__main__':
    executar_modulo()
