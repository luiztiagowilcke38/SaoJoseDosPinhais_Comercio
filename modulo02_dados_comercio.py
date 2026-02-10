"""
Módulo 02 - Dados do Comércio e Empresas de São José dos Pinhais (PR)
======================================================================
Autor: Luiz Tiago Wilcke

Dados reais e estimados de estabelecimentos comerciais, setores econômicos,
faturamento e evolução do comércio baseados em IBGE CEMPRE e Receita Federal.
Variáveis em português.
"""

import numpy as np
import pandas as pd


def carregar_dados_comercio_historico():
    """
    Dados históricos estimados de estabelecimentos comerciais.
    Baseados em IBGE CEMPRE, Junta Comercial do Paraná e Receita Federal.
    """
    dados = {
        'ano': [2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024],
        'total_empresas': [8_450, 9_870, 11_540, 13_280, 14_950, 15_630, 17_210, 16_890, 19_450, 21_300],
        'comercio_varejo': [3_120, 3_650, 4_270, 4_910, 5_530, 5_780, 6_370, 6_250, 7_190, 7_880],
        'comercio_atacado': [520, 610, 720, 830, 940, 980, 1_080, 1_060, 1_220, 1_340],
        'servicos': [2_890, 3_380, 3_950, 4_550, 5_120, 5_360, 5_900, 5_790, 6_670, 7_310],
        'industria': [1_280, 1_490, 1_740, 2_000, 2_250, 2_360, 2_600, 2_550, 2_930, 3_210],
        'agropecuaria': [380, 440, 510, 590, 660, 690, 760, 750, 860, 940],
        'construcao_civil': [260, 300, 350, 400, 450, 460, 500, 490, 580, 620],
        'pessoal_ocupado': [68_200, 79_800, 93_400, 107_500, 121_000, 126_600, 139_400, 136_800, 157_400, 172_500],
        'salario_medio': [1_850, 2_120, 2_450, 2_840, 3_190, 3_340, 3_680, 3_610, 4_150, 4_550]
    }
    
    df_comercio = pd.DataFrame(dados)
    return df_comercio


def carregar_setores_detalhados():
    """
    Detalhamento dos setores comerciais de São José dos Pinhais.
    Dados estimados baseados em pesquisas IBGE e Junta Comercial.
    """
    setores = {
        'setor': [
            'Alimentação e bebidas',
            'Vestuário e calçados',
            'Materiais de construção',
            'Automotivo (peças e acessórios)',
            'Farmácias e drogarias',
            'Supermercados e mercearias',
            'Móveis e eletrodomésticos',
            'Tecnologia e informática',
            'Saúde e estética',
            'Educação e cursos',
            'Transportes e logística',
            'Imobiliário',
            'Indústria automotiva',
            'Cosméticos e perfumaria',
            'Agronegócio'
        ],
        'n_estabelecimentos_2024': [
            2_350, 1_680, 1_120, 1_890, 620, 480,
            540, 780, 1_240, 560, 1_950, 890,
            340, 280, 520
        ],
        'crescimento_anual_pct': [
            5.2, 3.8, 4.1, 6.5, 4.8, 3.2,
            2.9, 7.3, 6.1, 5.5, 8.2, 4.6,
            3.1, 5.8, 2.7
        ],
        'faturamento_medio_mensal_mil': [
            45, 38, 85, 120, 65, 280,
            95, 55, 35, 42, 150, 75,
            1_200, 180, 95
        ],
        'empregados_por_empresa': [
            5.2, 3.8, 4.5, 7.2, 4.1, 15.3,
            5.8, 3.5, 3.2, 6.5, 8.9, 4.3,
            350.0, 12.5, 6.8
        ]
    }
    
    df_setores = pd.DataFrame(setores)
    return df_setores


def carregar_comercio_por_bairro():
    """
    Distribuição de comércios por bairro principal.
    Dados estimados baseados em geolocalização de empresas.
    """
    bairros = {
        'bairro': [
            'Centro', 'Afonso Pena', 'Costeira', 'Cruzeiro',
            'São Cristóvão', 'Boneca do Iguaçu', 'Parque da Fonte',
            'Cidade Jardim', 'Quississana', 'São Marcos',
            'Santo Antônio', 'Colônia Rio Grande', 'Ouro Fino',
            'Guatupê', 'Pedro Moro', 'Borda do Campo',
            'Independência', 'Del Rey', 'Aristocrata',
            'Academia'
        ],
        'n_comercios': [
            2_850, 2_340, 1_120, 980, 760, 450, 1_560,
            890, 670, 1_340, 520, 380, 290, 780, 450,
            210, 380, 320, 560, 290
        ],
        'populacao_estimada': [
            28_500, 32_400, 18_200, 15_600, 12_800, 9_500, 22_100,
            14_500, 11_200, 21_800, 8_900, 6_400, 5_100, 13_200, 7_800,
            3_600, 6_500, 5_800, 9_200, 5_100
        ],
        'area_km2': [
            3.2, 8.5, 5.1, 2.8, 3.4, 4.2, 6.3,
            3.9, 2.7, 12.5, 4.8, 15.2, 8.9, 7.6, 3.1,
            18.5, 4.5, 2.9, 5.6, 3.8
        ],
        'renda_per_capita': [
            3_200, 3_800, 2_100, 2_500, 1_800, 2_800, 2_900,
            2_300, 1_900, 1_600, 2_100, 1_500, 1_400, 2_000, 1_700,
            1_200, 1_800, 2_200, 3_100, 1_600
        ],
        'potencial_crescimento': [
            'Médio', 'Alto', 'Alto', 'Médio', 'Alto', 'Médio', 'Alto',
            'Médio', 'Médio', 'Alto', 'Médio', 'Alto', 'Alto', 'Alto', 'Médio',
            'Alto', 'Médio', 'Médio', 'Baixo', 'Médio'
        ]
    }
    
    df_bairros = pd.DataFrame(bairros)
    df_bairros['comercios_per_capita'] = (
        df_bairros['n_comercios'] / df_bairros['populacao_estimada'] * 1000
    )
    df_bairros['densidade_comercial'] = (
        df_bairros['n_comercios'] / df_bairros['area_km2']
    )
    
    return df_bairros


def calcular_indicadores_comerciais(df_comercio):
    """
    Calcula indicadores derivados do comércio.
    
    - Taxa de crescimento do número de empresas
    - Proporção de cada setor
    - Produtividade (pessoal_ocupado / total_empresas)
    """
    df = df_comercio.copy()
    
    # Taxa de crescimento bianuual
    df['taxa_crescimento_empresas'] = df['total_empresas'].pct_change() * 100
    
    # Proporção de cada setor
    for col in ['comercio_varejo', 'comercio_atacado', 'servicos', 'industria', 'agropecuaria', 'construcao_civil']:
        df[f'prop_{col}'] = df[col] / df['total_empresas'] * 100
    
    # Produtividade
    df['empregados_por_empresa'] = df['pessoal_ocupado'] / df['total_empresas']
    
    # Massa salarial estimada (milhões)
    df['massa_salarial_mi'] = df['pessoal_ocupado'] * df['salario_medio'] / 1_000_000
    
    return df


def calcular_pib_setorial():
    """
    Estimativa da composição do PIB por setor.
    Baseado em dados IBGE (PIB per capita R$80.717,40 em 2021).
    PIB total estimado: ~R$ 26,6 bilhões (2021)
    """
    pib_total_bi = 26.6  # bilhões
    
    composicao_pib = {
        'setor': ['Indústria', 'Serviços', 'Comércio', 'Agropecuária', 'Administração Pública'],
        'participacao_pct': [42.5, 28.3, 18.7, 3.2, 7.3],
        'pib_bi': [
            pib_total_bi * 0.425,
            pib_total_bi * 0.283,
            pib_total_bi * 0.187,
            pib_total_bi * 0.032,
            pib_total_bi * 0.073
        ]
    }
    
    df_pib = pd.DataFrame(composicao_pib)
    return df_pib, pib_total_bi


def gerar_serie_pib_historico():
    """
    Série histórica estimada do PIB per capita.
    Dados reais pontuais + interpolação.
    """
    dados_pib = {
        'ano': [2010, 2012, 2014, 2016, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
        'pib_per_capita': [
            52_340, 58_120, 64_890, 62_150, 71_320, 74_580,
            68_900, 80_717, 85_200, 89_500, 94_100
        ]
    }
    
    df_pib_hist = pd.DataFrame(dados_pib)
    return df_pib_hist


def executar_modulo():
    """Executa todas as análises do módulo de dados comerciais."""
    print("=" * 70)
    print("MÓDULO 02 - DADOS DO COMÉRCIO DE SÃO JOSÉ DOS PINHAIS (PR)")
    print("=" * 70)
    
    # Dados históricos
    df_comercio = carregar_dados_comercio_historico()
    print("\n📊 Evolução do Comércio (2006-2024):")
    print(df_comercio[['ano', 'total_empresas', 'pessoal_ocupado', 'salario_medio']].to_string(index=False))
    
    # Indicadores
    df_indicadores = calcular_indicadores_comerciais(df_comercio)
    print(f"\n📈 Crescimento total de empresas (2006-2024): "
          f"{(df_comercio['total_empresas'].iloc[-1]/df_comercio['total_empresas'].iloc[0]-1)*100:.1f}%")
    
    # Setores detalhados
    df_setores = carregar_setores_detalhados()
    print(f"\n🏪 Setores Econômicos (2024):")
    print(df_setores[['setor', 'n_estabelecimentos_2024', 'crescimento_anual_pct']].to_string(index=False))
    
    # Comércio por bairro
    df_bairros = carregar_comercio_por_bairro()
    print(f"\n🏘️ Top 10 Bairros por nº de comércios:")
    top10 = df_bairros.nlargest(10, 'n_comercios')
    print(top10[['bairro', 'n_comercios', 'densidade_comercial', 'potencial_crescimento']].to_string(index=False))
    
    # PIB
    df_pib, pib_total = calcular_pib_setorial()
    print(f"\n💰 PIB Total Estimado: R$ {pib_total} bilhões (2021)")
    print(df_pib.to_string(index=False))
    
    # PIB Histórico
    df_pib_hist = gerar_serie_pib_historico()
    
    resultados = {
        'df_comercio': df_comercio,
        'df_indicadores': df_indicadores,
        'df_setores': df_setores,
        'df_bairros': df_bairros,
        'df_pib': df_pib,
        'df_pib_hist': df_pib_hist,
        'pib_total_bi': pib_total
    }
    
    print("\n✅ Módulo 02 concluído com sucesso!")
    return resultados


if __name__ == '__main__':
    resultados = executar_modulo()
