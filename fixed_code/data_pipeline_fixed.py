import re
from decimal import Decimal, InvalidOperation
def add_record(record, records=None):
 if records is None: records=[]
 records.append(record); return records
def parse_amount(value):
 try: amount=Decimal(str(value).replace(',','').strip())
 except (InvalidOperation,AttributeError): raise ValueError(f'Invalid amount: {value!r}')
 if not amount.is_finite(): raise ValueError('Amount must be finite')
 return amount
def extract_code(text):
 m=re.search(r'\b[A-Z]{2,3}-\d{3}\b',text); return m.group(0) if m else None
