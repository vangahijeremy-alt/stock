from openpyxl import Workbook
wb = Workbook()
feuille1 = wb.active
feuille1.title = "objectif"
feuille2 = wb.create_sheet("contribution")
feuille1["A1"]= "numero"
feuille1["B1"]= "mois"
feuille1["C1"]= "contribution"

feuille2["A1"]= "numero"
feuille2["B1"]= "mois"
feuille2["C1"]= "nom"
feuille2["D1"]= "prenom"
wb.save('social.xlsx')
print("le fichier social.xlsx a ete cree avrc sicces.")