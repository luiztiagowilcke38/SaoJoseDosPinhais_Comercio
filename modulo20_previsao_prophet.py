"""
Módulo 20 - Previsão com Modelo de Crescimento Composto
=========================================================
Autor: Luiz Tiago Wilcke
Múltiplos modelos de previsão, comparação, projeções 2026-2032.
"""
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

def modelo_exponencial(t, a, r):
    """P(t) = a·e^{rt}"""
    return a*np.exp(r*t)

def modelo_logistico(t, K, r, t0):
    """P(t) = K/(1+e^{-r(t-t0)})"""
    return K/(1+np.exp(-r*(t-t0)))

def modelo_gompertz(t, K, a, b):
    """P(t) = K·e^{-a·e^{-bt}}"""
    return K*np.exp(-a*np.exp(-b*t))

def modelo_potencia(t, a, b):
    """P(t) = a·t^b"""
    return a*np.power(np.maximum(t,0.1), b)

def ajustar_modelos(anos, valores):
    """Ajusta e compara múltiplos modelos de crescimento."""
    t = anos - anos[0]
    modelos_resultado = {}
    # Exponencial
    try:
        popt, _ = curve_fit(modelo_exponencial, t, valores, p0=[valores[0],0.03], maxfev=5000)
        pred = modelo_exponencial(t, *popt)
        mse = np.mean((valores-pred)**2)
        r2 = 1-np.sum((valores-pred)**2)/np.sum((valores-np.mean(valores))**2)
        modelos_resultado['Exponencial'] = {'params':popt,'mse':mse,'r2':r2,'func':modelo_exponencial}
    except: pass
    # Logístico
    try:
        popt, _ = curve_fit(modelo_logistico, t, valores, p0=[500000,0.1,25], maxfev=5000)
        pred = modelo_logistico(t, *popt)
        mse = np.mean((valores-pred)**2)
        r2 = 1-np.sum((valores-pred)**2)/np.sum((valores-np.mean(valores))**2)
        modelos_resultado['Logístico'] = {'params':popt,'mse':mse,'r2':r2,'func':modelo_logistico}
    except: pass
    # Gompertz
    try:
        popt, _ = curve_fit(modelo_gompertz, t, valores, p0=[500000,5,0.05], maxfev=5000)
        pred = modelo_gompertz(t, *popt)
        mse = np.mean((valores-pred)**2)
        r2 = 1-np.sum((valores-pred)**2)/np.sum((valores-np.mean(valores))**2)
        modelos_resultado['Gompertz'] = {'params':popt,'mse':mse,'r2':r2,'func':modelo_gompertz}
    except: pass
    return modelos_resultado

def prever_todos_modelos(modelos, ano_base, anos_previsao):
    """Gera previsões de todos os modelos."""
    previsoes = {}
    for nome, info in modelos.items():
        t_prev = np.array(anos_previsao) - ano_base
        try:
            pred = info['func'](t_prev, *info['params'])
            previsoes[nome] = pred
        except:
            previsoes[nome] = np.full(len(anos_previsao), np.nan)
    return previsoes

def selecionar_melhor_modelo(modelos):
    """Seleciona modelo com melhor R²."""
    melhor = None
    melhor_r2 = -np.inf
    for nome, info in modelos.items():
        if info['r2'] > melhor_r2:
            melhor_r2 = info['r2']
            melhor = nome
    return melhor

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 20 - PREVISÃO COM MÚLTIPLOS MODELOS")
    print("="*70)
    if dados_modulos is None:
        from modulo01_dados_populacionais import executar_modulo as m1
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = {**m1(), **m2()}
    resultados = {}
    anos_prev = list(range(2026, 2033))
    # Modelos para população
    if 'df_anual' in dados_modulos:
        df = dados_modulos['df_anual']
        anos = df['ano'].values.astype(float)
        pop = df['populacao'].values.astype(float)
        modelos_pop = ajustar_modelos(anos, pop)
        print(f"\n📊 Comparação de Modelos (População):")
        for nome, info in modelos_pop.items():
            print(f"   {nome}: R²={info['r2']:.6f}, MSE={info['mse']:,.0f}")
        melhor = selecionar_melhor_modelo(modelos_pop)
        print(f"\n🏆 Melhor modelo: {melhor}")
        prev = prever_todos_modelos(modelos_pop, anos[0], anos_prev)
        print(f"\n🔮 Projeções populacionais 2026-2032:")
        for nome, vals in prev.items():
            print(f"\n   {nome}:")
            for a, v in zip(anos_prev, vals):
                print(f"      {a}: {int(v):,}")
        resultados['modelos_populacao'] = modelos_pop
        resultados['previsoes_populacao'] = prev
        resultados['melhor_modelo_pop'] = melhor
    # Modelos para comércio
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        anos_c = dc['ano'].values.astype(float)
        emp = dc['total_empresas'].values.astype(float)
        modelos_emp = ajustar_modelos(anos_c, emp)
        print(f"\n📊 Comparação de Modelos (Empresas):")
        for nome, info in modelos_emp.items():
            print(f"   {nome}: R²={info['r2']:.6f}")
        prev_emp = prever_todos_modelos(modelos_emp, anos_c[0], anos_prev)
        print(f"\n🔮 Projeções de empresas 2026-2032:")
        melhor_c = selecionar_melhor_modelo(modelos_emp)
        if melhor_c and melhor_c in prev_emp:
            for a, v in zip(anos_prev, prev_emp[melhor_c]):
                print(f"   {a}: {int(v):,}")
        resultados['modelos_empresas'] = modelos_emp
        resultados['previsoes_empresas'] = prev_emp
    print("\n✅ Módulo 20 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
