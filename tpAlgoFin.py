from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from datetime import datetime
#les initial
produit = "Clavier"
stockInitial = int(input("entre le stock initial: "))
#creation
wb= Workbook()
ws = wb.active
ws.title = "fiche de stock"
headers = ["Date","produits","Operation","Quanités","P.U","nouveau stock"]
ws.append(headers)
maintenant = datetime.now()
maintenant.strftime("%d/%m/%Y")
PUnitaire = 10
stockFinal = PUnitaire*stockInitial


for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF") 
    cell.fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
    
#premier ligne
ws.append([maintenant,produit,"Initialisation",stockInitial,PUnitaire,stockInitial])
wb.save("fiche_de_Stock_clavie.xlsx")
print("fichier enregister et sauvegarder")
