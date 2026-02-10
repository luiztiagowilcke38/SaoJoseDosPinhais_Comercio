"""
Módulo 19 - Análise de Tendência e Sazonalidade
=================================================
Autor: Luiz Tiago Wilcke
Mann-Kendall, Sen's slope, periodograma.
"""
import numpy as np
import pandas as pd
from scipy import stats

def teste_mann_kendall(serie):
    """Teste de Mann-Kendall para tendência: S = Σ sgn(x_j - x_i)"""
    n = len(serie)
    s = 0
    for i in range(n-1):
        for j in range(i+1, n):
            s += np.sign(serie[j]-serie[i])
    # Variância
    var_s = n*(n-1)*(2*n+5)/18
    # Z-score
    if s>0: z = (s-1)/np.sqrt(var_s)
    elif s<0: z = (s+1)/np.sqrt(var_s)
    else: z = 0
    p_valor = 2*(1-stats.norm.cdf(abs(z)))
    tendencia = 'Crescente' if z>0 and p_valor<0.05 else ('Decrescente' if z<0 and p_valor<0.05 else 'Sem tendência')
    return {'S':s,'var_S':var_s,'Z':z,'p_valor':p_valor,'tendencia':tendencia}

def inclinacao_sen(serie, tempos=None):
    """Sen's slope: mediana de (y_j-y_i)/(t_j-t_i) para todos i<j"""
    n = len(serie)
    if tempos is None:
        tempos = np.arange(n)
    inclinacoes = []
    for i in range(n):
        for j in range(i+1,n):
            if tempos[j]!=tempos[i]:
                inclinacoes.append((serie[j]-serie[i])/(tempos[j]-tempos[i]))
    return np.median(inclinacoes) if inclinacoes else 0

def periodograma(serie):
    """Periodograma: I(ω) = |Σ x_t e^{-iωt}|² / n"""
    n = len(serie)
    serie_cent = serie - np.mean(serie)
    fft = np.fft.fft(serie_cent)
    potencia = np.abs(fft[:n//2])**2/n
    frequencias = np.fft.fftfreq(n)[:n//2]
    periodos = np.where(frequencias>0, 1/frequencias, np.inf)
    return frequencias, periodos, potencia

def indice_sazonalidade(serie, periodo):
    """Calcula índices sazonais."""
    n = len(serie)
    n_ciclos = n//periodo
    if n_ciclos < 1:
        return np.ones(periodo)
    medias_periodo = []
    for i in range(periodo):
        vals = [serie[j*periodo+i] for j in range(n_ciclos) if j*periodo+i<n]
        medias_periodo.append(np.mean(vals) if vals else 0)
    media_geral = np.mean(medias_periodo) if medias_periodo else 1
    indices = [m/media_geral if media_geral>0 else 1 for m in medias_periodo]
    return np.array(indices)

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 19 - ANÁLISE DE TENDÊNCIA E SAZONALIDADE")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = {**m1(), **m2()}
    resultados = {}
    # Mann-Kendall para população
    if 'df_anual' in dados_modulos:
        pop = dados_modulos['df_anual']['populacao'].values.astype(float)
        mk = teste_mann_kendall(pop)
        print(f"\n📊 Mann-Kendall (População):")
        print(f"   S={mk['S']}, Z={mk['Z']:.3f}, p={mk['p_valor']:.6f}")
        print(f"   Tendência: {mk['tendencia']}")
        sen = inclinacao_sen(pop)
        print(f"   Sen's slope: {sen:.2f} habitantes/ano")
        freq, per, pot = periodograma(pop)
        idx_max = np.argmax(pot[1:])+1
        print(f"\n📊 Periodograma: período dominante = {per[idx_max]:.1f} anos")
        resultados['mk_populacao'] = mk
        resultados['sen_slope_pop'] = sen
    # Mann-Kendall para empresas
    if 'df_comercio' in dados_modulos:
        emp = dados_modulos['df_comercio']['total_empresas'].values.astype(float)
        mk2 = teste_mann_kendall(emp)
        print(f"\n📊 Mann-Kendall (Empresas):")
        print(f"   S={mk2['S']}, Z={mk2['Z']:.3f}, p={mk2['p_valor']:.6f}")
        print(f"   Tendência: {mk2['tendencia']}")
        sen2 = inclinacao_sen(emp)
        print(f"   Sen's slope: {sen2:.2f} empresas/período")
        resultados['mk_empresas'] = mk2
    print("\n✅ Módulo 19 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
