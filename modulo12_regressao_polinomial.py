"""
Módulo 12 - Regressão Polinomial
==================================
Autor: Luiz Tiago Wilcke
Regressão polinomial graus 2-5, AIC/BIC, validação cruzada.
"""
import numpy as np
import pandas as pd
from scipy import stats

def regressao_polinomial(x, y, grau=2):
    """y = β₀ + β₁x + β₂x² + ... + βₖxᵏ"""
    coefs = np.polyfit(x, y, grau)
    poly = np.poly1d(coefs)
    y_pred = poly(x)
    residuos = y - y_pred
    n = len(y)
    p = grau + 1
    sse = np.sum(residuos**2)
    sst = np.sum((y-np.mean(y))**2)
    r2 = 1 - sse/sst
    r2_aj = 1-(1-r2)*(n-1)/(n-p) if n>p else r2
    mse = sse/(n-p) if n>p else sse
    aic = n*np.log(sse/n)+2*p
    bic = n*np.log(sse/n)+p*np.log(n)
    return {'grau':grau,'coeficientes':coefs,'polinomio':poly,
            'r2':r2,'r2_ajustado':r2_aj,'mse':mse,'aic':aic,'bic':bic,
            'residuos':residuos,'y_pred':y_pred}

def selecao_modelo(x, y, grau_max=5):
    """Seleciona melhor grau via AIC/BIC."""
    resultados = []
    for g in range(1, grau_max+1):
        r = regressao_polinomial(x, y, g)
        resultados.append({'grau':g,'r2':r['r2'],'r2_ajustado':r['r2_ajustado'],
                          'aic':r['aic'],'bic':r['bic'],'mse':r['mse']})
    df = pd.DataFrame(resultados)
    melhor_aic = df.loc[df['aic'].idxmin()]
    melhor_bic = df.loc[df['bic'].idxmin()]
    return df, int(melhor_aic['grau']), int(melhor_bic['grau'])

def validacao_cruzada_loo(x, y, grau):
    """Leave-one-out cross-validation."""
    n = len(x)
    erros = []
    for i in range(n):
        x_treino = np.delete(x, i)
        y_treino = np.delete(y, i)
        coefs = np.polyfit(x_treino, y_treino, grau)
        poly = np.poly1d(coefs)
        erro = (y[i] - poly(x[i]))**2
        erros.append(erro)
    return np.mean(erros), np.std(erros)

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 12 - REGRESSÃO POLINOMIAL")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        dados_modulos = m1()
    resultados = {}
    if 'df_anual' in dados_modulos:
        df = dados_modulos['df_anual']
        x = df['ano'].values.astype(float)
        y = df['populacao'].values.astype(float)
        df_sel, melhor_aic, melhor_bic = selecao_modelo(x, y)
        print(f"\n📊 Seleção de Modelo Polinomial (População ~ Ano):")
        print(df_sel.to_string(index=False))
        print(f"\n   Melhor por AIC: grau {melhor_aic}")
        print(f"   Melhor por BIC: grau {melhor_bic}")
        # Melhor modelo
        r = regressao_polinomial(x, y, melhor_bic)
        print(f"\n📈 Melhor Modelo (grau {melhor_bic}):")
        print(f"   R² = {r['r2']:.6f}")
        print(f"   Coeficientes: {r['coeficientes']}")
        # LOO-CV
        mse_cv, std_cv = validacao_cruzada_loo(x, y, melhor_bic)
        print(f"   LOO-CV MSE: {mse_cv:,.0f} (±{std_cv:,.0f})")
        resultados['selecao_modelo'] = df_sel
        resultados['melhor_modelo'] = r
        resultados['cv_mse'] = mse_cv
    print("\n✅ Módulo 12 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
