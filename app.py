import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

données['ca'] = données['prix'] * données['qte']

grouped = données.groupby('produit')

ca_moyenne_by_product = grouped['ca'].mean()
ca_medianne_by_product = grouped['ca'].median()


volume_vente_moyenne_by_product = grouped['qte'].mean()
volume_vente_mediane_by_product = grouped['qte'].median()
volume_vente_variance_by_product = grouped['qte'].var()
volume_vente_ecart_type_by_product = grouped['qte'].std()


stats_produits = pd.DataFrame({
    'Moyenne_CA': ca_moyenne_by_product,
    'Medianne_CA': ca_medianne_by_product,
    'Volume_moyen': volume_vente_moyenne_by_product,
    'Volume_mediane': volume_vente_mediane_by_product,
    'Volume_variance': volume_vente_variance_by_product,
    'Volume_ecart_type': volume_vente_ecart_type_by_product,
    'Nb_ventes': grouped.size()
})

stats_produits_reset = stats_produits.reset_index()

table = go.Figure(data=[go.Table(
    header=dict(
        values=list(stats_produits_reset.columns),
        fill_color='lightblue',
        align='center'
    ),
    cells=dict(
        values=[stats_produits_reset[col] for col in stats_produits_reset.columns],
        fill_color='white',
        align='center'
    )
)])

table.update_layout(title="Statistiques par produit")

table.write_html("stats_produits.html")


print(stats_produits)

# Si ventes par produit = nombre de ventes
nb_ventes_by_product_indexed = grouped.size().reset_index(name="nb_ventes")
nbVentesBar = px.bar(nb_ventes_by_product_indexed, x='produit', y="nb_ventes", title='Nombre de ventes par produit')
nbVentesBar.update_traces(textposition='outside')
nbVentesBar.write_html('ventes-par-produit_bar.html')

nbVentesPie = px.pie(nb_ventes_by_product_indexed, values='nb_ventes', names="produit", title='Nombre de ventes par produit')
nbVentesPie.update_traces(textposition='outside')
nbVentesPie.write_html('ventes-par-produit_pie.html')

# Si ventes par produit = volume de ventes
volume_ventes = grouped['qte'].sum().reset_index(name="vol_ventes")

volVentesBar = px.bar(volume_ventes, x='produit', y="vol_ventes", title='Volume des ventes par produit')
volVentesBar.update_traces(textposition='outside')
volVentesBar.write_html('vol_ventes-par-produit_bar.html')

volVentesPie = px.pie(volume_ventes, values='vol_ventes', names="produit", title='Volume des ventes par produit')
volVentesPie.update_traces(textposition='outside')
volVentesPie.write_html('vol_ventes-par-produit_pie.html')

# si prix  = prix du produit 

ca = grouped['ca'].sum().reset_index(name="chiffre_affaire")
ca_pie= px.pie(ca, values='chiffre_affaire', names="produit", title="Chiffre d'affaire par produit (quantité x prix)")
ca_pie.write_html('ca-par-produit_pie.html')

ca_bar = px.bar(ca, x='produit', y="chiffre_affaire", title="Chiffre d'affaire par produit (quantité x prix)")
ca_bar.update_traces(textposition='outside')
ca_bar.write_html('ca-par-produit_bar.html')





# figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')
# figure.write_html('ventes-par-region.html')
# print('ventes-par-région.html généré avec succès !')
