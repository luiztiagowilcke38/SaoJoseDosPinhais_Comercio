# 📊 Modelo Estatístico Avançado — Comércio de São José dos Pinhais (PR)

**Autor:** Luiz Tiago Wilcke

Projeto com **32 módulos Python** para análise estatística avançada do comércio, crescimento populacional, saúde pública e infraestrutura industrial de São José dos Pinhais, município da Região Metropolitana de Curitiba (Paraná, Brasil).

---

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Dados Reais Utilizados](#dados-reais-utilizados)
- [Módulos](#módulos)
- [Métodos Estatísticos](#métodos-estatísticos)
- [Gráficos Gerados](#gráficos-gerados)
- [Como Executar](#como-executar)
- [Projeções 2026-2032](#projeções-2026-2032)
- [Estrutura do Projeto](#estrutura-do-projeto)

---

## 🏙️ Visão Geral

São José dos Pinhais é o segundo maior município da Região Metropolitana de Curitiba, com uma população de **329.628 habitantes** (Censo IBGE 2022) e um PIB per capita de **R$ 80.717,40** (2021). O município abriga grandes indústrias como **Renault**, **Audi** e **O Boticário**, além do **Aeroporto Internacional Afonso Pena**.

Este projeto aplica técnicas de estatística avançada para analisar:
- 📈 Crescimento populacional
- 🏪 Evolução do comércio e número de empresas
- 🏥 Infraestrutura de saúde (hospitais, UBS, UPA)
- 🏭 Setor industrial
- 🔮 Projeções econômicas 2026-2032

---

## 📊 Dados Reais Utilizados

| Indicador | Valor | Fonte |
|-----------|-------|-------|
| População (Censo 2022) | 329.628 | IBGE |
| Estimativa 2025 | 349.880 | IBGE |
| PIB per capita (2021) | R$ 80.717,40 | IBGE |
| IDHM (2010) | 0,758 | IBGE |
| Área territorial | 946,049 km² | IBGE |
| UBS | 30 unidades | DataSUS/CNES |
| Hospitais | 4 | CNES |
| UPAs | 3 | CNES |
| CAPS | 3 | CNES |
| Latitude/Longitude | -25.5302 / -49.2084 | IBGE |

**Fontes:** IBGE (Censos Demográficos, CEMPRE, Cidades@), DataSUS (CNES, SIH, SINASC), Receita Federal, Junta Comercial do Paraná.

---

## 📦 Módulos (32)

### Dados e Infraestrutura (01-05)
| Módulo | Descrição |
|--------|-----------|
| 01 | Dados populacionais históricos (1970-2025), interpolação cubic spline, pirâmide etária |
| 02 | Dados do comércio, setores econômicos, comércio por bairro, PIB setorial |
| 03 | Estabelecimentos de saúde (CNES), evolução, indicadores, morbidade |
| 04 | Coordenadas geográficas, bairros, pontos comerciais, zonas de crescimento |
| 05 | Indústrias (Renault, Audi, Boticário), evolução industrial, projeções 2026-2032 |

### Análises Estatísticas (06-10)
| Módulo | Descrição |
|--------|-----------|
| 06 | Estatísticas descritivas: média, mediana, desvio, assimetria, curtose |
| 07 | Correlação de Pearson, Spearman, Kendall, correlação parcial |
| 08 | Testes de hipóteses: t, χ², KS, Mann-Whitney, Shapiro-Wilk |
| 09 | Intervalos de confiança: Normal, Bootstrap, Wilson, Welch |
| 10 | ANOVA one-way, Tukey HSD, η² (eta-quadrado) |

### Modelos de Regressão (11-15)
| Módulo | Descrição |
|--------|-----------|
| 11 | Regressão linear simples e múltipla (OLS), diagnósticos, Durbin-Watson |
| 12 | Regressão polinomial graus 2-5, AIC/BIC, LOO cross-validation |
| 13 | Regressão logística (gradiente), curva ROC, AUC |
| 14 | Regressão de Poisson (MLE), teste de sobredispersão |
| 15 | Ridge, Lasso (coordinate descent), Elastic Net, k-fold CV |

### Séries Temporais (16-20)
| Módulo | Descrição |
|--------|-----------|
| 16 | Decomposição aditiva e multiplicativa de séries temporais |
| 17 | ARIMA: ACF, PACF, auto-seleção, Ljung-Box, previsões 2026-2032 |
| 18 | Suavização exponencial: SES, Holt Linear, Holt-Winters |
| 19 | Teste de Mann-Kendall, Sen's slope, periodograma |
| 20 | Comparação de modelos de crescimento (Exponencial, Logístico, Gompertz) |

### Análises Avançadas (21-26)
| Módulo | Descrição |
|--------|-----------|
| 21 | Clustering: K-Means, DBSCAN, hierárquico, silhueta, método do cotovelo |
| 22 | PCA: autovalores, cargas fatoriais, contribuição de variáveis |
| 23 | Análise Fatorial Exploratória: rotação Varimax, KMO, comunalidades |
| 24 | Inferência Bayesiana: Normal-Normal, Beta-Binomial, Poisson-Gamma |
| 25 | Cadeias de Markov, MCMC Metropolis-Hastings, distribuição estacionária |
| 26 | Bootstrap não-paramétrico, Jackknife, teste de permutação |

### Visualizações e Mapas (27-30)
| Módulo | Descrição |
|--------|-----------|
| 27 | Gerador de 22 gráficos estatísticos (matplotlib) |
| 28 | Mapa interativo real com Folium (comércios, saúde, indústrias, crescimento) |
| 29 | Desenho artístico esquemático da cidade |
| 30 | Dashboard HTML interativo com todos indicadores |

### Integração (31-32)
| Módulo | Descrição |
|--------|-----------|
| 31 | Gerador de relatório completo em texto |
| 32 | Módulo principal - orquestra execução de todos os módulos |

---

## 📐 Métodos Estatísticos

### Regressão Linear

$$\hat{y} = \beta_0 + \beta_1 x$$

$$\beta_1 = \frac{\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{n}(x_i - \bar{x})^2}$$

### Coeficiente de Determinação

$$R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{\sum(y_i - \hat{y}_i)^2}{\sum(y_i - \bar{y})^2}$$

### Modelo Logístico de Crescimento

$$P(t) = \frac{K}{1 + e^{-r(t - t_0)}}$$

### Teste de Mann-Kendall

$$S = \sum_{i=1}^{n-1} \sum_{j=i+1}^{n} \text{sgn}(x_j - x_i)$$

### Holt-Winters

$$L_t = \alpha(y_t - S_{t-m}) + (1-\alpha)(L_{t-1} + b_{t-1})$$

$$b_t = \beta(L_t - L_{t-1}) + (1-\beta)b_{t-1}$$

$$S_t = \gamma(y_t - L_t) + (1-\gamma)S_{t-m}$$

### Inferência Bayesiana (Normal Conjugada)

$$\mu_n = \frac{\mu_0/\sigma_0^2 + n\bar{x}/\sigma^2}{1/\sigma_0^2 + n/\sigma^2}$$

### K-Means

$$\min_C \sum_{k=1}^{K} \sum_{x_i \in C_k} \|x_i - \mu_k\|^2$$

### PCA

$$Cv = \lambda v, \quad C = \frac{1}{n-1}X^TX$$

### MCMC Metropolis-Hastings

$$\alpha = \min\left(1, \frac{p(\theta^*|y)}{p(\theta^{(t)}|y)}\right)$$

---

## 📊 Gráficos Gerados (22)

1. Crescimento populacional (1970-2032)
2. Taxa de crescimento anual (%)
3. Pirâmide etária estimada
4. Evolução do número de empresas
5. Composição setorial (pizza)
6. PIB per capita histórico + projeção
7. Evolução da saúde (UBS, hospitais, profissionais)
8. Heatmap de correlação
9. Regressão linear (população vs ano)
10. Regressão polinomial com projeções
11. Decomposição de série temporal
12. Previsão (Holt Linear + IC 95%)
13. Box plots por bairro
14. Dendrograma de clusters
15. PCA biplot
16. Mapa de calor geográfico
17. Violin plot de renda
18. Radar chart - top bairros
19. Previsão de comércio 2026-2032
20. Distribuição posterior bayesiana
21. PIB industrial + projeção
22. Morbidade hospitalar

---

## 🚀 Como Executar

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Executar todos os 32 módulos
python modulo32_principal.py

# 3. Ver resultados na pasta 'resultados/'
# - 22 gráficos PNG
# - Mapa interativo HTML
# - Dashboard HTML
# - Relatório TXT
# - Desenho da cidade PNG
```

---

## 🔮 Projeções 2026-2032

| Ano | População | PIB per Capita | Empresas | UBS | Médicos |
|-----|-----------|---------------|----------|-----|---------|
| 2026 | 355.000 | R$ 97.864 | 22.195 | 31 | 1.325 |
| 2027 | 360.500 | R$ 101.779 | 23.127 | 32 | 1.371 |
| 2028 | 366.100 | R$ 105.850 | 24.098 | 33 | 1.419 |
| 2029 | 371.800 | R$ 110.084 | 25.110 | 34 | 1.469 |
| 2030 | 377.600 | R$ 114.487 | 26.165 | 35 | 1.520 |
| 2031 | 383.500 | R$ 119.067 | 27.264 | 36 | 1.573 |
| 2032 | 389.500 | R$ 123.829 | 28.409 | 37 | 1.628 |

---

## 📁 Estrutura do Projeto

```
Modelo500/
├── modulo01_dados_populacionais.py
├── modulo02_dados_comercio.py
├── modulo03_dados_saude.py
├── modulo04_dados_geograficos.py
├── modulo05_dados_industrias.py
├── modulo06_estatisticas_descritivas.py
├── modulo07_correlacao.py
├── modulo08_testes_hipoteses.py
├── modulo09_intervalos_confianca.py
├── modulo10_anova.py
├── modulo11_regressao_linear.py
├── modulo12_regressao_polinomial.py
├── modulo13_regressao_logistica.py
├── modulo14_regressao_poisson.py
├── modulo15_regressao_regularizada.py
├── modulo16_decomposicao_temporal.py
├── modulo17_arima.py
├── modulo18_suavizacao_exponencial.py
├── modulo19_tendencia_sazonalidade.py
├── modulo20_previsao_prophet.py
├── modulo21_cluster.py
├── modulo22_pca.py
├── modulo23_analise_fatorial.py
├── modulo24_bayesiano.py
├── modulo25_markov.py
├── modulo26_bootstrap.py
├── modulo27_graficos.py
├── modulo28_mapa_real.py
├── modulo29_desenho_cidade.py
├── modulo30_dashboard.py
├── modulo31_relatorio.py
├── modulo32_principal.py
├── requirements.txt
├── README.md
└── resultados/
    ├── grafico01_crescimento_populacional.png
    ├── ... (22 gráficos)
    ├── mapa_sjp_comercial.html
    ├── desenho_cidade_sjp.png
    ├── dashboard.html
    └── relatorio_completo.txt
```

---

## 📝 Licença

Projeto acadêmico/educacional. Dados baseados em fontes públicas (IBGE, DataSUS, CNES).

**Autor:** Luiz Tiago Wilcke
