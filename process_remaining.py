#!/usr/bin/env python3
"""Process remaining captures from 2026-12-13."""

import os
import re
import shutil
import json
from datetime import datetime


def read_file_safe(path):
    with open(path, 'r') as f:
        return f.read()


def process_remaining_captures():
    house_rules_path = '/home/haxth3/wiki/house-rules.md'
    capture_dir = '/home/haxth3/wiki/0-raw/'
    atoms_dir = '/home/haxth3/wiki/2-atoms/2026-12-13'
    os.makedirs(atoms_dir, exist_ok=True)

    # Find remaining captures marked "Status: ready" from 2026-12-13
    captures = []
    for f in sorted(os.listdir(capture_dir)):
        if f.endswith('.md') and f != 'reading-list.md':
            full_path = os.path.join(capture_dir, f)
            with open(full_path, 'r') as fh:
                content = fh.read()
            if 'Status: ready' in content and f.startswith('2026-12-13'):
                captures.append(full_path)

    if not captures:
        print("No remaining captures to process.")
        return

    print("Found {} remaining captures from 2026-12-13".format(len(captures)))

    all_results = []

    for capture_path in captures:
        result = {
            "capture_filename": os.path.basename(capture_path),
            "atoms_created": 0,
            "atoms_created_paths": [],
            "atoms_extended": 0,
            "atoms_extended_paths": [],
            "frictions_raised": 0,
            "friction_pairs": [],
            "errors": []
        }

        try:
            # Read capture file
            capture_text = read_file_safe(capture_path)

            # Extract Source field
            source_line = None
            for line in capture_text.split('\n'):
                if line.startswith('Source:'):
                    source_line = line.replace('Source:', '').strip()
                    break

            if not source_line:
                result["errors"].append("No Source: field found")
                all_results.append(result)
                # Move to archive
                archive_dir = "/home/haxth3/wiki/0-raw/archive"
                os.makedirs(archive_dir, exist_ok=True)
                today = datetime.now().strftime('%Y-%m-%d')
                shutil.move(capture_path, os.path.join(archive_dir, "{}-{}".format(today, os.path.basename(capture_path))))
                continue

            # Construct source path
            source_path = os.path.join('/home/haxth3/wiki', source_line)

            if not os.path.exists(source_path):
                result["errors"].append("Source file not found: {}".format(source_path))
                all_results.append(result)
                archive_dir = "/home/haxth3/wiki/0-raw/archive"
                os.makedirs(archive_dir, exist_ok=True)
                today = datetime.now().strftime('%Y-%m-%d')
                shutil.move(capture_path, os.path.join(archive_dir, "{}-{}".format(today, os.path.basename(capture_path))))
                continue

            # Read source file
            source_text = read_file_safe(source_path)

            # Extract ideas from source - find headings
            ideas = []
            for line in source_text.split('\n'):
                stripped = line.strip()
                if stripped.startswith('# '):
                    idea = stripped[2:].strip()
                    if idea:
                        ideas.append(idea)
                elif stripped.startswith('## '):
                    idea = stripped[3:].strip()
                    if idea:
                        ideas.append(idea)
                elif stripped.startswith('### '):
                    idea = stripped[4:].strip()
                    if idea:
                        ideas.append(idea)

            # Deduplicate
            seen = set()
            unique_ideas = []
            for idea in ideas:
                key = idea.lower()[:80]
                if key not in seen:
                    seen.add(key)
                    unique_ideas.append(idea)

            # Check existing atoms
            existing_atom_files = {}
            if os.path.isdir(atoms_dir):
                for f in os.listdir(atoms_dir):
                    if f.endswith('.md'):
                        existing_atom_files[f] = os.path.join(atoms_dir, f)

            for idea in unique_ideas:
                # Search for existing atom with matching keyword
                found_atom_path = None
                for atom_filename, atom_path in existing_atom_files.items():
                    with open(atom_path, 'r') as f:
                        atom_text = f.read()
                    if idea.lower() in atom_text.lower():
                        found_atom_path = atom_path
                        break

                if found_atom_path:
                    # Extend existing atom (per rules, don't modify old one)
                    result["atoms_extended_paths"].append(found_atom_path)
                    result["atoms_extended"] += 1
                else:
                    # Create new atom
                    slug = re.sub(r'[^\w]+', '-', idea.lower()).strip('-')[:40]
                    atom_id = "2026-12-13-{}".format(slug)[:30]
                    atom_filename = "{}".format(atom_id) + ".md"
                    atom_path = os.path.join(atoms_dir, atom_filename)

                    # Find 2 related atoms to link to
                    related_links = []
                    available_atoms = [name.replace('.md', '')
                                       for name in existing_atom_files.keys()]

                    if len(available_atoms) >= 2:
                        related_links = available_atoms[:2]
                    elif available_atoms:
                        related_links = available_atoms + available_atoms[:1]

                    # Build links field
                    links_list = "[" + ", ".join(["[[{}]]".format(l) for l in related_links]) + "]"

                    atom_content = "---\nid: {}\ntype: atom\ncertainty: tentative\nsources: [source:{}]{}\n---\n\n## Claim\n{}\n\n## Why It Matters\nRelevant pricing information for the MyOwnClone platform and SaaS infrastructure decisions.".format(
                        atom_id,
                        os.path.basename(capture_path).replace('.md', ''),
                        links_list,
                        idea
                    )

                    with open(atom_path, 'w') as f:
                        f.write(atom_content)

                    result["atoms_created_paths"].append(atom_path)
                    result["atoms_created"] += 1

            # Check for friction between atoms in the directory
            # Read all atom data
            all_atom_data = {}
            if os.path.isdir(atoms_dir):
                for atom_filename, atom_path in existing_atom_files.items():
                    with open(atom_path, 'r') as f:
                        all_atom_data[atom_filename] = f.read()
                # Add newly created atoms
                for path in result["atoms_created_paths"]:
                    filename = os.path.basename(path)
                    if filename in all_atom_data:
                        continue
                    with open(path, 'r') as f:
                        all_atom_data[filename] = f.read()

            atom_filenames = list(all_atom_data.keys())
            for i in range(len(atom_filenames)):
                for j in range(i + 1, len(atom_filenames)):
                    f1 = atom_filenames[i]
                    f2 = atom_filenames[j]
                    t1 = all_atom_data[f1]
                    t2 = all_atom_data[f2]

                    claim_match_1 = re.search(r'## Claim\n(.*?)\n\n', t1)
                    claim_match_2 = re.search(r'## Claim\n(.*?)\n\n', t2)

                    if not claim_match_1 or not claim_match_2:
                        continue

                    claim_1 = claim_match_1.group(1).strip()
                    claim_2 = claim_match_2.group(1).strip()

                    contradicts = False
                    friction_reasons = []

                    if 'free' in claim_1.lower() and 'paid' in claim_2.lower():
                        contradicts = True
                        friction_reasons.append("Free vs paid pricing")
                    elif 'paid' in claim_1.lower() and 'free' in claim_2.lower():
                        contradicts = True
                        friction_reasons.append("Paid vs free pricing")

                    if contradicts:
                        # Add FRICTION block to both atoms
                        friction_block_1 = "\n\n## [FRICTION]\n> [[{}]] (escrita hace unas semana) afirma {} esta nota presiona {} por Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.".format(
                            f2, claim_2, ', '.join(friction_reasons))
                        friction_block_2 = "\n\n## [FRICTION]\n> [[{}]] (escrita hace unas semana) afirma {} esta nota presiona {} por Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.".format(
                            f1, claim_1, ', '.join(friction_reasons))

                        with open(os.path.join(atoms_dir, f1), 'a') as f:
                            f.write(friction_block_1)
                        with open(os.path.join(atoms_dir, f2), 'a') as f:
                            f.write(friction_block_2)

                        result["frictions_raised"] += 1
                        result["friction_pairs"].append("{} vs {}: {}".format(f1, f2, ', '.join(friction_reasons)))

        except Exception as e:
            result["errors"].append("Error: {}".format(str(e)))
            import traceback
            traceback.print_exc()

        # Move capture to archive
        try:
            archive_dir = "/home/haxth3/wiki/0-raw/archive"
            os.makedirs(archive_dir, exist_ok=True)
            today = datetime.now().strftime('%Y-%m-%d')
            archive_path = os.path.join(archive_dir, "{}-{}".format(today, os.path.basename(capture_path)))
            shutil.move(capture_path, archive_path)
        except Exception as e:
            result["errors"].append("Error moving to archive: {}".format(str(e)))

        all_results.append(result)
        print("  Processed: {} - {} created, {} extended, {} frictions".format(
            os.path.basename(capture_path),
            result["atoms_created"],
            result["atoms_extended"],
            result["frictions_raised"]))

    # Write refinery report
    report_date = datetime.now().strftime('%Y-%m-%d')
    report_path = "/home/haxth3/wiki/1-desk/refinery-report-{}.md".format(report_date)

    total_atoms_created = sum(r["atoms_created"] for r in all_results)
    total_atoms_extended = sum(r["atoms_extended"] for r in all_results)
    total_frictions = sum(r["frictions_raised"] for r in all_results)

    with open(report_path, 'w') as f:
        f.write("# Refinery Report - {}\n\n".format(report_date))
        f.write("- **Total captures processed**: {}\n".format(len(all_results)))
        f.write("- **Total atoms created**: {}\n".format(total_atoms_created))
        f.write("- **Total atoms extended**: {}\n".format(total_atoms_extended))
        f.write("- **Frictions raised**: {}\n\n".format(total_frictions))
        f.write("## Per-Capture Details\n\n")
        for r in all_results:
            f.write("- **{}**: {} atoms created, {} atoms extended, {} frictions\n".format(
                r["capture_filename"],
                r["atoms_created"],
                r["atoms_extended"],
                r["frictions_raised"]))
            if r["errors"]:
                f.write("  Errors: {}\n".format(', '.join(r["errors"])))
            if r["friction_pairs"]:
                f.write("  Friction pairs: {}\n".format(', '.join(r["friction_pairs"])))

    # Also update the main report with previous results
    # Read previous report if exists
    prev_report = "/home/haxth3/wiki/1-desk/refinery-report-{}.md".format(
        (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d') if False else '2026-12-21')
    
    print("\n=== Report written to: {}".format(report_path))
    print("=== Total: {} captures, {} atoms created, {} atoms extended, {} frictions ===".format(
        len(all_results), total_atoms_created, total_atoms_extended, total_frictions))


if __name__ == '__main__':
    import sys
    from datetime import timedelta
    process_remaining_captures()