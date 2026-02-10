"""
Módulo 15 - Regressão Regularizada (Ridge, Lasso, Elastic Net)
================================================================
Autor: Luiz Tiago Wilcke
Seleção de variáveis, validação cruzada k-fold.
"""
import numpy as np
import pandas as pd

def regressao_ridge(X, y, alfa=1.0):
    """β_ridge = (X'X + αI)⁻¹X'y"""
    n, p = X.shape
    X_aug = np.column_stack([np.ones(n), X])
    I = np.eye(p+1)
    I[0,0] = 0  # não regularizar intercepto
    beta = np.linalg.solve(X_aug.T@X_aug + alfa*I, X_aug.T@y)
    y_pred = X_aug @ beta
    sse = np.sum((y-y_pred)**2)
    sst = np.sum((y-np.mean(y))**2)
    r2 = 1 - sse/sst
    return {'beta':beta,'y_pred':y_pred,'r2':r2,'alfa':alfa}

def coordenada_descendente_lasso(X, y, alfa=1.0, max_iter=1000, tol=1e-6):
    """Lasso via coordinate descent: min 1/2n||y-Xβ||² + α||β||₁"""
    n, p = X.shape
    X_aug = np.column_stack([np.ones(n), X])
    beta = np.zeros(p+1)
    for iteracao in range(max_iter):
        beta_old = beta.copy()
        for j in range(p+1):
            r = y - X_aug@beta + X_aug[:,j]*beta[j]
            rho = X_aug[:,j].T @ r / n
            if j == 0:
                beta[j] = rho
            else:
                xj_norm = np.sum(X_aug[:,j]**2)/n
                if rho > alfa:
                    beta[j] = (rho - alfa)/xj_norm
                elif rho < -alfa:
                    beta[j] = (rho + alfa)/xj_norm
                else:
                    beta[j] = 0
        if np.max(np.abs(beta-beta_old)) < tol:
            break
    y_pred = X_aug @ beta
    sse = np.sum((y-y_pred)**2)
    sst = np.sum((y-np.mean(y))**2)
    r2 = 1 - sse/sst
    n_nao_zero = np.sum(np.abs(beta[1:])>1e-8)
    return {'beta':beta,'y_pred':y_pred,'r2':r2,'alfa':alfa,
            'vars_selecionadas':n_nao_zero,'iteracoes':iteracao+1}

def elastic_net(X, y, alfa=1.0, l1_ratio=0.5, max_iter=1000):
    """Elastic Net: min 1/2n||y-Xβ||² + α·ρ||β||₁ + α(1-ρ)/2||β||²₂"""
    n, p = X.shape
    X_aug = np.column_stack([np.ones(n), X])
    beta = np.zeros(p+1)
    for _ in range(max_iter):
        beta_old = beta.copy()
        for j in range(p+1):
            r = y - X_aug@beta + X_aug[:,j]*beta[j]
            rho = X_aug[:,j].T @ r / n
            if j == 0:
                beta[j] = rho
            else:
                xj_norm = np.sum(X_aug[:,j]**2)/n
                lim = alfa*l1_ratio
                denom = xj_norm + alfa*(1-l1_ratio)
                if rho > lim:
                    beta[j] = (rho-lim)/denom
                elif rho < -lim:
                    beta[j] = (rho+lim)/denom
                else:
                    beta[j] = 0
        if np.max(np.abs(beta-beta_old)) < 1e-6:
            break
    y_pred = X_aug @ beta
    r2 = 1 - np.sum((y-y_pred)**2)/np.sum((y-np.mean(y))**2)
    return {'beta':beta,'r2':r2,'alfa':alfa,'l1_ratio':l1_ratio}

def validacao_cruzada_kfold(X, y, metodo, k=5, **kwargs):
    """K-fold cross-validation."""
    n = len(y)
    indices = np.arange(n)
    np.random.seed(42)
    np.random.shuffle(indices)
    tam_fold = n//k
    erros = []
    for i in range(k):
        idx_teste = indices[i*tam_fold:(i+1)*tam_fold]
        idx_treino = np.setdiff1d(indices, idx_teste)
        if len(idx_treino)<2 or len(idx_teste)<1:
            continue
        r = metodo(X[idx_treino], y[idx_treino], **kwargs)
        X_t_aug = np.column_stack([np.ones(len(idx_teste)), X[idx_teste]])
        y_pred = X_t_aug @ r['beta']
        mse = np.mean((y[idx_teste]-y_pred)**2)
        erros.append(mse)
    return np.mean(erros) if erros else np.nan

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 15 - REGRESSÃO REGULARIZADA")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    if 'df_bairros' in dados_modulos:
        df = dados_modulos['df_bairros']
        X = df[['populacao_estimada','renda_per_capita','area_km2']].values.astype(float)
        X_norm = (X-X.mean(0))/(X.std(0)+1e-8)
        y = df['n_comercios'].values.astype(float)
        y_norm = (y-y.mean())/(y.std()+1e-8)
        # Ridge
        r_ridge = regressao_ridge(X_norm, y_norm, alfa=0.1)
        print(f"\n📊 Ridge (α=0.1): R²={r_ridge['r2']:.4f}")
        print(f"   β = {r_ridge['beta']}")
        # Lasso
        r_lasso = coordenada_descendente_lasso(X_norm, y_norm, alfa=0.01)
        print(f"\n📊 Lasso (α=0.01): R²={r_lasso['r2']:.4f}")
        print(f"   β = {r_lasso['beta']}")
        print(f"   Variáveis selecionadas: {r_lasso['vars_selecionadas']}/{X.shape[1]}")
        # Elastic Net
        r_en = elastic_net(X_norm, y_norm, alfa=0.05, l1_ratio=0.5)
        print(f"\n📊 Elastic Net: R²={r_en['r2']:.4f}")
        # CV
        mse_cv = validacao_cruzada_kfold(X_norm, y_norm, regressao_ridge, k=4, alfa=0.1)
        print(f"\n📋 CV 4-fold Ridge MSE: {mse_cv:.4f}")
        return {'ridge':r_ridge,'lasso':r_lasso,'elastic_net':r_en,'cv_mse':mse_cv}
    print("\n✅ Módulo 15 concluído!")
    return {}

if __name__=='__main__':
    executar_modulo()
