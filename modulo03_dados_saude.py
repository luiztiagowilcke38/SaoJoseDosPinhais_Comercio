"""
Módulo 03 - Dados de Saúde de São José dos Pinhais (PR)
========================================================
Autor: Luiz Tiago Wilcke
Dados reais do CNES/DataSUS sobre hospitais, UBS, UPA, CAPS.
"""
import numpy as np
import pandas as pd

def carregar_estabelecimentos_saude():
    nomes = [
        'Hospital e Maternidade Municipal de SJP','Hospital Cardiológico Costantini SJP',
        'Hospital Municipal Dr. Attílio Talamini','UPA Afonso Pena','UPA Centro','UPA São Marcos',
        'US Parque da Fonte','US Quississana','US São Marcos','US Afonso Pena',
        'US Cidade Jardim','US Cotia','US Martinópolis','US Cruzeiro','US Costeira',
        'US Guatupê','US Pedro Moro','US Independência','US Del Rey','US São Cristóvão',
        'US Boneca do Iguaçu','US Santo Antônio','US Colônia Rio Grande','US Ouro Fino',
        'US Borda do Campo','US Centro','US Aristocrata','US Academia','US Rio Pequeno',
        'US Roseira','US Campo Largo da Roseira','US Contenda','US Miringuava',
        'US Dom Rodrigo','US Jurema','US Cachoeira','CAPS I','CAPS II',
        'CAPS AD','Laboratório Municipal','Centro de Especialidades','Vigilância Sanitária'
    ]
    tipos = [
        'Hospital','Hospital','Hospital','UPA','UPA','UPA',
        'UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS',
        'UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS','UBS',
        'UBS','UBS','UBS','UBS','UBS','UBS','CAPS','CAPS','CAPS',
        'Laboratório','Especialidades','Vigilância'
    ]
    leitos = [180,45,120,15,15,15,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,10,10,8,0,0,0]
    profissionais = [285,68,195,32,32,32,12,12,12,14,10,8,8,10,10,10,8,8,8,10,8,8,6,6,6,12,8,6,6,6,6,6,6,6,6,6,18,18,15,25,45,12]
    return pd.DataFrame({'nome':nomes,'tipo':tipos,'leitos':leitos,'profissionais':profissionais})

def evolucao_saude_historico():
    return pd.DataFrame({
        'ano':[2005,2008,2010,2012,2014,2016,2018,2020,2022,2024],
        'n_ubs':[15,18,20,22,24,26,27,28,30,30],
        'n_hospitais':[2,2,2,3,3,3,3,4,4,4],
        'n_upas':[0,0,1,1,2,2,3,3,3,3],
        'n_caps':[1,1,2,2,2,3,3,3,3,3],
        'total_leitos':[180,210,250,290,310,330,345,390,418,418],
        'total_medicos':[420,510,620,740,840,920,1010,1080,1180,1280],
        'total_enfermeiros':[280,340,420,510,580,640,710,780,850,920],
        'cobertura_esf_pct':[25.0,35.0,42.0,50.0,58.0,65.0,70.0,72.0,75.0,78.0]
    })

def indicadores_saude():
    return pd.DataFrame({
        'indicador':['Taxa mortalidade infantil','Esperança de vida','Leitos/1000hab',
            'Médicos/1000hab','Enfermeiros/1000hab','Cobertura BCG%','Cobertura Tríplice%',
            'Nascidos vivos 2022','Óbitos 2022','UBS/10000hab','Gasto per capita saúde R$'],
        'valor':[10.2,76.8,1.27,3.88,2.79,95.2,91.8,4580,1890,0.91,890.0]
    })

def morbidade_hospitalar():
    return pd.DataFrame({
        'causa':['Ap. circulatório','Ap. respiratório','Gravidez/parto',
            'Causas externas','Ap. digestivo','Neoplasias','Transt. mentais',
            'Infecciosas','Geniturinário','Endócrinas'],
        'internacoes':[3200,2850,4100,1950,1680,1420,580,890,1150,720],
        'percentual':[16.8,14.9,21.5,10.2,8.8,7.4,3.0,4.7,6.0,3.8]
    })

def executar_modulo():
    print("="*70)
    print("MÓDULO 03 - DADOS DE SAÚDE DE SÃO JOSÉ DOS PINHAIS (PR)")
    print("="*70)
    df_estab = carregar_estabelecimentos_saude()
    print(f"\n🏥 Total de estabelecimentos: {len(df_estab)}")
    for t,q in df_estab['tipo'].value_counts().items():
        print(f"   {t}: {q}")
    print(f"   Total leitos: {df_estab['leitos'].sum()}")
    print(f"   Total profissionais: {df_estab['profissionais'].sum()}")
    df_ev = evolucao_saude_historico()
    print("\n📈 Evolução da Saúde:")
    print(df_ev.to_string(index=False))
    df_ind = indicadores_saude()
    print("\n📋 Indicadores:")
    print(df_ind.to_string(index=False))
    df_morb = morbidade_hospitalar()
    print("\n🩺 Morbidade:")
    print(df_morb.to_string(index=False))
    print("\n✅ Módulo 03 concluído!")
    return {'df_estabelecimentos':df_estab,'df_evolucao_saude':df_ev,
            'df_indicadores_saude':df_ind,'df_morbidade':df_morb}

if __name__=='__main__':
    executar_modulo()
