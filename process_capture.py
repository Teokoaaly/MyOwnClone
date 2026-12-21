import json, re, sys

# Read the source file
with open('sources/2026-12-10-digitalocean-pricing-droplets.md', 'r') as f:
    content = f.read()

# Extract metadata
meta_match = re.search(r'captured: (\d{4}-\d{2}-\d{2})', content)
meta = {'captured': meta_match.group(1) if meta_match else 'unknown'}

atoms_created = []
atoms_extended = []

# --- Helper: extract table rows from markdown tables ---
def extract_table_rows(table_text):
    """Extract rows from a markdown table, returning list of dicts."""
    rows = []
    for line in table_text.strip().split('\n'):
        line = line.strip()
        if line.startswith('|') and not line.startswith('| ---'):
            parts = [p.strip() for p in line.split('|')]
            # Filter out header row (where memory starts with a letter) and ensure valid data
            if len(parts) >= 7 and parts[1] and not parts[1].startswith('Memory'):
                rows.append({
                    'memory': parts[1] if len(parts) > 1 else '',
                    'vcpu': parts[2] if len(parts) > 2 else '',
                    'transfer': parts[3] if len(parts) > 3 else '',
                    'ssd': parts[4] if len(parts) > 4 else '',
                    'price_hr': parts[5] if len(parts) > 5 else '',
                    'price_mo': parts[6] if len(parts) > 6 else ''
                })
    return rows

# --- Section: Basic Droplets ---
basic_section = re.search(r'### Basic Droplets(.*?)(?=\n###|\n## |\n$)', content, re.DOTALL)
if basic_section:
    basic_text = basic_section.group(1)
    rows = extract_table_rows(basic_text)
    for row in rows:
        size = row['memory']
        vcpu = row['vcpu']
        atom_name = f'droplet:basic:{size.replace(" ", "_")}_vc{vcpu.replace(" vCPU", "")}'
        atoms_created.append(atom_name)
    atoms_extended.append('lambda:droplets:basic:plans_identified')

# --- Section: CPU-Optimized Droplets ---
cpu_section = re.search(r'### CPU-Optimized Droplets(.*?)(?=\n###|\n## |\n$)', content, re.DOTALL)
if cpu_section:
    cpu_text = cpu_section.group(1)
    rows = extract_table_rows(cpu_text)
    for row in rows:
        size = row['memory']
        vcpu = row['vcpu']
        atom_name = f'droplet:cpu:{size.replace(" ", "_")}_vc{vcpu.replace(" vCPU", "")}'
        atoms_created.append(atom_name)
    atoms_extended.append('lambda:droplets:cpu:plans_identified')

# --- Section: General Purpose Droplets ---
gp_section = re.search(r'### General Purpose Droplets(.*?)(?=\n###|\n## |\n$)', content, re.DOTALL)
if gp_section:
    gp_text = gp_section.group(1)
    rows = extract_table_rows(gp_text)
    for row in rows:
        size = row['memory']
        vcpu = row['vcpu']
        atom_name = f'droplet:gp:{size.replace(" ", "_")}_vc{vcpu.replace(" vCPU", "")}'
        atoms_created.append(atom_name)
    atoms_extended.append('lambda:droplets:general-purpose:plans_identified')

# --- Section: Memory-Optimized Droplets ---
mem_section = re.search(r'### Memory-Optimized Droplets(.*?)(?=\n###|\n## |\n$)', content, re.DOTALL)
if mem_section:
    mem_text = mem_section.group(1)
    rows = extract_table_rows(mem_text)
    for row in rows:
        size = row['memory']
        vcpu = row['vcpu']
        atom_name = f'droplet:mem:{size.replace(" ", "_")}_vc{vcpu.replace(" vCPU", "")}'
        atoms_created.append(atom_name)
    atoms_extended.append('lambda:droplets:memory-optimized:plans_identified')

# --- Section: Storage-Optimized Droplets ---
storage_section = re.search(r'### Storage-Optimized Droplets(.*?)(?=\n###|\n## |\n$)', content, re.DOTALL)
if storage_section:
    storage_text = storage_section.group(1)
    rows = extract_table_rows(storage_text)
    for row in rows:
        size = row['memory']
        vcpu = row['vcpu']
        atom_name = f'droplet:storage:{size.replace(" ", "_")}_vc{vcpu.replace(" vCPU", "")}'
        atoms_created.append(atom_name)
    atoms_extended.append('lambda:droplets:storage-optimized:plans_identified')

# --- Section: v5 Droplets ---
v5_section = re.search(r'### v5 Droplets(.*?)(?=\n###|\n## |\n$)', content, re.DOTALL)
if v5_section:
    v5_text = v5_section.group(1)
    if 'Shared v5' in v5_text:
        atoms_created.append('droplet:v5:shared:workload-bursty')
    if 'General Purpose v5' in v5_text:
        atoms_created.append('droplet:v5:general-purpose:dedicated-cpu')
    atoms_extended.append('lambda:droplets:v5:plans_identified')

# --- Per-second billing ---
if re.search(r'per-second billing|per second billing|second billing', content, re.IGNORECASE):
    atoms_extended.append('lambda:droplets:billing:per-second')
    atoms_created.append('droplet:billing:per-second')

# --- $5 free credit ---
if re.search(r'\$5 free credit|5 free credit', content, re.IGNORECASE):
    atoms_extended.append('lambda:droplets:credit:$5-free')
    atoms_created.append('droplet:credit:5-free')

# --- Error checking ---
errors = []

# Frictions raised
frictions = []
if meta.get('captured') != '2026-12-10':
    frictions.append('capture_date_mismatch')

# Build result
result = {
    'ATOMS_CREATED': atoms_created,
    'ATOMS_EXTENDED': atoms_extended,
    'CAPTURE': '2026-12-10-digitalocean-pricing-droplets',
    'ERRORS': errors,
    'FRICTIONS_RAISED': frictions
}

print(json.dumps(result, indent=2))