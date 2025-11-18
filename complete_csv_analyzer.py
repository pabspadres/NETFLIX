import csv
import pandas as pd

def analyze_csv_structure(filename):
    """
    Analyze the complete structure of the Netflix CSV file
    """
    print("=" * 60)
    print("NETFLIX CSV COMPLETE ANALYSIS")
    print("=" * 60)
    
    # Read raw file first
    with open(filename, 'r', encoding='utf-8') as f:
        raw_content = f.read()
    
    print(f"File size: {len(raw_content)} characters")
    print(f"Number of lines: {len(raw_content.split('\n'))}")
    
    # Try reading as CSV with pandas
    try:
        df = pd.read_csv(filename, header=None)
        print(f"Pandas CSV shape: {df.shape}")
        print(f"Columns: {df.shape[1]}")
        print(f"Rows: {df.shape[0]}")
    except Exception as e:
        print(f"Pandas failed: {e}")
    
    # Show first 10 and last 10 lines
    lines = raw_content.split('\n')
    print(f"\nFirst 10 lines:")
    for i, line in enumerate(lines[:10]):
        print(f"{i:2d}: {repr(line[:100])}")
    
    print(f"\nLast 10 lines:")
    for i, line in enumerate(lines[-10:], len(lines)-10):
        print(f"{i:2d}: {repr(line[:100])}")
    
    # Look for patterns
    patterns = {}
    cell_identifiers = []
    
    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
            
        # Check for cell identifiers like 1A, 2B, etc.
        if line.match(r'^(\d+)([A-G])$'):
            cell_identifiers.append((i, line))
            
        # Count common separators
        if ',' in line:
            patterns.setdefault('comma', 0)
            patterns['comma'] += 1
        if '\t' in line:
            patterns.setdefault('tab', 0)
            patterns['tab'] += 1
        if '"' in line:
            patterns.setdefault('quote', 0)
            patterns['quote'] += 1
    
    print(f"\nPatterns found:")
    for pattern, count in patterns.items():
        print(f"  {pattern}: {count} lines")
    
    print(f"\nCell identifiers found: {len(cell_identifiers)}")
    for line_num, identifier in cell_identifiers[:20]:  # Show first 20
        print(f"  Line {line_num}: {identifier}")
    
    return df if 'df' in locals() else None

def extract_all_netflix_data(filename):
    """
    Extract ALL Netflix data from the CSV file
    """
    print("\n" + "=" * 60)
    print("EXTRACTING ALL NETFLIX DATA")
    print("=" * 60)
    
    all_data = {}
    current_section = None
    
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    for i, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
            
        # Check if this is a section header (cell identifier)
        import re
        cell_match = re.match(r'^(\d+)([A-G])$', line)
        if cell_match:
            row_num = cell_match.group(1)
            col_letter = cell_match.group(2)
            current_section = f"{col_letter}{row_num}"
            all_data[current_section] = []
            print(f"Found section: {current_section}")
            continue
        
        # Skip "Counts Views" headers
        if 'counts' in line.lower() and 'views' in line.lower():
            continue
            
        # Try to extract movie data if we're in a section
        if current_section:
            # Try multiple parsing methods
            movie_data = None
            
            # Method 1: Tab separated
            if '\t' in line:
                parts = line.split('\t')
                if len(parts) >= 2:
                    title = parts[0].strip(' "')
                    views = parts[1].strip(' "')
                    movie_data = {'title': title, 'views': views}
            
            # Method 2: Comma separated (careful with titles that have commas)
            elif ',' in line and not movie_data:
                # Find the last comma (likely separates title from views)
                parts = line.rsplit(',', 1)
                if len(parts) == 2:
                    title = parts[0].strip(' "')
                    views = parts[1].strip(' "')
                    # Check if views looks like a number
                    views_clean = re.sub(r'[^\d]', '', views)
                    if views_clean:
                        movie_data = {'title': title, 'views': views}
            
            # Method 3: Look for quoted strings followed by numbers
            elif '"' in line and not movie_data:
                pattern = r'"([^"]+)"\s*[,\t]?\s*"?([0-9,]+)"?'
                match = re.search(pattern, line)
                if match:
                    title = match.group(1)
                    views = match.group(2)
                    movie_data = {'title': title, 'views': views}
            
            if movie_data and movie_data['title'] and movie_data['views']:
                all_data[current_section].append(movie_data)
                print(f"  Added: {movie_data['title']} -> {movie_data['views']}")
    
    return all_data

def generate_complete_javascript(data):
    """
    Generate complete JavaScript for ALL the data
    """
    print("\n" + "=" * 60)
    print("GENERATING COMPLETE JAVASCRIPT")
    print("=" * 60)
    
    js_lines = [
        "// Complete Netflix data extracted from CSV",
        "function addRealData() {",
        "    csvData = {};",
        ""
    ]
    
    # Sort cell keys properly (A1, A2, ..., B1, B2, etc.)
    sorted_cells = sorted(data.keys(), key=lambda x: (x[0], int(x[1:])))
    
    for cell_id in sorted_cells:
        movies = data[cell_id]
        if movies:
            js_lines.append(f"    csvData['{cell_id}'] = [")
            for movie in movies:
                title = movie['title'].replace("'", "\\'")  # Escape quotes
                views = movie['views']
                js_lines.append(f"        {{ title: '{title}', views: '{views}' }},")
            js_lines.append("    ];")
        else:
            js_lines.append(f"    csvData['{cell_id}'] = [];")
    
    js_lines.extend([
        "",
        f"    console.log('Complete Netflix data loaded for', Object.keys(csvData).length, 'cells');",
        f"    console.log('Total movies:', Object.values(csvData).flat().length);",
        "}"
    ])
    
    # Save to file
    with open('complete_netflix_data.js', 'w') as f:
        f.write('\n'.join(js_lines))
    
    print(f"JavaScript saved to: complete_netflix_data.js")
    print(f"Total cells: {len(data)}")
    print(f"Total movies: {sum(len(movies) for movies in data.values())}")
    
    # Show summary
    print(f"\nData summary by cell:")
    for cell_id in sorted_cells:
        count = len(data[cell_id])
        print(f"  {cell_id}: {count} movies")

if __name__ == "__main__":
    filename = "Itimized Counts.csv"
    
    # Step 1: Analyze structure
    df = analyze_csv_structure(filename)
    
    # Step 2: Extract all data
    complete_data = extract_all_netflix_data(filename)
    
    # Step 3: Generate JavaScript
    if complete_data:
        generate_complete_javascript(complete_data)
    else:
        print("No data extracted!")