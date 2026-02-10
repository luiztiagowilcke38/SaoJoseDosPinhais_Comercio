"""
Módulo 09 - Intervalos de Confiança
=====================================
Autor: Luiz Tiago Wilcke
IC paramétricos e bootstrap para médias, proporções, diferenças.
"""
import numpy as np
import pandas as pd
from scipy import stats

def ic_media_normal(dados, confianca=0.95):
    """IC para média: x̄ ± t_{α/2,n-1} × s/√n"""
    n = len(dados)
    media = np.mean(dados)
    erro = stats.sem(dados)
    t_crit = stats.t.ppf((1+confianca)/2, n-1)
    return {'media':media,'erro_padrao':erro,'margem':t_crit*erro,
            'ic_inferior':media-t_crit*erro,'ic_superior':media+t_crit*erro,
            'confianca':confianca}

def ic_bootstrap(dados, n_boot=10000, confianca=0.95):
    """IC via bootstrap não-paramétrico (percentil)."""
    np.random.seed(42)
    medias_boot = []
    for _ in range(n_boot):
        amostra = np.random.choice(dados, size=len(dados), replace=True)
        medias_boot.append(np.mean(amostra))
    medias_boot = np.array(medias_boot)
    alfa = (1-confianca)/2
    return {'media_boot':np.mean(medias_boot),'desvio_boot':np.std(medias_boot),
            'ic_inferior':np.percentile(medias_boot,alfa*100),
            'ic_superior':np.percentile(medias_boot,(1-alfa)*100),
            'metodo':'Bootstrap percentil','n_boot':n_boot}

def ic_proporcao(sucessos, n, confianca=0.95):
    """IC de Wilson para proporção."""
    p_hat = sucessos/n
    z = stats.norm.ppf((1+confianca)/2)
    denom = 1 + z**2/n
    centro = (p_hat + z**2/(2*n))/denom
    margem = z*np.sqrt(p_hat*(1-p_hat)/n + z**2/(4*n**2))/denom
    return {'proporcao':p_hat,'ic_inferior':centro-margem,
            'ic_superior':centro+margem,'metodo':'Wilson'}

def ic_diferenca_medias(dados1, dados2, confianca=0.95):
    """IC para diferença de médias (Welch)."""
    n1, n2 = len(dados1), len(dados2)
    m1, m2 = np.mean(dados1), np.mean(dados2)
    s1, s2 = np.std(dados1,ddof=1), np.std(dados2,ddof=1)
    se = np.sqrt(s1**2/n1 + s2**2/n2)
    gl_num = (s1**2/n1 + s2**2/n2)**2
    gl_den = (s1**2/n1)**2/(n1-1) + (s2**2/n2)**2/(n2-1)
    gl = gl_num/gl_den if gl_den>0 else min(n1,n2)-1
    t_crit = stats.t.ppf((1+confianca)/2, gl)
    dif = m1-m2
    return {'diferenca':dif,'erro_padrao':se,'gl':gl,
            'ic_inferior':dif-t_crit*se,'ic_superior':dif+t_crit*se}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 09 - INTERVALOS DE CONFIANÇA")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        dados_modulos = {**m2(), **m3()}
    resultados = {}
    if 'df_comercio' in dados_modulos:
        emp = dados_modulos['df_comercio']['total_empresas'].values.astype(float)
        ic_n = ic_media_normal(emp)
        print(f"\n📊 IC Normal (95%) - Total Empresas:")
        print(f"   Média: {ic_n['media']:,.0f} [{ic_n['ic_inferior']:,.0f}, {ic_n['ic_superior']:,.0f}]")
        ic_b = ic_bootstrap(emp)
        print(f"\n📊 IC Bootstrap (95%) - Total Empresas:")
        print(f"   Média: {ic_b['media_boot']:,.0f} [{ic_b['ic_inferior']:,.0f}, {ic_b['ic_superior']:,.0f}]")
        resultados['ic_empresas_normal'] = ic_n
        resultados['ic_empresas_bootstrap'] = ic_b
    if 'df_evolucao_saude' in dados_modulos:
        ds = dados_modulos['df_evolucao_saude']
        ic_dif = ic_diferenca_medias(ds['total_medicos'].values.astype(float),
                                     ds['total_enfermeiros'].values.astype(float))
        print(f"\n📊 IC Diferença Médicos-Enfermeiros:")
        print(f"   Diferença: {ic_dif['diferenca']:,.0f} [{ic_dif['ic_inferior']:,.0f}, {ic_dif['ic_superior']:,.0f}]")
        resultados['ic_dif_medicos_enfermeiros'] = ic_dif
    # Proporção de cobertura ESF
    ic_prop = ic_proporcao(78, 100)
    print(f"\n📊 IC Wilson - Cobertura ESF:")
    print(f"   Proporção: {ic_prop['proporcao']:.2f} [{ic_prop['ic_inferior']:.3f}, {ic_prop['ic_superior']:.3f}]")
    resultados['ic_proporcao_esf'] = ic_prop
    print("\n✅ Módulo 09 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
