"""
Módulo 22 - Análise de Componentes Principais (PCA)
=====================================================
Autor: Luiz Tiago Wilcke
PCA, scree plot, biplot, variância explicada.
"""
import numpy as np
import pandas as pd

def pca(X, n_componentes=None):
    """PCA via decomposição em autovalores: C = X'X/n, Cv=λv"""
    n, p = X.shape
    if n_componentes is None:
        n_componentes = min(n, p)
    # Centralizar
    media = X.mean(axis=0)
    X_cent = X - media
    # Matriz de covariância
    cov = X_cent.T @ X_cent / (n-1)
    # Autovalores e autovetores
    autovalores, autovetores = np.linalg.eigh(cov)
    # Ordenar decrescente
    idx = np.argsort(autovalores)[::-1]
    autovalores = autovalores[idx][:n_componentes]
    autovetores = autovetores[:, idx][:, :n_componentes]
    # Projeção
    scores = X_cent @ autovetores
    # Variância explicada
    var_total = np.sum(autovalores)
    var_explicada = autovalores / var_total * 100 if var_total > 0 else np.zeros(n_componentes)
    var_acumulada = np.cumsum(var_explicada)
    return {
        'scores': scores, 'autovetores': autovetores, 'autovalores': autovalores,
        'var_explicada': var_explicada, 'var_acumulada': var_acumulada,
        'media': media, 'n_componentes': n_componentes
    }

def cargas_fatoriais(autovetores, autovalores):
    """Cargas fatoriais: L = V·√Λ"""
    return autovetores * np.sqrt(autovalores)

def contribuicao_variaveis(autovetores, autovalores):
    """Contribuição de cada variável para cada CP."""
    cargas = cargas_fatoriais(autovetores, autovalores)
    contrib = cargas**2
    contrib = contrib / contrib.sum(axis=0) * 100
    return contrib

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 22 - PCA (COMPONENTES PRINCIPAIS)")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    if 'df_bairros' in dados_modulos:
        df = dados_modulos['df_bairros']
        variaveis = ['n_comercios','populacao_estimada','renda_per_capita','area_km2']
        X = df[variaveis].values.astype(float)
        X_norm = (X-X.mean(0))/(X.std(0)+1e-8)
        r = pca(X_norm)
        print(f"\n📊 Variância Explicada:")
        for i in range(min(4, r['n_componentes'])):
            print(f"   CP{i+1}: {r['var_explicada'][i]:.2f}% (acumulada: {r['var_acumulada'][i]:.2f}%)")
        cargas = cargas_fatoriais(r['autovetores'], r['autovalores'])
        print(f"\n📋 Cargas Fatoriais:")
        df_cargas = pd.DataFrame(cargas, index=variaveis,
                                columns=[f'CP{i+1}' for i in range(cargas.shape[1])])
        print(df_cargas.round(3).to_string())
        contrib = contribuicao_variaveis(r['autovetores'], r['autovalores'])
        print(f"\n📋 Contribuição (%) das variáveis:")
        df_contrib = pd.DataFrame(contrib, index=variaveis,
                                 columns=[f'CP{i+1}' for i in range(contrib.shape[1])])
        print(df_contrib.round(1).to_string())
        return {'pca':r,'cargas':cargas,'contribuicoes':contrib,
                'variaveis':variaveis,'df_bairros':df,'X_norm':X_norm}
    print("\n✅ Módulo 22 concluído!")
    return {}

if __name__=='__main__':
    executar_modulo()
