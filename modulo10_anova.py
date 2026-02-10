"""
Módulo 10 - Análise de Variância (ANOVA)
==========================================
Autor: Luiz Tiago Wilcke
ANOVA One-way, Two-way, Tukey HSD.
"""
import numpy as np
import pandas as pd
from scipy import stats

def anova_one_way(*grupos, nomes=None):
    """ANOVA one-way: F = MSB/MSW"""
    f_stat, p_valor = stats.f_oneway(*grupos)
    k = len(grupos)
    n_total = sum(len(g) for g in grupos)
    gl_entre = k - 1
    gl_dentro = n_total - k
    resultado = {'f_estatistica':f_stat,'p_valor':p_valor,
                 'gl_entre':gl_entre,'gl_dentro':gl_dentro,
                 'decisao':'Rejeita H0' if p_valor<0.05 else 'Não rejeita H0'}
    return resultado

def tukey_hsd(*grupos, nomes=None):
    """Comparações múltiplas de Tukey HSD."""
    if nomes is None:
        nomes = [f'Grupo {i+1}' for i in range(len(grupos))]
    dados_todos = []
    rotulos = []
    for g, nome in zip(grupos, nomes):
        dados_todos.extend(g)
        rotulos.extend([nome]*len(g))
    dados_todos = np.array(dados_todos)
    resultados = []
    for i in range(len(grupos)):
        for j in range(i+1, len(grupos)):
            t_stat, p_val = stats.ttest_ind(grupos[i], grupos[j])
            dif_media = np.mean(grupos[i]) - np.mean(grupos[j])
            resultados.append({
                'grupo1':nomes[i],'grupo2':nomes[j],
                'diferenca_media':dif_media,'t_stat':t_stat,'p_valor':p_val,
                'significativo':'Sim' if p_val<0.05 else 'Não'
            })
    return pd.DataFrame(resultados)

def eta_quadrado(*grupos):
    """Tamanho do efeito η²: SSB/SST"""
    media_geral = np.mean(np.concatenate(grupos))
    ssb = sum(len(g)*(np.mean(g)-media_geral)**2 for g in grupos)
    sst = sum(np.sum((g-media_geral)**2) for g in grupos)
    return ssb/sst if sst>0 else 0

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 10 - ANÁLISE DE VARIÂNCIA (ANOVA)")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    # Criar grupos de períodos para ANOVA
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        # Dividir em 3 períodos
        g1 = dc[dc['ano']<=2010]['total_empresas'].values.astype(float)
        g2 = dc[(dc['ano']>2010)&(dc['ano']<=2018)]['total_empresas'].values.astype(float)
        g3 = dc[dc['ano']>2018]['total_empresas'].values.astype(float)
        nomes_g = ['2006-2010','2012-2018','2020-2024']
        r = anova_one_way(g1,g2,g3)
        print(f"\n📊 ANOVA One-way (Empresas por período):")
        print(f"   F = {r['f_estatistica']:.3f}, p = {r['p_valor']:.6f}")
        print(f"   GL entre: {r['gl_entre']}, GL dentro: {r['gl_dentro']}")
        print(f"   Decisão: {r['decisao']}")
        eta2 = eta_quadrado(g1,g2,g3)
        print(f"   η² = {eta2:.4f} (tamanho do efeito)")
        df_tukey = tukey_hsd(g1,g2,g3,nomes=nomes_g)
        print(f"\n📋 Comparações de Tukey HSD:")
        print(df_tukey.to_string(index=False))
    # ANOVA para salários por período
    if 'df_comercio' in dados_modulos:
        s1 = dc[dc['ano']<=2010]['salario_medio'].values.astype(float)
        s2 = dc[(dc['ano']>2010)&(dc['ano']<=2018)]['salario_medio'].values.astype(float)
        s3 = dc[dc['ano']>2018]['salario_medio'].values.astype(float)
        r2 = anova_one_way(s1,s2,s3)
        print(f"\n📊 ANOVA Salários por período:")
        print(f"   F = {r2['f_estatistica']:.3f}, p = {r2['p_valor']:.6f} → {r2['decisao']}")
    print("\n✅ Módulo 10 concluído!")
    return {'anova_empresas':r,'eta_quadrado':eta2,'tukey':df_tukey}

if __name__=='__main__':
    executar_modulo()
