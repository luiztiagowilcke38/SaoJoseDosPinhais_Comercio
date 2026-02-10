"""
Módulo 13 - Regressão Logística
=================================
Autor: Luiz Tiago Wilcke
Classificação de bairros por nível comercial, curva ROC.
"""
import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize

def sigmoid(z):
    """Função sigmoide: σ(z) = 1/(1+e^{-z})"""
    return 1.0/(1.0+np.exp(-np.clip(z,-500,500)))

def custo_logistico(beta, X, y):
    """Função de custo: J = -1/n Σ[y·log(h)+(1-y)·log(1-h)]"""
    m = len(y)
    h = sigmoid(X @ beta)
    h = np.clip(h, 1e-10, 1-1e-10)
    return -np.mean(y*np.log(h)+(1-y)*np.log(1-h))

def gradiente_logistico(beta, X, y):
    """Gradiente: ∇J = 1/n X'(h-y)"""
    m = len(y)
    h = sigmoid(X @ beta)
    return (X.T @ (h-y))/m

def regressao_logistica(X, y, max_iter=1000):
    """Ajusta regressão logística via otimização."""
    n, p = X.shape
    X_aug = np.column_stack([np.ones(n), X])
    beta0 = np.zeros(p+1)
    resultado = minimize(custo_logistico, beta0, args=(X_aug, y),
                        jac=gradiente_logistico, method='L-BFGS-B',
                        options={'maxiter':max_iter})
    beta = resultado.x
    prob = sigmoid(X_aug @ beta)
    y_pred = (prob >= 0.5).astype(int)
    acuracia = np.mean(y_pred == y)
    return {'beta':beta,'probabilidades':prob,'y_pred':y_pred,
            'acuracia':acuracia,'custo_final':resultado.fun}

def curva_roc(y_real, probabilidades):
    """Calcula pontos da curva ROC e AUC."""
    limiares = np.linspace(0, 1, 100)
    tprs, fprs = [], []
    for lim in limiares:
        pred = (probabilidades >= lim).astype(int)
        tp = np.sum((pred==1)&(y_real==1))
        fp = np.sum((pred==1)&(y_real==0))
        fn = np.sum((pred==0)&(y_real==1))
        tn = np.sum((pred==0)&(y_real==0))
        tpr = tp/(tp+fn) if (tp+fn)>0 else 0
        fpr = fp/(fp+tn) if (fp+tn)>0 else 0
        tprs.append(tpr)
        fprs.append(fpr)
    # AUC (trapézio)
    fprs_s = np.array(fprs)
    tprs_s = np.array(tprs)
    idx = np.argsort(fprs_s)
    auc = np.trapz(tprs_s[idx], fprs_s[idx])
    return fprs, tprs, abs(auc)

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 13 - REGRESSÃO LOGÍSTICA")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    if 'df_bairros' in dados_modulos:
        df = dados_modulos['df_bairros'].copy()
        # Variável alvo: bairro com alta densidade comercial (>100 comercios/km²)
        mediana_dens = df['densidade_comercial'].median()
        df['alta_densidade'] = (df['densidade_comercial']>mediana_dens).astype(int)
        # Features: população, renda, área
        X = df[['populacao_estimada','renda_per_capita','area_km2']].values.astype(float)
        # Normalizar
        X_norm = (X - X.mean(axis=0))/(X.std(axis=0)+1e-8)
        y = df['alta_densidade'].values.astype(float)
        r = regressao_logistica(X_norm, y)
        print(f"\n📊 Regressão Logística - Alta Densidade Comercial")
        print(f"   Coeficientes: {r['beta']}")
        print(f"   Acurácia: {r['acuracia']:.2%}")
        fprs, tprs, auc = curva_roc(y, r['probabilidades'])
        print(f"   AUC = {auc:.4f}")
        print(f"\n   Previsões por bairro:")
        for i, row in df.iterrows():
            prob = r['probabilidades'][i]
            print(f"   {row['bairro']}: {prob:.3f} ({'Alta' if prob>0.5 else 'Baixa'})")
        return {'modelo':r,'auc':auc,'fprs':fprs,'tprs':tprs,'df_bairros':df}
    print("\n✅ Módulo 13 concluído!")
    return {}

if __name__=='__main__':
    executar_modulo()
