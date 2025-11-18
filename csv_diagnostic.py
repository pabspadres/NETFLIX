import csv

def diagnose_csv():
    """Simple diagnostic to see what's actually in the CSV"""
    filename = "Itimized Counts.csv"
    
    try:
        # Read raw content first
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        print("=== RAW CSV ANALYSIS ===")
        print(f"File size: {len(content)} characters")
        print(f"Contains commas: {content.count(',')}")
        tab_count = content.count('\t')
        quote_count = content.count('"')
        print(f"Contains tabs: {tab_count}")
        print(f"Contains quotes: {quote_count}")
        
        lines = content.split('\n')
        print(f"Total lines: {len(lines)}")
        
        print("\n=== FIRST 5 LINES (raw) ===")
        for i, line in enumerate(lines[:5]):
            print(f"Line {i}: {repr(line[:200])}")  # Show first 200 chars
        
        print("\n=== TRYING CSV READER ===")
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            rows = list(reader)
        
        print(f"CSV reader found {len(rows)} rows")
        if len(rows) > 0:
            print(f"First row has {len(rows[0])} columns")
            print(f"Row 0: {rows[0][:10]}")  # First 10 columns
            
        if len(rows) > 1:
            print(f"Row 1: {rows[1][:10]}")  # First 10 columns
            
        if len(rows) > 2:
            print(f"Row 2: {rows[2][:10]}")  # First 10 columns
            
        # Look for identifiers in first row
        print("\n=== IDENTIFIERS FOUND ===")
        identifiers = []
        for i, cell in enumerate(rows[0][:20]):  # Check first 20 columns
            if cell and cell.strip():
                import re
                if re.match(r'^\d+[A-G]$', cell.strip()):
                    identifiers.append((i, cell.strip()))
        
        print(f"Found {len(identifiers)} identifiers:")
        for col, identifier in identifiers:
            print(f"  Column {col}: {identifier}")
            
        # Show some actual movie data
        print("\n=== SAMPLE MOVIE DATA ===")
        if len(identifiers) > 0:
            first_col = identifiers[0][0]  # First identifier column
            print(f"Looking at columns {first_col} and {first_col+1}:")
            for row_idx in range(2, min(7, len(rows))):  # Show rows 2-6
                title = rows[row_idx][first_col] if first_col < len(rows[row_idx]) else ""
                views = rows[row_idx][first_col+1] if first_col+1 < len(rows[row_idx]) else ""
                print(f"  Row {row_idx}: '{title}' | '{views}'")
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    diagnose_csv()