"""
Módulo 23 - Análise Fatorial Exploratória
============================================
Autor: Luiz Tiago Wilcke
Análise fatorial, rotação varimax, cargas fatoriais, comunalidades.
"""
import numpy as np
import pandas as pd

def analise_fatorial(X, n_fatores=2, max_iter=100):
    """AF via método dos componentes principais."""
    n, p = X.shape
    X_cent = X - X.mean(0)
    cov = X_cent.T @ X_cent / (n-1)
    autovalores, autovetores = np.linalg.eigh(cov)
    idx = np.argsort(autovalores)[::-1]
    autovalores = autovalores[idx][:n_fatores]
    autovetores = autovetores[:,idx][:,:n_fatores]
    cargas = autovetores * np.sqrt(np.maximum(autovalores, 0))
    comunalidades = np.sum(cargas**2, axis=1)
    especificidades = 1 - comunalidades
    return {'cargas':cargas,'comunalidades':comunalidades,
            'especificidades':especificidades,'autovalores':autovalores}

def rotacao_varimax(cargas, max_iter=100, tol=1e-6):
    """Rotação Varimax: maximiza Σ[Σ(l²ij/hi²)² - (Σl²ij/hi²)²/p]"""
    n, k = cargas.shape
    R = np.eye(k)
    L = cargas.copy()
    for _ in range(max_iter):
        L_rot = L @ R
        # Normalizar
        h = np.sqrt(np.sum(L_rot**2, axis=1, keepdims=True))
        h = np.maximum(h, 1e-8)
        L_norm = L_rot / h
        # SVD para encontrar melhor rotação
        u = L_norm**3 - L_norm * np.mean(L_norm**2, axis=0)
        U, S, Vt = np.linalg.svd(L.T @ u)
        R_novo = U @ Vt
        if np.max(np.abs(R_novo - R)) < tol:
            break
        R = R_novo
    cargas_rotadas = L @ R
    return cargas_rotadas

def teste_kmo(X):
    """KMO (Kaiser-Meyer-Olkin): adequação da amostra para AF."""
    n, p = X.shape
    corr = np.corrcoef(X.T)
    try:
        corr_inv = np.linalg.inv(corr)
    except:
        return 0.5
    # Correlações parciais
    D = np.diag(1/np.sqrt(np.diag(corr_inv)))
    parciais = -(D @ corr_inv @ D)
    np.fill_diagonal(parciais, 0)
    r2 = np.sum(corr**2) - p
    q2 = np.sum(parciais**2)
    kmo = r2 / (r2 + q2) if (r2+q2) > 0 else 0
    return kmo

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 23 - ANÁLISE FATORIAL EXPLORATÓRIA")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    if 'df_bairros' in dados_modulos:
        df = dados_modulos['df_bairros']
        variaveis = ['n_comercios','populacao_estimada','renda_per_capita','area_km2']
        X = df[variaveis].values.astype(float)
        X_norm = (X-X.mean(0))/(X.std(0)+1e-8)
        # KMO
        kmo = teste_kmo(X_norm)
        print(f"\n📊 KMO = {kmo:.4f} ({'Adequado' if kmo>0.5 else 'Inadequado'})")
        # Análise Fatorial
        r = analise_fatorial(X_norm, n_fatores=2)
        print(f"\n📋 Cargas Fatoriais (sem rotação):")
        df_c = pd.DataFrame(r['cargas'], index=variaveis, columns=['F1','F2'])
        print(df_c.round(3).to_string())
        # Varimax
        cargas_rot = rotacao_varimax(r['cargas'])
        print(f"\n📋 Cargas Fatoriais (Varimax):")
        df_cr = pd.DataFrame(cargas_rot, index=variaveis, columns=['F1','F2'])
        print(df_cr.round(3).to_string())
        print(f"\n📋 Comunalidades:")
        for v, c in zip(variaveis, r['comunalidades']):
            print(f"   {v}: {c:.4f}")
        return {'cargas':r['cargas'],'cargas_varimax':cargas_rot,
                'comunalidades':r['comunalidades'],'kmo':kmo}
    print("\n✅ Módulo 23 concluído!")
    return {}

if __name__=='__main__':
    executar_modulo()
