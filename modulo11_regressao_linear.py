"""
Módulo 11 - Regressão Linear Simples e Múltipla
=================================================
Autor: Luiz Tiago Wilcke
OLS, R², análise de resíduos, diagnósticos.
"""
import numpy as np
import pandas as pd
from scipy import stats

def regressao_linear_simples(x, y):
    """
    y = β₀ + β₁x + ε
    β₁ = Σ(xi-x̄)(yi-ȳ) / Σ(xi-x̄)²
    β₀ = ȳ - β₁x̄
    """
    n = len(x)
    x_media = np.mean(x)
    y_media = np.mean(y)
    sxy = np.sum((x-x_media)*(y-y_media))
    sxx = np.sum((x-x_media)**2)
    beta1 = sxy/sxx
    beta0 = y_media - beta1*x_media
    y_pred = beta0 + beta1*x
    residuos = y - y_pred
    sse = np.sum(residuos**2)
    sst = np.sum((y-y_media)**2)
    r2 = 1 - sse/sst
    r2_ajustado = 1 - (1-r2)*(n-1)/(n-2)
    mse = sse/(n-2)
    se_beta1 = np.sqrt(mse/sxx)
    se_beta0 = np.sqrt(mse*(1/n + x_media**2/sxx))
    t_beta1 = beta1/se_beta1
    p_beta1 = 2*(1-stats.t.cdf(abs(t_beta1), n-2))
    f_stat = (sst-sse)/mse
    p_f = 1-stats.f.cdf(f_stat, 1, n-2)
    return {'beta0':beta0,'beta1':beta1,'r2':r2,'r2_ajustado':r2_ajustado,
            'se_beta0':se_beta0,'se_beta1':se_beta1,'t_beta1':t_beta1,
            'p_beta1':p_beta1,'f_stat':f_stat,'p_f':p_f,
            'residuos':residuos,'y_pred':y_pred,'mse':mse}

def regressao_multipla(X, y):
    """
    y = Xβ + ε
    β = (X'X)⁻¹X'y
    """
    n, p = X.shape
    X_aug = np.column_stack([np.ones(n), X])
    try:
        beta = np.linalg.lstsq(X_aug, y, rcond=None)[0]
    except:
        beta = np.linalg.pinv(X_aug.T @ X_aug) @ X_aug.T @ y
    y_pred = X_aug @ beta
    residuos = y - y_pred
    sse = np.sum(residuos**2)
    sst = np.sum((y-np.mean(y))**2)
    r2 = 1 - sse/sst
    r2_ajustado = 1 - (1-r2)*(n-1)/(n-p-1) if n>p+1 else r2
    mse = sse/(n-p-1) if n>p+1 else sse
    # Erros padrão dos coeficientes
    try:
        var_beta = mse * np.linalg.inv(X_aug.T @ X_aug)
        se_beta = np.sqrt(np.diag(var_beta))
    except:
        se_beta = np.full(len(beta), np.nan)
    return {'beta':beta,'r2':r2,'r2_ajustado':r2_ajustado,
            'residuos':residuos,'y_pred':y_pred,'mse':mse,'se_beta':se_beta}

def diagnosticos_residuos(residuos):
    """Análise diagnóstica dos resíduos."""
    stat_sw, p_sw = stats.shapiro(residuos) if len(residuos)<=5000 else (np.nan,np.nan)
    # Durbin-Watson
    dif = np.diff(residuos)
    dw = np.sum(dif**2)/np.sum(residuos**2) if np.sum(residuos**2)>0 else np.nan
    return {'normalidade_shapiro_p':p_sw,'durbin_watson':dw,
            'media_residuos':np.mean(residuos),'desvio_residuos':np.std(residuos)}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 11 - REGRESSÃO LINEAR")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = {**m1(), **m2()}
    resultados = {}
    # Regressão simples: ano vs população
    if 'df_anual' in dados_modulos:
        df = dados_modulos['df_anual']
        x = df['ano'].values.astype(float)
        y = df['populacao'].values.astype(float)
        r = regressao_linear_simples(x, y)
        print(f"\n📈 Regressão: População ~ Ano")
        print(f"   y = {r['beta0']:.2f} + {r['beta1']:.2f}x")
        print(f"   R² = {r['r2']:.4f}, R² ajustado = {r['r2_ajustado']:.4f}")
        print(f"   F = {r['f_stat']:.2f}, p = {r['p_f']:.6f}")
        diag = diagnosticos_residuos(r['residuos'])
        print(f"   Durbin-Watson = {diag['durbin_watson']:.3f}")
        resultados['reg_pop_ano'] = r
    # Regressão múltipla: empresas ~ ano + salário
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        X = dc[['ano','salario_medio']].values.astype(float)
        y = dc['total_empresas'].values.astype(float)
        rm = regressao_multipla(X, y)
        print(f"\n📈 Regressão Múltipla: Empresas ~ Ano + Salário")
        print(f"   β = {rm['beta']}")
        print(f"   R² = {rm['r2']:.4f}, R² ajustado = {rm['r2_ajustado']:.4f}")
        resultados['reg_multipla_empresas'] = rm
    print("\n✅ Módulo 11 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
