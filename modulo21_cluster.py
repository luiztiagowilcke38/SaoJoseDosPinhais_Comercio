"""
Módulo 21 - Análise de Cluster
================================
Autor: Luiz Tiago Wilcke
K-Means, DBSCAN, hierárquico. Classificação de bairros.
"""
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist, pdist, squareform
from scipy.cluster.hierarchy import linkage, fcluster

def kmeans(X, k=3, max_iter=100, seed=42):
    """K-Means: min Σ Σ ||x-μ_k||²"""
    np.random.seed(seed)
    n, p = X.shape
    idx = np.random.choice(n, k, replace=False)
    centroides = X[idx].copy()
    for _ in range(max_iter):
        dist = cdist(X, centroides)
        rotulos = np.argmin(dist, axis=1)
        novos = np.array([X[rotulos==i].mean(0) if np.sum(rotulos==i)>0 else centroides[i] for i in range(k)])
        if np.allclose(centroides, novos): break
        centroides = novos
    inercia = sum(np.sum((X[rotulos==i]-centroides[i])**2) for i in range(k))
    return {'rotulos':rotulos,'centroides':centroides,'inercia':inercia,'k':k}

def dbscan(X, eps=0.5, min_pts=3):
    """DBSCAN: density-based clustering."""
    n = X.shape[0]
    rotulos = np.full(n, -1)
    visitado = np.zeros(n, dtype=bool)
    cluster_id = 0
    dist_matrix = squareform(pdist(X))
    for i in range(n):
        if visitado[i]: continue
        visitado[i] = True
        vizinhos = np.where(dist_matrix[i]<=eps)[0]
        if len(vizinhos)<min_pts: continue
        rotulos[i] = cluster_id
        seeds = list(vizinhos)
        j = 0
        while j<len(seeds):
            q = seeds[j]
            if not visitado[q]:
                visitado[q] = True
                viz_q = np.where(dist_matrix[q]<=eps)[0]
                if len(viz_q)>=min_pts:
                    seeds.extend(viz_q)
            if rotulos[q]==-1:
                rotulos[q] = cluster_id
            j += 1
        cluster_id += 1
    return {'rotulos':rotulos,'n_clusters':cluster_id,'n_ruido':np.sum(rotulos==-1)}

def cluster_hierarquico(X, n_clusters=3, metodo='ward'):
    """Clustering hierárquico aglomerativo."""
    Z = linkage(X, method=metodo)
    rotulos = fcluster(Z, n_clusters, criterion='maxclust') - 1
    return {'rotulos':rotulos,'linkage':Z,'n_clusters':n_clusters}

def indice_silhueta(X, rotulos):
    """Silhueta: s(i) = (b(i)-a(i))/max(a(i),b(i))"""
    n = X.shape[0]
    clusters_unicos = np.unique(rotulos[rotulos>=0])
    if len(clusters_unicos)<2: return 0
    dist_m = squareform(pdist(X))
    silhuetas = []
    for i in range(n):
        if rotulos[i]<0: continue
        mesmo = rotulos==rotulos[i]
        mesmo[i] = False
        a_i = np.mean(dist_m[i][mesmo]) if np.sum(mesmo)>0 else 0
        b_i = np.inf
        for c in clusters_unicos:
            if c==rotulos[i]: continue
            outros = rotulos==c
            b_c = np.mean(dist_m[i][outros]) if np.sum(outros)>0 else np.inf
            b_i = min(b_i, b_c)
        s_i = (b_i-a_i)/max(a_i,b_i) if max(a_i,b_i)>0 else 0
        silhuetas.append(s_i)
    return np.mean(silhuetas)

def metodo_cotovelo(X, k_max=8):
    """Método do cotovelo para seleção de k."""
    inercias = []
    for k in range(2, k_max+1):
        r = kmeans(X, k)
        inercias.append({'k':k,'inercia':r['inercia']})
    return pd.DataFrame(inercias)

def executar_modulo(dados_modulos=None):
    print("="*70)
    print("MÓDULO 21 - ANÁLISE DE CLUSTER")
    print("="*70)
    if dados_modulos is None:
        from modulo02_dados_comercio import executar_modulo as m2
        dados_modulos = m2()
    if 'df_bairros' in dados_modulos:
        df = dados_modulos['df_bairros']
        X = df[['n_comercios','populacao_estimada','renda_per_capita','area_km2']].values.astype(float)
        X_norm = (X-X.mean(0))/(X.std(0)+1e-8)
        # K-Means
        r_km = kmeans(X_norm, k=3)
        sil_km = indice_silhueta(X_norm, r_km['rotulos'])
        print(f"\n📊 K-Means (k=3): Silhueta={sil_km:.4f}")
        for c in range(3):
            bairros_c = df['bairro'][r_km['rotulos']==c].tolist()
            print(f"   Cluster {c}: {', '.join(bairros_c)}")
        # DBSCAN
        r_db = dbscan(X_norm, eps=1.5, min_pts=2)
        print(f"\n📊 DBSCAN: {r_db['n_clusters']} clusters, {r_db['n_ruido']} ruído")
        # Hierárquico
        r_hi = cluster_hierarquico(X_norm, n_clusters=3)
        sil_hi = indice_silhueta(X_norm, r_hi['rotulos'])
        print(f"\n📊 Hierárquico (Ward): Silhueta={sil_hi:.4f}")
        # Cotovelo
        df_cot = metodo_cotovelo(X_norm)
        print(f"\n📋 Método do Cotovelo:")
        print(df_cot.to_string(index=False))
        df['cluster_kmeans'] = r_km['rotulos']
        return {'kmeans':r_km,'dbscan':r_db,'hierarquico':r_hi,
                'silhueta_km':sil_km,'cotovelo':df_cot,'df_bairros_cluster':df,
                'linkage':r_hi['linkage'],'X_norm':X_norm}
    print("\n✅ Módulo 21 concluído!")
    return {}

if __name__=='__main__':
    executar_modulo()
