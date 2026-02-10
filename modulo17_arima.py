"""
Módulo 17 - ARIMA e SARIMA
============================
Autor: Luiz Tiago Wilcke
Modelos ARIMA(p,d,q), auto-seleção, diagnósticos, previsões 2026-2032.
"""
import numpy as np
import pandas as pd
from scipy import stats

def diferenciar(serie, d=1):
    """Diferenciação de ordem d."""
    resultado = serie.copy()
    for _ in range(d):
        resultado = np.diff(resultado)
    return resultado

def autocorrelacao(serie, lag_max=10):
    """ACF: ρ(k) = γ(k)/γ(0)"""
    n = len(serie)
    media = np.mean(serie)
    gamma0 = np.sum((serie-media)**2)/n
    acf_vals = []
    for k in range(lag_max+1):
        gamma_k = np.sum((serie[:n-k]-media)*(serie[k:]-media))/n
        acf_vals.append(gamma_k/gamma0 if gamma0>0 else 0)
    return np.array(acf_vals)

def autocorrelacao_parcial(serie, lag_max=10):
    """PACF via equações de Yule-Walker."""
    acf = autocorrelacao(serie, lag_max)
    pacf = [1.0, acf[1]]
    for k in range(2, lag_max+1):
        # Durbin-Levinson
        phi = np.zeros((k+1, k+1))
        phi[1,1] = acf[1]
        for i in range(2, k+1):
            num = acf[i] - sum(phi[i-1,j]*acf[i-j] for j in range(1,i))
            den = 1 - sum(phi[i-1,j]*acf[j] for j in range(1,i))
            phi[i,i] = num/den if den!=0 else 0
            for j in range(1,i):
                phi[i,j] = phi[i-1,j] - phi[i,i]*phi[i-1,i-j]
        pacf.append(phi[k,k])
    return np.array(pacf)

def modelo_ar(serie, p=1):
    """Modelo AR(p): y_t = c + Σφᵢy_{t-i} + ε_t"""
    n = len(serie)
    if n <= p:
        return {'coefs':np.zeros(p+1),'residuos':np.zeros(0),'sigma2':0}
    Y = serie[p:]
    X = np.column_stack([serie[p-i-1:n-i-1] for i in range(p)])
    X = np.column_stack([np.ones(len(Y)), X])
    beta = np.linalg.lstsq(X, Y, rcond=None)[0]
    residuos = Y - X@beta
    sigma2 = np.var(residuos)
    return {'coefs':beta,'residuos':residuos,'sigma2':sigma2}

def prever_ar(serie, coefs, n_passos=7):
    """Previsão AR para n passos à frente."""
    p = len(coefs)-1
    resultado = list(serie[-p:])
    for _ in range(n_passos):
        pred = coefs[0] + sum(coefs[i+1]*resultado[-(i+1)] for i in range(p))
        resultado.append(pred)
    return np.array(resultado[p:])

def auto_arima_simples(serie, p_max=3, d_max=2):
    """Seleção automática do melhor AR(p) via AIC."""
    melhor_aic = np.inf
    melhor_p, melhor_d = 0, 0
    melhor_modelo = None
    for d in range(d_max+1):
        serie_d = diferenciar(serie, d) if d>0 else serie
        for p in range(1, p_max+1):
            if len(serie_d) <= p+1:
                continue
            modelo = modelo_ar(serie_d, p)
            n = len(modelo['residuos'])
            if n <= 0 or modelo['sigma2'] <= 0:
                continue
            k = p+1
            aic = n*np.log(modelo['sigma2'])+2*k
            if aic < melhor_aic:
                melhor_aic = aic
                melhor_p, melhor_d = p, d
                melhor_modelo = modelo
    return melhor_modelo, melhor_p, melhor_d, melhor_aic

def teste_ljung_box(residuos, lags=10):
    """Q = n(n+2) Σ ρ²(k)/(n-k), testa autocorrelação residual."""
    n = len(residuos)
    acf = autocorrelacao(residuos, lags)
    Q = n*(n+2)*sum(acf[k]**2/(n-k) for k in range(1, lags+1))
    p_valor = 1-stats.chi2.cdf(Q, lags)
    return {'Q':Q,'p_valor':p_valor,'ruido_branco':'Sim' if p_valor>0.05 else 'Não'}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 17 - ARIMA")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        dados_modulos = m1()
    resultados = {}
    if 'df_anual' in dados_modulos:
        pop = dados_modulos['df_anual']['populacao'].values.astype(float)
        anos = dados_modulos['df_anual']['ano'].values
        # ACF/PACF
        acf = autocorrelacao(pop, 10)
        pacf = autocorrelacao_parcial(pop, 10)
        print(f"\n📊 ACF (lags 1-5): {acf[1:6].round(3)}")
        print(f"   PACF (lags 1-5): {pacf[1:6].round(3)}")
        # Auto-ARIMA
        modelo, p, d, aic = auto_arima_simples(pop)
        print(f"\n🔮 Auto-ARIMA: AR({p}), d={d}, AIC={aic:.2f}")
        # Previsão 2026-2032
        serie_d = diferenciar(pop, d) if d>0 else pop
        previsoes_d = prever_ar(serie_d, modelo['coefs'], 7)
        # Reverter diferenciação
        if d==1:
            previsoes = np.cumsum(previsoes_d) + pop[-1]
        elif d==2:
            previsoes = np.cumsum(np.cumsum(previsoes_d)) + pop[-1]
        else:
            previsoes = previsoes_d
        anos_prev = list(range(2026, 2033))
        print(f"\n📈 Previsões populacionais 2026-2032:")
        for a, p_val in zip(anos_prev, previsoes):
            print(f"   {a}: {int(p_val):,}")
        # Diagnóstico
        lb = teste_ljung_box(modelo['residuos'])
        print(f"\n🔬 Ljung-Box: Q={lb['Q']:.2f}, p={lb['p_valor']:.4f} → Ruído branco: {lb['ruido_branco']}")
        resultados['acf'] = acf
        resultados['pacf'] = pacf
        resultados['previsoes_pop'] = dict(zip(anos_prev, previsoes.astype(int)))
        resultados['ljung_box'] = lb
    print("\n✅ Módulo 17 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
