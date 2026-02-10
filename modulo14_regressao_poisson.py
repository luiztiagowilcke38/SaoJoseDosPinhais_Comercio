"""
Módulo 14 - Regressão de Poisson
==================================
Autor: Luiz Tiago Wilcke
Contagem de estabelecimentos, sobredispersão, modelo binomial negativo.
"""
import numpy as np
import pandas as pd
from scipy import stats, optimize

def log_verossimilhanca_poisson(beta, X, y):
    """Log-verossimilhança: ℓ = Σ[yᵢlog(λᵢ) - λᵢ - log(yᵢ!)]"""
    lam = np.exp(X @ beta)
    lam = np.clip(lam, 1e-10, 1e10)
    ll = np.sum(y*np.log(lam) - lam)
    return -ll

def ajustar_poisson(X, y):
    """Ajusta modelo de Poisson via MLE."""
    n, p = X.shape
    X_aug = np.column_stack([np.ones(n), X])
    beta0 = np.zeros(p+1)
    res = optimize.minimize(log_verossimilhanca_poisson, beta0, args=(X_aug, y),
                           method='L-BFGS-B', options={'maxiter':5000})
    beta = res.x
    lambda_pred = np.exp(X_aug @ beta)
    residuos_pearson = (y - lambda_pred)/np.sqrt(lambda_pred)
    # Dispersão
    dispersao = np.sum(residuos_pearson**2)/(n-p-1) if n>p+1 else 1
    # AIC
    ll = -res.fun
    aic = -2*ll + 2*(p+1)
    return {'beta':beta,'lambda_pred':lambda_pred,'dispersao':dispersao,
            'aic':aic,'residuos_pearson':residuos_pearson}

def teste_sobredispersao(y, lambda_pred):
    """Testa sobredispersão: Var(Y) > E(Y)."""
    media = np.mean(y)
    variancia = np.var(y)
    razao = variancia/media if media>0 else 1
    return {'media':media,'variancia':variancia,'razao_var_media':razao,
            'sobredisperso':'Sim' if razao>1.5 else 'Não'}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 14 - REGRESSÃO DE POISSON")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    if 'df_bairros' in dados_modulos:
        df = dados_modulos['df_bairros']
        X = df[['populacao_estimada','renda_per_capita']].values.astype(float)
        X_norm = (X - X.mean(axis=0))/(X.std(axis=0)+1e-8)
        y = df['n_comercios'].values.astype(float)
        r = ajustar_poisson(X_norm, y)
        print(f"\n📊 Regressão de Poisson: n_comercios ~ população + renda")
        print(f"   β = {r['beta']}")
        print(f"   Dispersão = {r['dispersao']:.3f}")
        print(f"   AIC = {r['aic']:.2f}")
        sd = teste_sobredispersao(y, r['lambda_pred'])
        print(f"\n🔬 Teste de sobredispersão:")
        print(f"   Var/Média = {sd['razao_var_media']:.2f}")
        print(f"   Sobredisperso: {sd['sobredisperso']}")
        print(f"\n   Predições vs Real:")
        for i, (_, row) in enumerate(df.iterrows()):
            print(f"   {row['bairro']}: Real={int(y[i])}, Pred={r['lambda_pred'][i]:.0f}")
        return {'modelo_poisson':r,'sobredispersao':sd}
    print("\n✅ Módulo 14 concluído!")
    return {}

if __name__=='__main__':
    executar_modulo()
