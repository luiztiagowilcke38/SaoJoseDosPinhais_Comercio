"""
Módulo 01 - Dados Populacionais Históricos de São José dos Pinhais (PR)
========================================================================
Autor: Luiz Tiago Wilcke

Dados reais do IBGE (Censos Demográficos) com interpolação e projeções.
Variáveis em português.
"""

import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline


def carregar_populacao_censos():
    """
    Carrega os dados populacionais reais dos censos do IBGE
    para São José dos Pinhais (PR).
    
    Fontes:
    - IBGE Censos Demográficos 1970, 1980, 1991, 2000, 2010, 2022
    - Estimativas IBGE 2025
    """
    dados_censos = {
        'ano': [1970, 1980, 1991, 2000, 2010, 2022, 2025],
        'populacao': [34_254, 70_634, 127_455, 204_316, 264_210, 329_628, 349_880],
        'fonte': [
            'Censo IBGE 1970',
            'Censo IBGE 1980',
            'Censo IBGE 1991',
            'Censo IBGE 2000',
            'Censo IBGE 2010',
            'Censo IBGE 2022',
            'Estimativa IBGE 2025'
        ]
    }
    
    df_censos = pd.DataFrame(dados_censos)
    return df_censos


def interpolar_populacao_anual(df_censos):
    """
    Interpola a população para cada ano usando Cubic Spline.
    
    Método: Spline cúbica natural
    f(x) = a_i + b_i(x - x_i) + c_i(x - x_i)² + d_i(x - x_i)³
    """
    anos_censo = df_censos['ano'].values
    populacao_censo = df_censos['populacao'].values
    
    # Spline cúbica para interpolação suave
    spline = CubicSpline(anos_censo, populacao_censo, bc_type='natural')
    
    anos_completos = np.arange(1970, 2026)
    populacao_interpolada = spline(anos_completos)
    populacao_interpolada = np.maximum(populacao_interpolada, 0).astype(int)
    
    df_anual = pd.DataFrame({
        'ano': anos_completos,
        'populacao': populacao_interpolada,
        'eh_censo': [a in anos_censo for a in anos_completos]
    })
    
    return df_anual


def calcular_taxas_crescimento(df_anual):
    """
    Calcula taxas de crescimento anual e acumulada.
    
    Taxa anual: r_t = (P_t - P_{t-1}) / P_{t-1} × 100
    Taxa geométrica: r_g = (P_n/P_0)^{1/n} - 1
    """
    df_anual = df_anual.copy()
    
    # Taxa de crescimento anual (%)
    df_anual['taxa_crescimento_anual'] = (
        df_anual['populacao'].pct_change() * 100
    )
    
    # Taxa de crescimento acumulado desde 1970
    pop_base = df_anual['populacao'].iloc[0]
    df_anual['crescimento_acumulado'] = (
        (df_anual['populacao'] / pop_base - 1) * 100
    )
    
    # Crescimento absoluto anual
    df_anual['crescimento_absoluto'] = df_anual['populacao'].diff()
    
    return df_anual


def projetar_populacao(df_anual, anos_projecao=10):
    """
    Projeta a população futura usando modelo logístico.
    
    Modelo logístico: P(t) = K / (1 + e^{-r(t - t_0)})
    
    K = capacidade de suporte estimada
    r = taxa intrínseca de crescimento
    t_0 = ponto de inflexão
    """
    from scipy.optimize import curve_fit
    
    def modelo_logistico(t, capacidade, taxa, inflexao):
        return capacidade / (1 + np.exp(-taxa * (t - inflexao)))
    
    anos = df_anual['ano'].values.astype(float)
    populacao = df_anual['populacao'].values.astype(float)
    
    # Estimativas iniciais dos parâmetros
    p0 = [600_000, 0.05, 2000]
    
    try:
        parametros, covariancia = curve_fit(
            modelo_logistico, anos, populacao,
            p0=p0, maxfev=10000
        )
        capacidade_estimada = parametros[0]
        taxa_estimada = parametros[1]
        inflexao_estimada = parametros[2]
    except Exception:
        capacidade_estimada = 500_000
        taxa_estimada = 0.05
        inflexao_estimada = 2005
        parametros = [capacidade_estimada, taxa_estimada, inflexao_estimada]
    
    # Projeção
    ultimo_ano = int(df_anual['ano'].max())
    anos_futuros = np.arange(ultimo_ano + 1, ultimo_ano + anos_projecao + 1)
    populacao_projetada = modelo_logistico(anos_futuros, *parametros).astype(int)
    
    df_projecao = pd.DataFrame({
        'ano': anos_futuros,
        'populacao_projetada': populacao_projetada,
        'modelo': 'Logístico'
    })
    
    parametros_modelo = {
        'capacidade_suporte': capacidade_estimada,
        'taxa_intrinseca': taxa_estimada,
        'ponto_inflexao': inflexao_estimada
    }
    
    return df_projecao, parametros_modelo


def estimar_piramide_etaria():
    """
    Estima a pirâmide etária de São José dos Pinhais
    baseada em proporções típicas do Paraná (IBGE 2022).
    """
    faixas_etarias = [
        '0-4', '5-9', '10-14', '15-19', '20-24', '25-29',
        '30-34', '35-39', '40-44', '45-49', '50-54', '55-59',
        '60-64', '65-69', '70-74', '75-79', '80+'
    ]
    
    # Proporções estimadas baseadas em dados do Paraná (IBGE 2022)
    proporcao_masculino = [
        0.033, 0.035, 0.038, 0.040, 0.042, 0.043,
        0.044, 0.042, 0.039, 0.036, 0.033, 0.029,
        0.024, 0.019, 0.014, 0.009, 0.007
    ]
    
    proporcao_feminino = [
        0.031, 0.033, 0.036, 0.038, 0.041, 0.043,
        0.044, 0.043, 0.040, 0.037, 0.034, 0.031,
        0.026, 0.021, 0.016, 0.012, 0.010
    ]
    
    populacao_total = 329_628
    
    df_piramide = pd.DataFrame({
        'faixa_etaria': faixas_etarias,
        'masculino': [int(p * populacao_total) for p in proporcao_masculino],
        'feminino': [int(p * populacao_total) for p in proporcao_feminino],
        'proporcao_masculino': proporcao_masculino,
        'proporcao_feminino': proporcao_feminino
    })
    
    df_piramide['total'] = df_piramide['masculino'] + df_piramide['feminino']
    
    return df_piramide


def calcular_densidade_demografica(df_anual):
    """
    Calcula a densidade demográfica ao longo do tempo.
    
    Densidade = População / Área (hab/km²)
    Área de SJP: 946,049 km² (IBGE)
    """
    area_km2 = 946.049
    
    df_densidade = df_anual[['ano', 'populacao']].copy()
    df_densidade['densidade'] = df_densidade['populacao'] / area_km2
    
    return df_densidade


def executar_modulo():
    """Executa todas as análises do módulo de dados populacionais."""
    print("=" * 70)
    print("MÓDULO 01 - DADOS POPULACIONAIS DE SÃO JOSÉ DOS PINHAIS (PR)")
    print("=" * 70)
    
    # Carregar dados dos censos
    df_censos = carregar_populacao_censos()
    print("\n📊 Dados dos Censos IBGE:")
    print(df_censos.to_string(index=False))
    
    # Interpolação anual
    df_anual = interpolar_populacao_anual(df_censos)
    print(f"\n📈 Dados interpolados: {len(df_anual)} anos (1970-2025)")
    
    # Taxas de crescimento
    df_anual = calcular_taxas_crescimento(df_anual)
    taxa_media = df_anual['taxa_crescimento_anual'].mean()
    print(f"\n📉 Taxa média de crescimento anual: {taxa_media:.2f}%")
    
    # Projeções
    df_projecao, parametros = projetar_populacao(df_anual)
    print(f"\n🔮 Projeção (Modelo Logístico):")
    print(f"   Capacidade de suporte: {parametros['capacidade_suporte']:,.0f} hab")
    print(f"   Taxa intrínseca: {parametros['taxa_intrinseca']:.4f}")
    print(df_projecao.to_string(index=False))
    
    # Pirâmide etária
    df_piramide = estimar_piramide_etaria()
    print(f"\n👥 Pirâmide Etária Estimada (2022):")
    print(df_piramide[['faixa_etaria', 'masculino', 'feminino', 'total']].to_string(index=False))
    
    # Densidade demográfica
    df_densidade = calcular_densidade_demografica(df_anual)
    dens_atual = df_densidade['densidade'].iloc[-1]
    print(f"\n🏘️ Densidade demográfica atual: {dens_atual:.2f} hab/km²")
    
    resultados = {
        'df_censos': df_censos,
        'df_anual': df_anual,
        'df_projecao': df_projecao,
        'parametros_modelo': parametros,
        'df_piramide': df_piramide,
        'df_densidade': df_densidade
    }
    
    print("\n✅ Módulo 01 concluído com sucesso!")
    return resultados


if __name__ == '__main__':
    resultados = executar_modulo()
