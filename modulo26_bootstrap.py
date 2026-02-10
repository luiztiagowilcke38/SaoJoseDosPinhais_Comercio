"""
Módulo 26 - Bootstrap e Reamostragem
=======================================
Autor: Luiz Tiago Wilcke
Bootstrap paramétrico/não-paramétrico, jackknife, permutação.
"""
import numpy as np
import pandas as pd
from scipy import stats

def bootstrap_nao_parametrico(dados, estatistica=np.mean, n_boot=10000, seed=42):
    """Bootstrap não-paramétrico: reamostrar com reposição."""
    np.random.seed(seed)
    n = len(dados)
    estimativas = []
    for _ in range(n_boot):
        amostra = np.random.choice(dados, size=n, replace=True)
        estimativas.append(estatistica(amostra))
    estimativas = np.array(estimativas)
    return {'estimativas':estimativas,'media':np.mean(estimativas),
            'erro_padrao':np.std(estimativas),
            'ic_percentil':(np.percentile(estimativas,2.5),np.percentile(estimativas,97.5)),
            'vies':np.mean(estimativas)-estatistica(dados)}

def bootstrap_parametrico(dados, distribuicao='normal', n_boot=10000, seed=42):
    """Bootstrap paramétrico: amostrar de distribuição ajustada."""
    np.random.seed(seed)
    n = len(dados)
    mu, sigma = np.mean(dados), np.std(dados)
    estimativas = []
    for _ in range(n_boot):
        if distribuicao == 'normal':
            amostra = np.random.normal(mu, sigma, n)
        else:
            amostra = np.random.choice(dados, size=n, replace=True)
        estimativas.append(np.mean(amostra))
    estimativas = np.array(estimativas)
    return {'estimativas':estimativas,'media':np.mean(estimativas),
            'erro_padrao':np.std(estimativas)}

def jackknife(dados, estatistica=np.mean):
    """Jackknife: leave-one-out para estimar viés e variância."""
    n = len(dados)
    theta_hat = estatistica(dados)
    theta_i = np.array([estatistica(np.delete(dados, i)) for i in range(n)])
    pseudo_valores = n*theta_hat - (n-1)*theta_i
    vies = (n-1)*(np.mean(theta_i)-theta_hat)
    variancia = (n-1)/n * np.sum((theta_i-np.mean(theta_i))**2)
    return {'theta_hat':theta_hat,'vies':vies,'variancia':variancia,
            'erro_padrao':np.sqrt(variancia),'pseudo_valores':pseudo_valores}

def teste_permutacao(grupo1, grupo2, n_perm=10000, seed=42):
    """Teste de permutação para diferença de médias."""
    np.random.seed(seed)
    diff_obs = np.mean(grupo1)-np.mean(grupo2)
    combinado = np.concatenate([grupo1, grupo2])
    n1 = len(grupo1)
    contagem = 0
    for _ in range(n_perm):
        np.random.shuffle(combinado)
        diff_perm = np.mean(combinado[:n1])-np.mean(combinado[n1:])
        if abs(diff_perm) >= abs(diff_obs):
            contagem += 1
    p_valor = contagem/n_perm
    return {'diff_observada':diff_obs,'p_valor':p_valor,
            'significativo':'Sim' if p_valor<0.05 else 'Não'}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 26 - BOOTSTRAP E REAMOSTRAGEM")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        dados_modulos = {**m2(), **m3()}
    resultados = {}
    if 'df_comercio' in dados_modulos:
        emp = dados_modulos['df_comercio']['total_empresas'].values.astype(float)
        # Bootstrap não-paramétrico
        bnp = bootstrap_nao_parametrico(emp)
        print(f"\n📊 Bootstrap Não-Paramétrico (Total Empresas, 10000 amostras):")
        print(f"   Média: {bnp['media']:,.0f} ± {bnp['erro_padrao']:,.0f}")
        print(f"   IC 95%: [{bnp['ic_percentil'][0]:,.0f}, {bnp['ic_percentil'][1]:,.0f}]")
        print(f"   Viés: {bnp['vies']:,.0f}")
        # Bootstrap mediana
        bnp_med = bootstrap_nao_parametrico(emp, estatistica=np.median)
        print(f"\n📊 Bootstrap Mediana:")
        print(f"   Mediana: {bnp_med['media']:,.0f} ± {bnp_med['erro_padrao']:,.0f}")
        # Jackknife
        jk = jackknife(emp)
        print(f"\n📊 Jackknife:")
        print(f"   θ̂ = {jk['theta_hat']:,.0f}, Viés = {jk['vies']:,.0f}")
        print(f"   SE = {jk['erro_padrao']:,.0f}")
        resultados['bootstrap_empresas'] = bnp
        resultados['jackknife_empresas'] = jk
    # Teste de permutação
    if 'df_evolucao_saude' in dados_modulos:
        ds = dados_modulos['df_evolucao_saude']
        med = ds['total_medicos'].values.astype(float)
        enf = ds['total_enfermeiros'].values.astype(float)
        tp = teste_permutacao(med, enf)
        print(f"\n📊 Teste de Permutação (Médicos vs Enfermeiros):")
        print(f"   Diff observada: {tp['diff_observada']:,.0f}")
        print(f"   p-valor: {tp['p_valor']:.4f}")
        print(f"   Significativo: {tp['significativo']}")
        resultados['teste_permutacao'] = tp
    print("\n✅ Módulo 26 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
