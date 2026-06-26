import zipfile
import xml.etree.ElementTree as ET

path = 'suga_2026.xlsx'
with zipfile.ZipFile(path) as z:
    shared = None
    if 'xl/sharedStrings.xml' in z.namelist():
        shared = ET.fromstring(z.read('xl/sharedStrings.xml'))
    sst = [t.text for t in shared.iter('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')] if shared is not None else []
    sheet = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    row = sheet.find('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheetData').find('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row')
    headers = []
    ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    for c in row.findall(ns + 'c'):
        t = c.get('t')
        v = c.find(ns + 'v')
        if v is None:
            headers.append(None)
        else:
            val = v.text
            if t == 's':
                headers.append(sst[int(val)])
            else:
                headers.append(val)
    print(headers)
