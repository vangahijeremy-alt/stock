from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from datetime import datetime
#debut
wb= Workbook()
ws = wb.active
ws.title = "fiche de stock"
#en-tete et fusion
ws.merge_cells('A1:F1')
ws['A1'] = "Fiche de Stock"
ws.merge_cells('C2:D2')
ws['C2'] = "Entrés"
ws.merge_cells('E2:G2')
ws['E2'] = "Sorties"
ws.merge_cells('H2:I2')
ws['H2'] = "Stock"
#style
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF") 
    cell.fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
ws["A3"]= "Date"
ws["B3"]= "Quantités"
ws["C3"]= "P.U"
ws["D3"]= "Total"
ws["E3"]= "Quqntités"
ws["F3"]= "P.U"
ws["G3"]= "total"
ws["H3"]= "Quantités"
ws["I3"]= "P.U"
ws["J3"]= "Total"
#fin de la creation
#sauvegarde
wb.save("Stock.xlsx")
print("fichier enregister et sauvegarder")


