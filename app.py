import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

# si prix  = prix du produit 
données['ca_qte'] = données['prix'] * données['qte']



grouped = données.groupby('produit')

# si prix  = prix du produit 
ca_moyenne_by_product_qte = grouped['ca_qte'].mean()
ca_medianne_by_product_qte = grouped['ca_qte'].median()

# si prix  = prix de la vente 
ca_moyenne_by_product = grouped['prix'].mean()
ca_medianne_by_product = grouped['prix'].median()


volume_vente_moyenne_by_product = grouped['qte'].mean()
volume_vente_mediane_by_product = grouped['qte'].median()
volume_vente_variance_by_product = grouped['qte'].std()
volume_vente_ecart_type_by_product = grouped['qte'].var()


stats_produits = pd.DataFrame({
    'Moyenne_CA_prix_x_qte': ca_moyenne_by_product_qte,
    'Medianne_CA_prix_x_qte': ca_medianne_by_product_qte,
    'Prix_moyen': ca_moyenne_by_product,
    'Prix_mediane': ca_medianne_by_product,
    'Volume_moyen': volume_vente_moyenne_by_product,
    'Volume_mediane': volume_vente_mediane_by_product,
    'Volume_variance': volume_vente_variance_by_product,
    'Volume_ecart_type': volume_vente_ecart_type_by_product,
    'Nb_ventes': grouped.size()
})

print(stats_produits)
nb_ventes_by_product_indexed = grouped.size().reset_index(name="nb_ventes")

# Si ventes par produit = nombre de ventes
nbVentesBar = px.bar(nb_ventes_by_product_indexed, x='produit', y="nb_ventes", title='Nombre de ventes par produit')
nbVentesBar.update_traces(textposition='outside')
nbVentesBar.write_html('ventes-par-produit_bar.html')

nbVentesBar = px.pie(nb_ventes_by_product_indexed, values='nb_ventes', names="produit", title='Nombre de ventes par produit')
nbVentesBar.update_traces(textposition='outside')
nbVentesBar.write_html('ventes-par-produit_pie.html')

# Si ventes par produit = volume de ventes
volume_ventes = grouped['ca_qte'].sum().reset_index(name="vol_ventes")

volVentesBar = px.bar(volume_ventes, x='produit', y="vol_ventes", title='Volume des ventes par produit')
volVentesBar.update_traces(textposition='outside')
volVentesBar.write_html('vol_ventes-par-produit_bar.html')

volVentesBar = px.pie(volume_ventes, values='vol_ventes', names="produit", title='Volume des ventes par produit')
volVentesBar.update_traces(textposition='outside')
volVentesBar.write_html('vol_ventes-par-produit_pie.html')

# si prix  = prix du produit 

ca_qte = grouped['ca_qte'].sum().reset_index(name="chiffre_affaire")
ca_qte_pie= px.pie(ca_qte, values='chiffre_affaire', names="produit", title="Chiffre d'affaire par produit (quantité x prix)")
ca_qte_pie.write_html('ca_qte-par-produit_pie.html')

ca_qte_bar = px.bar(ca_qte, x='produit', y="chiffre_affaire", title="Chiffre d'affaire par produit (quantité x prix)")
ca_qte_bar.update_traces(textposition='outside')
ca_qte_bar.write_html('ca_qte-par-produit_bar.html')

# si prix  = prix de la vente 

ca_vente = grouped['prix'].sum().reset_index(name="chiffre_affaire")
ca_vente_pie = px.pie(ca_vente, values='chiffre_affaire', names="produit", title="Chiffre d'affaire par produit (prix)")
ca_vente_pie.write_html('ca_vente-par-produit_pie.html')

print()
ca_vente_bar = px.bar(ca_vente, x='produit', y="chiffre_affaire", title="Chiffre d'affaire par produit (prix)")
ca_vente_bar.update_traces(textposition='outside')
ca_vente_bar.write_html('ca_vente-par-produit_bar.html')



# figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')
# figure.write_html('ventes-par-region.html')
# print('ventes-par-région.html généré avec succès !')
