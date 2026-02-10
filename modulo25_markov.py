"""
Módulo 25 - Cadeias de Markov e MCMC
=======================================
Autor: Luiz Tiago Wilcke
Cadeias de Markov, Metropolis-Hastings, predição de estados comerciais.
"""
import numpy as np
import pandas as pd

def estimar_matriz_transicao(estados, n_estados=3):
    """Estima P[i,j] = P(X_{t+1}=j | X_t=i)"""
    contagem = np.zeros((n_estados, n_estados))
    for i in range(len(estados)-1):
        contagem[estados[i], estados[i+1]] += 1
    # Normalizar
    totais = contagem.sum(axis=1, keepdims=True)
    P = np.where(totais>0, contagem/totais, 1/n_estados)
    return P

def distribuicao_estacionaria(P):
    """Resolve πP = π, Σπ = 1"""
    n = P.shape[0]
    A = (P.T - np.eye(n))
    A[-1,:] = 1
    b = np.zeros(n)
    b[-1] = 1
    try:
        pi = np.linalg.solve(A, b)
    except:
        autovalores, autovetores = np.linalg.eig(P.T)
        idx = np.argmin(np.abs(autovalores - 1))
        pi = np.real(autovetores[:, idx])
        pi = pi / pi.sum()
    return pi

def prever_markov(P, estado_atual, n_passos):
    """Previsão de distribuição de estados futuros."""
    dist = np.zeros(P.shape[0])
    dist[estado_atual] = 1
    trajetoria = [dist.copy()]
    for _ in range(n_passos):
        dist = dist @ P
        trajetoria.append(dist.copy())
    return np.array(trajetoria)

def metropolis_hastings(log_posterior, x0, n_amostras=5000, sigma_proposta=1.0, seed=42):
    """MCMC Metropolis-Hastings para amostragem da posterior."""
    np.random.seed(seed)
    amostras = [x0]
    aceitos = 0
    x_atual = x0
    for _ in range(n_amostras):
        x_prop = x_atual + np.random.normal(0, sigma_proposta)
        log_alfa = log_posterior(x_prop) - log_posterior(x_atual)
        if np.log(np.random.uniform()) < log_alfa:
            x_atual = x_prop
            aceitos += 1
        amostras.append(x_atual)
    taxa_aceitacao = aceitos/n_amostras
    return np.array(amostras), taxa_aceitacao

def diagnostico_convergencia(amostras, n_burn=500):
    """Diagnósticos básicos de convergência MCMC."""
    amostras_pos = amostras[n_burn:]
    media = np.mean(amostras_pos)
    desvio = np.std(amostras_pos)
    # Effective sample size (simplificado)
    n = len(amostras_pos)
    acf1 = np.corrcoef(amostras_pos[:-1], amostras_pos[1:])[0,1]
    ess = n / (1 + 2*abs(acf1)) if abs(acf1)<1 else n
    return {'media':media,'desvio':desvio,'ess':ess,'n_pos_burn':n,
            'ic_95':(np.percentile(amostras_pos,2.5), np.percentile(amostras_pos,97.5))}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 25 - CADEIAS DE MARKOV E MCMC")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    resultados = {}
    # Cadeia de Markov para estados comerciais
    # Estados: 0=Baixo, 1=Médio, 2=Alto crescimento
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        taxas = dc['total_empresas'].pct_change().dropna().values*100
        estados = np.digitize(taxas, bins=[3, 8]) # <3% baixo, 3-8% médio, >8% alto
        nomes_estados = ['Baixo','Médio','Alto']
        P = estimar_matriz_transicao(estados, 3)
        print(f"\n📊 Matriz de Transição (crescimento comercial):")
        df_P = pd.DataFrame(P, index=nomes_estados, columns=nomes_estados)
        print(df_P.round(3).to_string())
        pi = distribuicao_estacionaria(P)
        print(f"\n📊 Distribuição Estacionária:")
        for n, p in zip(nomes_estados, pi):
            print(f"   P({n}) = {p:.4f}")
        # Previsão
        traj = prever_markov(P, estados[-1], 7)
        print(f"\n🔮 Previsão de estados 2026-2032:")
        for i, a in enumerate(range(2026,2033)):
            print(f"   {a}: Baixo={traj[i+1][0]:.3f}, Médio={traj[i+1][1]:.3f}, Alto={traj[i+1][2]:.3f}")
        resultados['matriz_transicao'] = P
        resultados['dist_estacionaria'] = pi
        resultados['previsao_estados'] = traj
    # MCMC para taxa de crescimento
    def log_post(mu):
        if 'df_comercio' in dados_modulos:
            taxas_l = dados_modulos['df_comercio']['total_empresas'].pct_change().dropna().values*100
            ll = -0.5*np.sum((taxas_l-mu)**2/25)
            lp = -0.5*(mu-5)**2/9
            return ll+lp
        return 0
    amostras, taxa_ac = metropolis_hastings(log_post, x0=5.0, n_amostras=5000)
    diag = diagnostico_convergencia(amostras)
    print(f"\n📊 MCMC Metropolis-Hastings:")
    print(f"   Taxa aceitação: {taxa_ac:.2%}")
    print(f"   Média posterior: {diag['media']:.3f}")
    print(f"   IC 95%: [{diag['ic_95'][0]:.3f}, {diag['ic_95'][1]:.3f}]")
    print(f"   ESS: {diag['ess']:.0f}")
    resultados['mcmc_amostras'] = amostras
    resultados['mcmc_diag'] = diag
    print("\n✅ Módulo 25 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
