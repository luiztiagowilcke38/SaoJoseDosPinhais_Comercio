"""
Módulo 18 - Suavização Exponencial (Holt-Winters)
===================================================
Autor: Luiz Tiago Wilcke
Holt-Winters aditivo e multiplicativo, otimização de parâmetros.
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

def suavizacao_simples(serie, alfa=0.3):
    """SES: S_t = αy_t + (1-α)S_{t-1}"""
    n = len(serie)
    suav = np.zeros(n)
    suav[0] = serie[0]
    for t in range(1, n):
        suav[t] = alfa*serie[t] + (1-alfa)*suav[t-1]
    return suav

def holt_linear(serie, alfa=0.3, beta=0.1):
    """Holt: L_t = αy_t + (1-α)(L_{t-1}+b_{t-1}); b_t = β(L_t-L_{t-1})+(1-β)b_{t-1}"""
    n = len(serie)
    nivel = np.zeros(n)
    tendencia = np.zeros(n)
    nivel[0] = serie[0]
    tendencia[0] = serie[1]-serie[0] if n>1 else 0
    for t in range(1,n):
        nivel[t] = alfa*serie[t]+(1-alfa)*(nivel[t-1]+tendencia[t-1])
        tendencia[t] = beta*(nivel[t]-nivel[t-1])+(1-beta)*tendencia[t-1]
    return nivel, tendencia

def holt_winters_aditivo(serie, alfa=0.3, beta=0.1, gama=0.1, periodo=5):
    """HW aditivo: y_t = L_t + b_t + S_t + e_t"""
    n = len(serie)
    nivel = np.zeros(n)
    tend = np.zeros(n)
    sazonal = np.zeros(n+periodo)
    # Inicialização
    nivel[0] = np.mean(serie[:periodo])
    tend[0] = (np.mean(serie[periodo:2*periodo]) - np.mean(serie[:periodo]))/periodo if n>=2*periodo else 0
    for i in range(periodo):
        sazonal[i] = serie[i] - nivel[0] if i<n else 0
    for t in range(1,n):
        nivel[t] = alfa*(serie[t]-sazonal[t-periodo])+(1-alfa)*(nivel[t-1]+tend[t-1])
        tend[t] = beta*(nivel[t]-nivel[t-1])+(1-beta)*tend[t-1]
        sazonal[t+periodo] = gama*(serie[t]-nivel[t])+(1-gama)*sazonal[t]
    return nivel, tend, sazonal[:n]

def prever_holt_winters(nivel, tend, sazonal, n_passos, periodo):
    """Previsão HW para n passos à frente."""
    previsoes = []
    ultimo_nivel = nivel[-1]
    ultima_tend = tend[-1]
    for h in range(1, n_passos+1):
        idx_saz = len(sazonal)-periodo+(h-1)%periodo
        s = sazonal[idx_saz] if 0<=idx_saz<len(sazonal) else 0
        previsoes.append(ultimo_nivel + h*ultima_tend + s)
    return np.array(previsoes)

def otimizar_alfa(serie):
    """Otimiza α para SES via MSE."""
    def mse_ses(alfa):
        if alfa<=0 or alfa>=1: return 1e10
        suav = suavizacao_simples(serie, alfa)
        return np.mean((serie[1:]-suav[:-1])**2)
    res = minimize_scalar(mse_ses, bounds=(0.01,0.99), method='bounded')
    return res.x

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 18 - SUAVIZAÇÃO EXPONENCIAL (HOLT-WINTERS)")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        dados_modulos = m1()
    resultados = {}
    if 'df_anual' in dados_modulos:
        pop = dados_modulos['df_anual']['populacao'].values.astype(float)
        # Otimizar α
        alfa_otimo = otimizar_alfa(pop)
        print(f"\n📊 SES α ótimo: {alfa_otimo:.4f}")
        ses = suavizacao_simples(pop, alfa_otimo)
        # Holt
        nivel, tend = holt_linear(pop, alfa=0.5, beta=0.2)
        previsoes_holt = [nivel[-1]+h*tend[-1] for h in range(1,8)]
        print(f"\n📈 Holt Linear - Previsões 2026-2032:")
        for a, p in zip(range(2026,2033), previsoes_holt):
            print(f"   {a}: {int(p):,}")
        # Holt-Winters
        nv, td, sz = holt_winters_aditivo(pop, alfa=0.4, beta=0.15, gama=0.1, periodo=5)
        prev_hw = prever_holt_winters(nv, td, sz, 7, 5)
        print(f"\n📈 Holt-Winters - Previsões 2026-2032:")
        for a, p in zip(range(2026,2033), prev_hw):
            print(f"   {a}: {int(p):,}")
        resultados['ses'] = ses
        resultados['alfa_otimo'] = alfa_otimo
        resultados['previsoes_holt'] = dict(zip(range(2026,2033), [int(p) for p in previsoes_holt]))
        resultados['previsoes_hw'] = dict(zip(range(2026,2033), [int(p) for p in prev_hw]))
    print("\n✅ Módulo 18 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
