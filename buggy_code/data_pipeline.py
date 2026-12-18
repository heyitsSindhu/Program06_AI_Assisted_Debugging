# Deliberately buggy original
import re
def add_record(record, records=[]):
 records.append(record); return records
def parse_amount(value):
 try: return float(value.replace(',',''))
 except Exception: return 0.0
def extract_code(text):
 m=re.search(r'[A-Z]{2}-\\d',text); return m.group(0) if m else None
