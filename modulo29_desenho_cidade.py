"""
Módulo 29 - Desenho Artístico da Cidade
==========================================
Autor: Luiz Tiago Wilcke
Ilustração esquemática de SJP com bairros, comércios, fábricas, zonas de crescimento.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Polygon
import os

def desenhar_cidade(pasta_saida):
    """Desenho artístico esquemático de São José dos Pinhais."""
    fig, ax = plt.subplots(figsize=(20, 16))
    ax.set_xlim(-2, 22)
    ax.set_ylim(-2, 18)
    ax.set_aspect('equal')
    ax.set_facecolor('#E8F4E8')
    
    # Fundo (verde para áreas rurais)
    fundo = Rectangle((-2,-2), 24, 20, facecolor='#D4EDDA', edgecolor='none')
    ax.add_patch(fundo)
    
    # Área urbana central
    urbana = FancyBboxPatch((3, 4), 14, 10, boxstyle="round,pad=0.5",
                            facecolor='#F0F0F0', edgecolor='#333', linewidth=2)
    ax.add_patch(urbana)
    
    # === CENTRO ===
    centro = FancyBboxPatch((8, 8), 4, 3, boxstyle="round,pad=0.2",
                           facecolor='#FFE4B5', edgecolor='#C73E1D', linewidth=2)
    ax.add_patch(centro)
    ax.text(10, 10.5, '🏛️ CENTRO', ha='center', fontsize=11, fontweight='bold')
    ax.text(10, 9.5, 'Shopping SJP\nMercado Municipal\nComércio Rua XV', ha='center', fontsize=7)
    
    # === AFONSO PENA ===
    afonso = FancyBboxPatch((13, 10), 3.5, 3, boxstyle="round,pad=0.2",
                           facecolor='#FFDAB9', edgecolor='#A23B72', linewidth=2)
    ax.add_patch(afonso)
    ax.text(14.75, 12, '🏪 AFONSO PENA', ha='center', fontsize=9, fontweight='bold')
    ax.text(14.75, 11, 'Polo Comercial\nUPA', ha='center', fontsize=7)
    
    # === PARQUE DA FONTE ===
    parque = FancyBboxPatch((4, 8), 3.5, 2.5, boxstyle="round,pad=0.2",
                           facecolor='#D4EDDA', edgecolor='#2E86AB', linewidth=1.5)
    ax.add_patch(parque)
    ax.text(5.75, 9.5, '🌳 PARQUE DA\nFONTE', ha='center', fontsize=8, fontweight='bold')
    ax.text(5.75, 8.5, 'Centro Empresarial\nUBS', ha='center', fontsize=6)
    
    # === SÃO MARCOS ===
    smarcos = FancyBboxPatch((4, 4.5), 3.5, 3, boxstyle="round,pad=0.2",
                            facecolor='#E8D8E8', edgecolor='#5C946E', linewidth=1.5)
    ax.add_patch(smarcos)
    ax.text(5.75, 6.5, '🏭 SÃO MARCOS', ha='center', fontsize=9, fontweight='bold')
    ax.text(5.75, 5.5, 'Polo Industrial\nBR-376', ha='center', fontsize=7)
    
    # === COSTEIRA ===
    costeira = FancyBboxPatch((8, 4.5), 3.5, 3, boxstyle="round,pad=0.2",
                             facecolor='#D4E6F1', edgecolor='#2E86AB', linewidth=1.5)
    ax.add_patch(costeira)
    ax.text(9.75, 6.5, '🏗️ COSTEIRA', ha='center', fontsize=9, fontweight='bold')
    ax.text(9.75, 5.5, 'Distrito Industrial\nComércio', ha='center', fontsize=7)
    
    # === GUATUPÊ ===
    guatupe = FancyBboxPatch((14, 7), 3, 2.5, boxstyle="round,pad=0.2",
                            facecolor='#FFF3E0', edgecolor='#F18F01', linewidth=1.5)
    ax.add_patch(guatupe)
    ax.text(15.5, 8.5, '🏭 GUATUPÊ', ha='center', fontsize=9, fontweight='bold')
    ax.text(15.5, 7.5, 'Polo Industrial', ha='center', fontsize=7)
    
    # === FÁBRICAS PRINCIPAIS ===
    # Renault
    renault = FancyBboxPatch((15.5, 13), 3, 1.5, boxstyle="round,pad=0.1",
                            facecolor='#FFD700', edgecolor='#333', linewidth=2)
    ax.add_patch(renault)
    ax.text(17, 13.7, '🚗 RENAULT', ha='center', fontsize=9, fontweight='bold', color='#333')
    ax.text(17, 13.2, '7.500 empregos', ha='center', fontsize=7)
    
    # Audi
    audi = FancyBboxPatch((12.5, 13.5), 2.5, 1.2, boxstyle="round,pad=0.1",
                         facecolor='#C0C0C0', edgecolor='#333', linewidth=2)
    ax.add_patch(audi)
    ax.text(13.75, 14.1, '🚙 AUDI', ha='center', fontsize=9, fontweight='bold')
    ax.text(13.75, 13.7, '1.200 empregos', ha='center', fontsize=7)
    
    # O Boticário
    boticario = FancyBboxPatch((8, 12), 3, 1.2, boxstyle="round,pad=0.1",
                              facecolor='#90EE90', edgecolor='#333', linewidth=1.5)
    ax.add_patch(boticario)
    ax.text(9.5, 12.6, '💄 O BOTICÁRIO', ha='center', fontsize=8, fontweight='bold')
    ax.text(9.5, 12.2, '3.500 empregos', ha='center', fontsize=7)
    
    # === AEROPORTO ===
    aero = FancyBboxPatch((14.5, 4.5), 3.5, 2, boxstyle="round,pad=0.2",
                         facecolor='#B3CDE0', edgecolor='#333', linewidth=2)
    ax.add_patch(aero)
    ax.text(16.25, 5.5, '✈️ AEROPORTO\nAFONSO PENA', ha='center', fontsize=9, fontweight='bold')
    
    # === HOSPITAIS ===
    hosp_x, hosp_y = 11.5, 11.5
    ax.plot(hosp_x, hosp_y, 'r+', markersize=15, markeredgewidth=3)
    ax.text(hosp_x, 11.1, 'Hospital\nMunicipal', ha='center', fontsize=6, color='red')
    
    # === ZONAS DE CRESCIMENTO 2026-2032 ===
    zonas = [
        (2, 14, 'Expansão Norte\n(2026-2030)', '#F18F01'),
        (2, 2, 'Eixo BR-376\n(2026-2031)', '#E94F37'),
        (18, 2, 'Polo Logístico\nAeroporto (2027-2032)', '#44BBA4'),
        (19, 10, 'Expansão Sul\n(2027-2030)', '#A23B72'),
        (0, 8, 'Novo Distrito\nIndustrial (2028-2032)', '#8E4585')
    ]
    for zx, zy, label, cor in zonas:
        circulo = Circle((zx, zy), 1.5, facecolor=cor, alpha=0.25, edgecolor=cor, linewidth=2, linestyle='--')
        ax.add_patch(circulo)
        ax.text(zx, zy, label, ha='center', fontsize=7, fontweight='bold', color=cor)
    
    # === RODOVIAS ===
    # BR-376
    ax.plot([0, 20], [4, 4], '-', color='#333', linewidth=3, alpha=0.5)
    ax.text(1, 3.5, 'BR-376 →', fontsize=8, color='#333', fontweight='bold')
    # BR-277
    ax.plot([3, 3], [0, 16], '-', color='#333', linewidth=3, alpha=0.5)
    ax.text(3.3, 1, 'BR-277 ↑', fontsize=8, color='#333', fontweight='bold', rotation=90)
    
    # === LEGENDA ===
    legendas = [
        mpatches.Patch(color='#FFE4B5', label='Zona Comercial Central'),
        mpatches.Patch(color='#FFD700', label='Indústria Automotiva'),
        mpatches.Patch(color='#90EE90', label='Indústria de Cosméticos'),
        mpatches.Patch(color='#B3CDE0', label='Infraestrutura de Transporte'),
        mpatches.Patch(color='#F18F01', alpha=0.4, label='Zona de Crescimento 2026-2032'),
        mpatches.Patch(color='#D4EDDA', label='Área Rural/Verde'),
    ]
    ax.legend(handles=legendas, loc='lower left', fontsize=8, framealpha=0.9)
    
    # Título
    ax.set_title('São José dos Pinhais (PR) — Mapa Esquemático\n'
                 'Comércios, Indústrias e Zonas de Crescimento Projetadas (2026-2032)',
                 fontsize=14, fontweight='bold', pad=15)
    ax.text(10, -1.5, 'Autor: Luiz Tiago Wilcke | Dados: IBGE, CNES, DataSUS',
            ha='center', fontsize=9, style='italic', color='#666')
    
    ax.axis('off')
    caminho = os.path.join(pasta_saida, 'desenho_cidade_sjp.png')
    fig.savefig(caminho, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close()
    return caminho

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 29 - DESENHO ARTÍSTICO DA CIDADE")
    print("="*70)
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultados')
    os.makedirs(pasta, exist_ok=True)
    caminho = desenhar_cidade(pasta)
    print(f"\n🎨 Desenho da cidade salvo em: {caminho}")
    print("   Inclui: bairros, comércios, fábricas, aeroporto, zonas de crescimento")
    print("\n✅ Módulo 29 concluído!")
    return {'caminho_desenho': caminho}

if __name__=='__main__':
    executar_modulo()
