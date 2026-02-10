"""
Módulo 24 - Modelos Bayesianos
================================
Autor: Luiz Tiago Wilcke
Inferência bayesiana, priors, posteriors, intervalos de credibilidade.
"""
import numpy as np
import pandas as pd
from scipy import stats

def posterior_normal_conhecida(dados, mu_prior, sigma_prior, sigma_dados):
    """
    Prior: μ ~ N(μ₀, σ₀²)
    Likelihood: x|μ ~ N(μ, σ²)
    Posterior: μ|x ~ N(μ_n, σ_n²)
    μ_n = (μ₀/σ₀² + n·x̄/σ²) / (1/σ₀² + n/σ²)
    """
    n = len(dados)
    x_barra = np.mean(dados)
    precisao_prior = 1/sigma_prior**2
    precisao_dados = n/sigma_dados**2
    precisao_post = precisao_prior + precisao_dados
    mu_post = (mu_prior*precisao_prior + x_barra*precisao_dados)/precisao_post
    sigma_post = np.sqrt(1/precisao_post)
    return {'mu_posterior':mu_post,'sigma_posterior':sigma_post,
            'ic_95':(mu_post-1.96*sigma_post, mu_post+1.96*sigma_post)}

def posterior_beta_binomial(sucessos, tentativas, a_prior=1, b_prior=1):
    """
    Prior: p ~ Beta(a, b)
    Likelihood: x|p ~ Binomial(n, p)
    Posterior: p|x ~ Beta(a+k, b+n-k)
    """
    a_post = a_prior + sucessos
    b_post = b_prior + tentativas - sucessos
    media_post = a_post / (a_post + b_post)
    var_post = (a_post*b_post)/((a_post+b_post)**2*(a_post+b_post+1))
    ic = stats.beta.ppf([0.025, 0.975], a_post, b_post)
    return {'a_posterior':a_post,'b_posterior':b_post,
            'media_posterior':media_post,'variancia':var_post,
            'ic_95':tuple(ic)}

def posterior_poisson_gamma(dados, alfa_prior=1, beta_prior=1):
    """
    Prior: λ ~ Gamma(α, β)
    Likelihood: x|λ ~ Poisson(λ)
    Posterior: λ|x ~ Gamma(α+Σxᵢ, β+n)
    """
    n = len(dados)
    soma = np.sum(dados)
    alfa_post = alfa_prior + soma
    beta_post = beta_prior + n
    media_post = alfa_post / beta_post
    var_post = alfa_post / beta_post**2
    ic = stats.gamma.ppf([0.025, 0.975], alfa_post, scale=1/beta_post)
    return {'alfa_posterior':alfa_post,'beta_posterior':beta_post,
            'media_posterior':media_post,'variancia':var_post,'ic_95':tuple(ic)}

def fator_bayes(ll_m1, ll_m2, n_params_m1, n_params_m2, n):
    """Fator de Bayes via BIC: BF ≈ exp(-ΔBIC/2)"""
    bic1 = -2*ll_m1 + n_params_m1*np.log(n)
    bic2 = -2*ll_m2 + n_params_m2*np.log(n)
    bf = np.exp(-(bic1-bic2)/2)
    return {'bic_m1':bic1,'bic_m2':bic2,'fator_bayes':bf,
            'favorece':'Modelo 1' if bf>1 else 'Modelo 2'}

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 24 - MODELOS BAYESIANOS")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        from modulo03_dados_saude import executar_modulo as m3
        dados_modulos = {**m2(), **m3()}
    resultados = {}
    # Normal-Normal: taxa de crescimento
    if 'df_comercio' in dados_modulos:
        dc = dados_modulos['df_comercio']
        taxas = dc['total_empresas'].pct_change().dropna().values*100
        r = posterior_normal_conhecida(taxas, mu_prior=5.0, sigma_prior=3.0, sigma_dados=np.std(taxas))
        print(f"\n📊 Bayesiano Normal - Taxa crescimento empresas:")
        print(f"   Prior: N(5.0, 3.0²)")
        print(f"   Posterior: N({r['mu_posterior']:.3f}, {r['sigma_posterior']:.3f}²)")
        print(f"   IC 95% credibilidade: [{r['ic_95'][0]:.3f}, {r['ic_95'][1]:.3f}]")
        resultados['bayes_crescimento'] = r
    # Beta-Binomial: cobertura ESF
    r2 = posterior_beta_binomial(78, 100, a_prior=2, b_prior=2)
    print(f"\n📊 Bayesiano Beta-Binomial - Cobertura ESF:")
    print(f"   Prior: Beta(2, 2)")
    print(f"   Posterior: Beta({r2['a_posterior']}, {r2['b_posterior']})")
    print(f"   Média posterior: {r2['media_posterior']:.4f}")
    print(f"   IC 95%: [{r2['ic_95'][0]:.4f}, {r2['ic_95'][1]:.4f}]")
    resultados['bayes_cobertura'] = r2
    # Poisson-Gamma: contagem de UBS
    if 'df_evolucao_saude' in dados_modulos:
        ubs = dados_modulos['df_evolucao_saude']['n_ubs'].values
        r3 = posterior_poisson_gamma(ubs, alfa_prior=1, beta_prior=0.1)
        print(f"\n📊 Bayesiano Poisson-Gamma - Contagem UBS:")
        print(f"   Média posterior: {r3['media_posterior']:.2f}")
        print(f"   IC 95%: [{r3['ic_95'][0]:.2f}, {r3['ic_95'][1]:.2f}]")
        resultados['bayes_ubs'] = r3
    print("\n✅ Módulo 24 concluído!")
    return resultados

if __name__=='__main__':
    executar_modulo()
