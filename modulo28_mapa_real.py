"""
Módulo 28 - Mapa Real Interativo com Comércios
=================================================
Autor: Luiz Tiago Wilcke
Mapa Folium com comércios, hospitais, UBS, indústrias, zonas de crescimento 2026-2032.
"""
import os
import folium
from folium.plugins import MarkerCluster, HeatMap

def criar_mapa_interativo(dados_modulos=None):
    """Cria mapa interativo completo do município."""
    from modulo04_dados_geograficos import (
        carregar_coordenadas_bairros, carregar_locais_comercio,
        carregar_locais_saude, carregar_locais_industrias,
        zonas_crescimento_projetado, LATITUDE_CENTRAL, LONGITUDE_CENTRAL
    )
    mapa = folium.Map(location=[LATITUDE_CENTRAL, LONGITUDE_CENTRAL],
                      zoom_start=12, tiles='OpenStreetMap')
    # Camadas
    grupo_comercio = folium.FeatureGroup(name='🏪 Comércios')
    grupo_saude = folium.FeatureGroup(name='🏥 Saúde')
    grupo_industria = folium.FeatureGroup(name='🏭 Indústrias')
    grupo_crescimento = folium.FeatureGroup(name='📈 Zonas Crescimento 2026-2032')
    grupo_bairros = folium.FeatureGroup(name='🏘️ Bairros')
    # Bairros
    df_bairros = carregar_coordenadas_bairros()
    for _, b in df_bairros.iterrows():
        folium.CircleMarker(
            location=[b['latitude'], b['longitude']], radius=8,
            popup=f"<b>{b['bairro']}</b><br>Zona: {b['tipo_zona']}",
            color='#2E86AB', fill=True, fill_opacity=0.5
        ).add_to(grupo_bairros)
    # Comércios
    df_com = carregar_locais_comercio()
    cluster_comercio = MarkerCluster()
    for _, c in df_com.iterrows():
        folium.Marker(
            location=[c['latitude'], c['longitude']],
            popup=f"<b>{c['nome']}</b><br>Tipo: {c['tipo']}<br>Lojas: {c['n_lojas']}",
            icon=folium.Icon(color='blue', icon='shopping-cart', prefix='fa')
        ).add_to(cluster_comercio)
    cluster_comercio.add_to(grupo_comercio)
    # Saúde
    df_sau = carregar_locais_saude()
    icones_saude = {'Hospital':'hospital-o','UPA':'ambulance','UBS':'medkit','CAPS':'heartbeat'}
    cores_saude = {'Hospital':'red','UPA':'orange','UBS':'green','CAPS':'purple'}
    for _, s in df_sau.iterrows():
        icone = icones_saude.get(s['tipo'], 'plus')
        cor = cores_saude.get(s['tipo'], 'green')
        folium.Marker(
            location=[s['latitude'], s['longitude']],
            popup=f"<b>{s['nome']}</b><br>Tipo: {s['tipo']}",
            icon=folium.Icon(color=cor, icon=icone, prefix='fa')
        ).add_to(grupo_saude)
    # Indústrias
    df_ind = carregar_locais_industrias()
    for _, ind in df_ind.iterrows():
        folium.Marker(
            location=[ind['latitude'], ind['longitude']],
            popup=(f"<b>{ind['nome']}</b><br>Setor: {ind['tipo']}<br>"
                   f"Empregados: {ind['empregados_estimados']:,}<br>"
                   f"Área: {ind['area_hectares']} ha"),
            icon=folium.Icon(color='darkred', icon='industry', prefix='fa')
        ).add_to(grupo_industria)
    # Zonas de crescimento 2026-2032
    df_cresc = zonas_crescimento_projetado()
    for _, z in df_cresc.iterrows():
        folium.Circle(
            location=[z['latitude'], z['longitude']], radius=800,
            popup=(f"<b>{z['zona']}</b><br>"
                   f"Tipo: {z['tipo_crescimento']}<br>"
                   f"Investimento: R${z['investimento_previsto_mi']}mi<br>"
                   f"Empregos: {z['empregos_previstos']:,}<br>"
                   f"Período: {z['ano_inicio_proj']}-{z['ano_conclusao_proj']}"),
            color='#F18F01', fill=True, fill_opacity=0.25, weight=3
        ).add_to(grupo_crescimento)
        folium.Marker(
            location=[z['latitude'], z['longitude']],
            popup=f"<b>🚀 {z['zona']}</b>",
            icon=folium.Icon(color='orange', icon='rocket', prefix='fa')
        ).add_to(grupo_crescimento)
    # Mapa de calor comercial
    if dados_modulos and 'df_bairros' in dados_modulos:
        df_b = dados_modulos['df_bairros']
        geo = carregar_coordenadas_bairros()
        df_heat = df_b.merge(geo[['bairro','latitude','longitude']], on='bairro', how='left').dropna()
        heat_data = [[r['latitude'], r['longitude'], r['n_comercios']]
                     for _, r in df_heat.iterrows()]
        grupo_heatmap = folium.FeatureGroup(name='🔥 Mapa de Calor Comercial')
        HeatMap(heat_data, radius=25, blur=15, max_zoom=13).add_to(grupo_heatmap)
        grupo_heatmap.add_to(mapa)
    # Adicionar grupos
    grupo_bairros.add_to(mapa)
    grupo_comercio.add_to(mapa)
    grupo_saude.add_to(mapa)
    grupo_industria.add_to(mapa)
    grupo_crescimento.add_to(mapa)
    folium.LayerControl(collapsed=False).add_to(mapa)
    # Título
    titulo_html = '''
    <div style="position:fixed;top:10px;left:60px;z-index:1000;background:white;
         padding:10px 20px;border-radius:8px;box-shadow:0 2px 6px rgba(0,0,0,0.3);
         font-family:Arial;">
        <h3 style="margin:0;color:#2E86AB;">🗺️ São José dos Pinhais - Mapa Comercial</h3>
        <p style="margin:5px 0 0;font-size:12px;color:#666;">
        Dados IBGE/CNES | Projeções 2026-2032 | Autor: Luiz Tiago Wilcke</p>
    </div>'''
    mapa.get_root().html.add_child(folium.Element(titulo_html))
    return mapa

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 28 - MAPA REAL INTERATIVO")
    print("="*70)
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultados')
    os.makedirs(pasta, exist_ok=True)
    mapa = criar_mapa_interativo(dados_modulos)
    caminho = os.path.join(pasta, 'mapa_sjp_comercial.html')
    mapa.save(caminho)
    print(f"\n🗺️ Mapa interativo salvo em: {caminho}")
    print("   Camadas: Bairros, Comércios, Saúde, Indústrias, Zonas de Crescimento 2026-2032")
    print("\n✅ Módulo 28 concluído!")
    return {'caminho_mapa': caminho}

if __name__=='__main__':
    executar_modulo()
