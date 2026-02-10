"""
Módulo 16 - Decomposição de Séries Temporais
==============================================
Autor: Luiz Tiago Wilcke
Decomposição aditiva e multiplicativa, tendência, sazonalidade, resíduo.
"""
import numpy as np
import pandas as pd

def media_movel(serie, janela=3):
    """Média móvel centrada."""
    n = len(serie)
    resultado = np.full(n, np.nan)
    meio = janela//2
    for i in range(meio, n-meio):
        resultado[i] = np.mean(serie[i-meio:i+meio+1])
    return resultado

def decomposicao_aditiva(serie, periodo=5):
    """Y_t = T_t + S_t + R_t"""
    n = len(serie)
    # Tendência via média móvel
    tendencia = media_movel(serie, periodo)
    # Componente dessazonalizado
    dessaz = serie - tendencia
    # Sazonalidade média
    sazonalidade = np.zeros(n)
    for i in range(n):
        pos = i % periodo
        vals = [dessaz[j] for j in range(pos, n, periodo) if not np.isnan(dessaz[j])]
        sazonalidade[i] = np.mean(vals) if vals else 0
    # Resíduo
    residuo = serie - tendencia - sazonalidade
    return {'tendencia':tendencia,'sazonalidade':sazonalidade,'residuo':residuo}

def decomposicao_multiplicativa(serie, periodo=5):
    """Y_t = T_t × S_t × R_t"""
    n = len(serie)
    tendencia = media_movel(serie, periodo)
    # Razão
    razao = np.where(tendencia>0, serie/tendencia, 1.0)
    sazonalidade = np.ones(n)
    for i in range(n):
        pos = i % periodo
        vals = [razao[j] for j in range(pos, n, periodo)
                if not np.isnan(razao[j]) and razao[j]>0]
        sazonalidade[i] = np.mean(vals) if vals else 1.0
    residuo = np.where((tendencia>0)&(sazonalidade>0),
                       serie/(tendencia*sazonalidade), 1.0)
    return {'tendencia':tendencia,'sazonalidade':sazonalidade,'residuo':residuo}

def forca_tendencia(tendencia):
    """Força da tendência: FT = 1 - Var(R)/Var(T+R)"""
    t_valido = tendencia[~np.isnan(tendencia)]
    if len(t_valido) < 3:
        return 0
    return max(0, 1 - np.var(np.diff(t_valido))/np.var(t_valido))

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 16 - DECOMPOSIÇÃO DE SÉRIES TEMPORAIS")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = {**m1(), **m2()}
    resultados = {}
    if 'df_anual' in dados_modulos:
        pop = dados_modulos['df_anual']['populacao'].values.astype(float)
        dec_ad = decomposicao_aditiva(pop)
        ft = forca_tendencia(dec_ad['tendencia'])
        print(f"\n📊 Decomposição Aditiva - População:")
        print(f"   Força da tendência: {ft:.4f}")
        dec_mult = decomposicao_multiplicativa(pop)
        resultados['decomp_pop_aditiva'] = dec_ad
        resultados['decomp_pop_multiplicativa'] = dec_mult
    if 'df_comercio' in dados_modulos:
        emp = dados_modulos['df_comercio']['total_empresas'].values.astype(float)
        dec_emp = decomposicao_aditiva(emp, periodo=3)
        ft2 = forca_tendencia(dec_emp['tendencia'])
        print(f"\n📊 Decomposição Aditiva - Empresas:")
        print(f"   Força da tendência: {ft2:.4f}")
        resultados['decomp_empresas'] = dec_emp
    print("\n✅ Módulo 16 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
