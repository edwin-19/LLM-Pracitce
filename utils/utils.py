import json

def read_json(json_path):
    with open(json_path, 'r') as jsonf:
        return json.loads(jsonf)
    
def write_json(json_path, data):
    with open(json_path, 'w') as jsonf:
        json.dump(data, jsonf, indent=4, ensure_ascii=False)
        
def format_invoice_json(invoice_data):
    """
    Convert invoice data to the standardized gt_parse format
    """
    # Handle both structured and flat JSON formats
    if isinstance(invoice_data, dict) and 'header' in invoice_data:
        # Structured format (first invoice)
        header = invoice_data['header']
        items = invoice_data['items']
        summary = invoice_data['summary']
        
        invoice_number = header.get('invoice_no', '')
        date = header.get('invoice_date', '')
        total_amount = summary.get('total_gross_worth', '').replace('$ ', '')
        vendor_name = header.get('seller', '')
        
        line_items = []
        for item in items:
            line_item = {
                "description": item.get('item_desc', ''),
                "quantity": item.get('item_qty', ''),
                "unit_price": item.get('item_net_price', ''),
                "amount": item.get('item_gross_worth', '')
            }
            line_items.append(line_item)
    
    else:
        # Flat format (second invoice)
        invoice_number = invoice_data.get('invoice_no', '')
        date = invoice_data.get('invoice_date', '')
        total_amount = invoice_data.get('total_gross_worth', '').replace('$ ', '').replace('$', '')
        vendor_name = invoice_data.get('seller', '')
        
        # For flat format, create single line item
        line_items = [{
            "description": invoice_data.get('item_desc', ''),
            "quantity": invoice_data.get('item_qty', ''),
            "unit_price": invoice_data.get('item_net_price', ''),
            "amount": invoice_data.get('item_gross_worth', '')
        }]
    
    # Create the standardized format
    formatted_invoice = {
        "gt_parse": {
            "invoice_number": invoice_number,
            "date": date,
            "total_amount": total_amount,
            "vendor_name": vendor_name,
            "line_items": line_items
        }
    }
    
    return formatted_invoice