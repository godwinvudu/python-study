from openpxl import workbook 
wb=workbook()
sheet=wb.active
sheet.title="back again"
wb.save("backagain.xlsx")