from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from datetime import datetime

# Initialisation
produit = "Clavier"
stockInitial = int(input("Entrez le stock initial : "))
PUnitaire = 10  # Prix unitaire

# Création du classeur et de la feuille
wb = Workbook()
ws = wb.active
ws.title = "Fiche_Stock"

# En-têtes
headers = ["Date", "Produit", "Opération", "Quantité", "P.U", "Nouveau Stock", "Valeur Monétaire"]
ws.append(headers)

# Style des en-têtes
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")

# Première ligne : initialisation du stock
maintenant = datetime.now().strftime("%d/%m/%Y %H:%M")
valeur_monnaie = stockInitial * PUnitaire

ws.append([
    maintenant,
    produit,
    "Initialisation",
    stockInitial,
    PUnitaire,
    stockInitial,
    valeur_monnaie
])

# Sauvegarde du fichier
wb.save("fiche_de_stock_chat.xlsx")
print("✅ Fichier enregistré et sauvegardé avec succès !")
