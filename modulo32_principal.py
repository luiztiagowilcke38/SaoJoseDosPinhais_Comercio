"""
Módulo 32 - Módulo Principal (Main)
=====================================
Autor: Luiz Tiago Wilcke
Orquestra a execução de todos os 32 módulos.
"""
import os
import sys
import time

def executar_todos():
    """Executa todos os módulos sequencialmente."""
    inicio = time.time()
    
    print("╔" + "═"*68 + "╗")
    print("║  MODELO ESTATÍSTICO AVANÇADO - SÃO JOSÉ DOS PINHAIS (PR)         ║")
    print("║  32 Módulos Python | Autor: Luiz Tiago Wilcke                     ║")
    print("╚" + "═"*68 + "╝")
    
    pasta_resultados = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultados')
    os.makedirs(pasta_resultados, exist_ok=True)
    
    todos_resultados = {}
    
    # ═══ DADOS E INFRAESTRUTURA ═══
    print("\n" + "▣"*40)
    print("  FASE 1: DADOS E INFRAESTRUTURA (Módulos 01-05)")
    print("▣"*40)
    
    from modulo01_dados_populacionais import executar_modulo as m01
    r01 = m01()
    todos_resultados.update(r01)
    
    from modulo02_dados_comercio import executar_modulo as m02
    r02 = m02()
    todos_resultados.update(r02)
    
    from modulo03_dados_saude import executar_modulo as m03
    r03 = m03()
    todos_resultados.update(r03)
    
    from modulo04_dados_geograficos import executar_modulo as m04
    r04 = m04()
    todos_resultados.update(r04)
    
    from modulo05_dados_industrias import executar_modulo as m05
    r05 = m05()
    todos_resultados.update(r05)
    
    # ═══ ESTATÍSTICAS BÁSICAS ═══
    print("\n" + "▣"*40)
    print("  FASE 2: ANÁLISES ESTATÍSTICAS (Módulos 06-10)")
    print("▣"*40)
    
    from modulo06_estatisticas_descritivas import executar_modulo as m06
    r06 = m06(todos_resultados)
    
    from modulo07_correlacao import executar_modulo as m07
    r07 = m07(todos_resultados)
    
    from modulo08_testes_hipoteses import executar_modulo as m08
    r08 = m08(todos_resultados)
    
    from modulo09_intervalos_confianca import executar_modulo as m09
    r09 = m09(todos_resultados)
    
    from modulo10_anova import executar_modulo as m10
    r10 = m10(todos_resultados)
    
    # ═══ REGRESSÃO ═══
    print("\n" + "▣"*40)
    print("  FASE 3: MODELOS DE REGRESSÃO (Módulos 11-15)")
    print("▣"*40)
    
    from modulo11_regressao_linear import executar_modulo as m11
    r11 = m11(todos_resultados)
    
    from modulo12_regressao_polinomial import executar_modulo as m12
    r12 = m12(todos_resultados)
    
    from modulo13_regressao_logistica import executar_modulo as m13
    r13 = m13(todos_resultados)
    
    from modulo14_regressao_poisson import executar_modulo as m14
    r14 = m14(todos_resultados)
    
    from modulo15_regressao_regularizada import executar_modulo as m15
    r15 = m15(todos_resultados)
    
    # ═══ SÉRIES TEMPORAIS ═══
    print("\n" + "▣"*40)
    print("  FASE 4: SÉRIES TEMPORAIS (Módulos 16-20)")
    print("▣"*40)
    
    from modulo16_decomposicao_temporal import executar_modulo as m16
    r16 = m16(todos_resultados)
    
    from modulo17_arima import executar_modulo as m17
    r17 = m17(todos_resultados)
    
    from modulo18_suavizacao_exponencial import executar_modulo as m18
    r18 = m18(todos_resultados)
    
    from modulo19_tendencia_sazonalidade import executar_modulo as m19
    r19 = m19(todos_resultados)
    
    from modulo20_previsao_prophet import executar_modulo as m20
    r20 = m20(todos_resultados)
    
    # ═══ ANÁLISES AVANÇADAS ═══
    print("\n" + "▣"*40)
    print("  FASE 5: ANÁLISES AVANÇADAS (Módulos 21-26)")
    print("▣"*40)
    
    from modulo21_cluster import executar_modulo as m21
    r21 = m21(todos_resultados)
    
    from modulo22_pca import executar_modulo as m22
    r22 = m22(todos_resultados)
    
    from modulo23_analise_fatorial import executar_modulo as m23
    r23 = m23(todos_resultados)
    
    from modulo24_bayesiano import executar_modulo as m24
    r24 = m24(todos_resultados)
    
    from modulo25_markov import executar_modulo as m25
    r25 = m25(todos_resultados)
    
    from modulo26_bootstrap import executar_modulo as m26
    r26 = m26(todos_resultados)
    
    # ═══ VISUALIZAÇÕES ═══
    print("\n" + "▣"*40)
    print("  FASE 6: VISUALIZAÇÕES E MAPAS (Módulos 27-30)")
    print("▣"*40)
    
    from modulo27_graficos import executar_modulo as m27
    r27 = m27(todos_resultados)
    
    from modulo28_mapa_real import executar_modulo as m28
    r28 = m28(todos_resultados)
    
    from modulo29_desenho_cidade import executar_modulo as m29
    r29 = m29()
    
    from modulo30_dashboard import executar_modulo as m30
    r30 = m30()
    
    # ═══ RELATÓRIO ═══
    print("\n" + "▣"*40)
    print("  FASE 7: RELATÓRIO (Módulo 31)")
    print("▣"*40)
    
    from modulo31_relatorio import executar_modulo as m31
    r31 = m31(todos_resultados)
    
    # ═══ RESUMO FINAL ═══
    tempo_total = time.time() - inicio
    
    print("\n" + "╔" + "═"*68 + "╗")
    print("║  EXECUÇÃO CONCLUÍDA COM SUCESSO!                                 ║")
    print("╚" + "═"*68 + "╝")
    print(f"\n⏱️ Tempo total: {tempo_total:.1f} segundos")
    print(f"📁 Resultados em: {pasta_resultados}")
    
    # Contar arquivos gerados
    if os.path.exists(pasta_resultados):
        arquivos = os.listdir(pasta_resultados)
        n_graficos = sum(1 for a in arquivos if a.endswith('.png'))
        n_html = sum(1 for a in arquivos if a.endswith('.html'))
        n_txt = sum(1 for a in arquivos if a.endswith('.txt'))
        print(f"\n📊 Arquivos gerados:")
        print(f"   Gráficos PNG: {n_graficos}")
        print(f"   Páginas HTML: {n_html}")
        print(f"   Relatórios TXT: {n_txt}")
        print(f"   Total: {len(arquivos)}")
    
    print("\n🏁 Todos os 32 módulos executados com sucesso!")
    return todos_resultados


if __name__ == '__main__':
    executar_todos()
