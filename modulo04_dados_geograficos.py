"""
Módulo 04 - Dados Geográficos de São José dos Pinhais (PR)
===========================================================
Autor: Luiz Tiago Wilcke
Coordenadas, bairros, localizações de comércios, saúde, indústrias.
"""
import numpy as np
import pandas as pd

# Coordenadas centrais do município (IBGE)
LATITUDE_CENTRAL = -25.5302
LONGITUDE_CENTRAL = -49.2084
AREA_KM2 = 946.049

def carregar_coordenadas_bairros():
    """Coordenadas aproximadas dos principais bairros."""
    return pd.DataFrame({
        'bairro':['Centro','Afonso Pena','Costeira','Cruzeiro','São Cristóvão',
            'Boneca do Iguaçu','Parque da Fonte','Cidade Jardim','Quississana',
            'São Marcos','Santo Antônio','Colônia Rio Grande','Ouro Fino',
            'Guatupê','Pedro Moro','Borda do Campo','Independência','Del Rey',
            'Aristocrata','Academia','Cotia','Martinópolis','Rio Pequeno',
            'Roseira','Miringuava','Dom Rodrigo','Jurema','Cachoeira'],
        'latitude':[-25.5302,-25.5180,-25.5450,-25.5220,-25.5380,
            -25.5150,-25.5350,-25.5420,-25.5280,-25.5600,
            -25.5100,-25.5700,-25.5800,-25.5050,-25.5320,
            -25.6000,-25.5250,-25.5350,-25.5200,-25.5500,
            -25.5480,-25.5550,-25.5650,-25.5750,-25.6100,
            -25.6200,-25.5900,-25.6050],
        'longitude':[-49.2084,-49.1750,-49.2200,-49.1900,-49.2300,
            -49.1850,-49.2150,-49.2350,-49.2050,-49.2500,
            -49.1700,-49.2600,-49.2700,-49.1650,-49.2100,
            -49.2800,-49.1950,-49.2250,-49.1800,-49.2400,
            -49.2180,-49.2280,-49.2550,-49.2650,-49.2900,
            -49.3000,-49.2750,-49.2850],
        'tipo_zona':['Urbana Central','Urbana','Urbana','Urbana','Urbana',
            'Urbana','Urbana','Urbana','Urbana','Periurbana',
            'Urbana','Rural','Rural','Urbana','Urbana',
            'Rural','Urbana','Urbana','Urbana','Periurbana',
            'Urbana','Periurbana','Rural','Rural','Rural',
            'Rural','Rural','Rural']
    })

def carregar_locais_comercio():
    """Coordenadas dos principais pontos comerciais."""
    return pd.DataFrame({
        'nome':['Shopping São José','Centro Comercial Afonso Pena','Mercado Municipal',
            'Av. Rui Barbosa (comércio)','Feira do Produtor','Shopping Atuba SJP',
            'Polo Comercial Costeira','Centro Empresarial Parque da Fonte',
            'Rua XV de Novembro (comércio)','Polo Industrial São Marcos',
            'Zona Comercial Guatupê','Centro Comercial Cruzeiro',
            'Hipermercado Condor Centro','Supermercado Muffato Afonso Pena',
            'Atacadão São José'],
        'latitude':[-25.5310,-25.5175,-25.5290,-25.5305,-25.5285,
            -25.5195,-25.5445,-25.5355,-25.5298,-25.5610,
            -25.5055,-25.5215,-25.5320,-25.5185,-25.5400],
        'longitude':[-49.2090,-49.1755,-49.2070,-49.2080,-49.2075,
            -49.1760,-49.2195,-49.2155,-49.2085,-49.2510,
            -49.1660,-49.1905,-49.2095,-49.1745,-49.2210],
        'tipo':['Shopping','Centro Comercial','Mercado','Comércio de Rua','Feira',
            'Shopping','Polo Comercial','Centro Empresarial','Comércio de Rua',
            'Polo Industrial','Zona Comercial','Centro Comercial',
            'Supermercado','Supermercado','Atacado'],
        'n_lojas':[120,45,80,200,60,85,35,50,150,25,30,40,1,1,1]
    })

def carregar_locais_saude():
    """Coordenadas dos estabelecimentos de saúde."""
    return pd.DataFrame({
        'nome':['Hospital Municipal','Hospital Costantini','Hospital Attílio Talamini',
            'UPA Afonso Pena','UPA Centro','UPA São Marcos',
            'UBS Parque da Fonte','UBS Quississana','UBS São Marcos',
            'UBS Afonso Pena','UBS Cidade Jardim','UBS Guatupê',
            'UBS Costeira','UBS Cruzeiro','UBS Centro',
            'CAPS I','CAPS II','CAPS AD'],
        'latitude':[-25.5300,-25.5178,-25.5185,-25.5182,-25.5295,-25.5605,
            -25.5348,-25.5275,-25.5598,-25.5188,-25.5418,-25.5048,
            -25.5448,-25.5218,-25.5305,-25.5308,-25.5312,-25.5315],
        'longitude':[-49.2088,-49.1752,-49.1748,-49.1758,-49.2082,-49.2505,
            -49.2148,-49.2048,-49.2498,-49.1748,-49.2348,-49.1648,
            -49.2198,-49.1898,-49.2078,-49.2092,-49.2095,-49.2098],
        'tipo':['Hospital','Hospital','Hospital','UPA','UPA','UPA',
            'UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS',
            'CAPS','CAPS','CAPS']
    })

def carregar_locais_industrias():
    """Coordenadas das principais indústrias."""
    return pd.DataFrame({
        'nome':['Renault do Brasil (Complexo Ayrton Senna)','Audi do Brasil',
            'O Boticário (Fábrica)','Grupo Leclair Cosméticos',
            'Polo Industrial São Marcos','Polo Industrial Guatupê',
            'Zona Industrial Borda do Campo','Polo Logístico Aeroporto',
            'Distrito Industrial Costeira','Polo Agroindustrial Colônia'],
        'latitude':[-25.5080,-25.5120,-25.5250,-25.5380,-25.5610,
            -25.5050,-25.6010,-25.5160,-25.5460,-25.5720],
        'longitude':[-49.1680,-49.1720,-49.2030,-49.2180,-49.2510,
            -49.1640,-49.2800,-49.1700,-49.2210,-49.2620],
        'tipo':['Automotiva','Automotiva','Cosméticos','Cosméticos',
            'Misto','Misto','Industrial','Logística','Industrial','Agroindustrial'],
        'empregados_estimados':[7500,1200,3500,800,2500,1800,1200,3000,1500,600],
        'area_hectares':[250,45,80,15,120,85,200,150,90,60]
    })

def zonas_crescimento_projetado():
    """
    Áreas de crescimento comercial/industrial projetadas (2026-2032).
    Baseado em planos diretores e tendências de expansão urbana.
    """
    return pd.DataFrame({
        'zona':['Expansão Norte (Afonso Pena/Guatupê)',
            'Eixo BR-376 (São Marcos)',
            'Polo Aeroportuário',
            'Expansão Sul (Colônia Rio Grande)',
            'Corredor Industrial Costeira',
            'Novo Centro Logístico Borda do Campo',
            'Expansão Tecnológica Centro',
            'Zona Agroindustrial Miringuava'],
        'latitude':[-25.5060,-25.5620,-25.5150,-25.5710,-25.5455,
            -25.6020,-25.5300,-25.6120],
        'longitude':[-49.1680,-49.2520,-49.1690,-49.2630,-49.2200,
            -49.2810,-49.2080,-49.2920],
        'tipo_crescimento':['Comercial/Residencial','Industrial/Logístico',
            'Logístico/Tecnológico','Agroindustrial','Industrial',
            'Logístico','Tecnológico/Serviços','Agroindustrial'],
        'investimento_previsto_mi':[450,680,920,180,350,520,280,150],
        'empregos_previstos':[3200,5800,7500,1200,2800,4500,2100,950],
        'ano_inicio_proj':[2026,2026,2027,2027,2026,2028,2026,2028],
        'ano_conclusao_proj':[2030,2031,2032,2030,2029,2032,2029,2031]
    })

def executar_modulo():
    print("="*70)
    print("MÓDULO 04 - DADOS GEOGRÁFICOS DE SÃO JOSÉ DOS PINHAIS (PR)")
    print("="*70)
    df_b = carregar_coordenadas_bairros()
    print(f"\n🗺️ Bairros mapeados: {len(df_b)}")
    print(f"   Urbanos: {(df_b['tipo_zona'].str.contains('Urbana')).sum()}")
    print(f"   Rurais: {(df_b['tipo_zona']=='Rural').sum()}")
    df_c = carregar_locais_comercio()
    print(f"\n🏪 Pontos comerciais mapeados: {len(df_c)}")
    df_s = carregar_locais_saude()
    print(f"\n🏥 Estabelecimentos de saúde mapeados: {len(df_s)}")
    df_i = carregar_locais_industrias()
    print(f"\n🏭 Indústrias/polos mapeados: {len(df_i)}")
    print(f"   Total empregados: {df_i['empregados_estimados'].sum():,}")
    df_z = zonas_crescimento_projetado()
    print(f"\n📍 Zonas de crescimento projetadas (2026-2032): {len(df_z)}")
    for _,r in df_z.iterrows():
        print(f"   {r['zona']}: R${r['investimento_previsto_mi']}mi, {r['empregos_previstos']} empregos")
    print("\n✅ Módulo 04 concluído!")
    return {'df_bairros_geo':df_b,'df_comercios_geo':df_c,'df_saude_geo':df_s,
            'df_industrias_geo':df_i,'df_zonas_crescimento':df_z}

if __name__=='__main__':
    executar_modulo()
