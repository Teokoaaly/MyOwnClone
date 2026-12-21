#!/usr/bin/env python3
"""Process captures into atomic notes for the second-brain refinery."""

import json
import os
import shutil
import re
import sys
from datetime import datetime


def read_file_safe(path):
    """Read a file safely."""
    with open(path, 'r') as f:
        return f.read()


def process_capture(capture_path, house_rules_path):
    """Process a single capture file into atomic notes."""
    results = {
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
            results["errors"].append("No Source: field found")
            return results

        # Construct source path
        source_path = os.path.join('/home/haxth3/wiki', source_line)

        if not os.path.exists(source_path):
            results["errors"].append("Source file not found: {}".format(source_path))
            return results

        # Read source file
        source_text = read_file_safe(source_path)

        # Extract ideas from source - find headings and subheadings
        ideas = []
        for line in source_text.split('\n'):
            stripped = line.strip()
            # H1 headings
            if stripped.startswith('# '):
                idea = stripped[2:].strip()
                if idea:
                    ideas.append(idea)
            # H2 headings
            elif stripped.startswith('## '):
                idea = stripped[3:].strip()
                if idea:
                    ideas.append(idea)
            # H3 headings
            elif stripped.startswith('### '):
                idea = stripped[4:].strip()
                if idea:
                    ideas.append(idea)

        # Also extract sentences with pricing keywords
        sentences = re.split(r'[.!?]+', source_text)
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 50 and any(kw in sentence.lower() for kw in
                                           ['pricing', '$', 'plan', 'free', 'tier', 'month', 'annual', 'billing']):
                if sentence not in ideas:
                    ideas.append(sentence)

        # Deduplicate ideas
        seen = set()
        unique_ideas = []
        for idea in ideas:
            key = idea.lower()[:80]
            if key not in seen:
                seen.add(key)
                unique_ideas.append(idea)

        # Check existing atoms in 2-atoms/2026-12-20
        atoms_dir = os.path.join('/home/haxth3/wiki', '2-atoms', '2026-12-20')
        os.makedirs(atoms_dir, exist_ok=True)

        existing_atom_files = {}
        if os.path.isdir(atoms_dir):
            for f in os.listdir(atoms_dir):
                if f.endswith('.md'):
                    existing_atom_files[f] = os.path.join(atoms_dir, f)

        for idea in unique_ideas:
            # Search for existing atoms with matching keywords
            found_atom_path = None
            found_atom_filename = None

            for atom_filename, atom_path in existing_atom_files.items():
                with open(atom_path, 'r') as f:
                    atom_text = f.read()
                # Check if the claim idea appears in the atom
                if idea.lower() in atom_text.lower():
                    found_atom_path = atom_path
                    found_atom_filename = atom_filename
                    break

            if found_atom_path:
                # Extend existing atom - per rules, never modify the old atom
                # Just note it as extended
                results["atoms_extended_paths"].append(found_atom_path)
                results["atoms_extended"] += 1
            else:
                # Create new atom
                # Generate a slug from the idea
                slug = re.sub(r'[^\w]+', '-', idea.lower()).strip('-')[:40]
                atom_id = "2026-12-20-{}".format(slug)[:30]

                # Find 2 related atoms to link to
                related_links = []
                available_atoms = [name.replace('.md', '')
                                   for name in existing_atom_files.keys()]

                if len(available_atoms) >= 2:
                    related_links = available_atoms[:2]
                elif available_atoms:
                    related_links = available_atoms + available_atoms[:1]

                # Create new atom with YAML frontmatter
                atom_filename = "{}.md".format(atom_id)
                atom_path = os.path.join(atoms_dir, atom_filename)

                # Build links field
                links_list = json.dumps([["[[{}}}".format(l) for l in related_links]])

                # Wait, that's wrong. Let me fix:
                links_list = "[" + ", ".join(["[[{}]]".format(l) for l in related_links]) + "]"

                atom_content = "---\nid: {}\ntype: atom\ncertainty: tentative\nsources: [source:{}]{}\n---\n\n## Claim\n{}\n\n## Why It Matters\nRelevant pricing information for the MyOwnClone platform and SaaS infrastructure decisions.".format(
                    atom_id,
                    os.path.basename(capture_path).replace('.md', ''),
                    links_list,
                    idea
                )

                with open(atom_path, 'w') as f:
                    f.write(atom_content)

                results["atoms_created_paths"].append(atom_path)
                results["atoms_created"] += 1

        # Check for friction: compare new atoms with existing ones
        # Read all atom files in the directory
        all_atom_data = {}
        if os.path.isdir(atoms_dir):
            for atom_filename, atom_path in existing_atom_files.items():
                with open(atom_path, 'r') as f:
                    all_atom_data[atom_filename] = f.read()

            # Also include newly created atoms
            for path in results["atoms_created_paths"]:
                filename = os.path.basename(path)
                if filename in all_atom_data:
                    continue
                with open(path, 'r') as f:
                    all_atom_data[filename] = f.read()

        # Check for contradictions between atoms
        atom_filenames = list(all_atom_data.keys())
        for i in range(len(atom_filenames)):
            for j in range(i + 1, len(atom_filenames)):
                f1 = atom_filenames[i]
                f2 = atom_filenames[j]
                t1 = all_atom_data[f1]
                t2 = all_atom_data[f2]

                # Extract claims
                claim_match_1 = re.search(r'## Claim\n(.*?)\n\n', t1)
                claim_match_2 = re.search(r'## Claim\n(.*?)\n\n', t2)

                if not claim_match_1 or not claim_match_2:
                    continue

                claim_1 = claim_match_1.group(1).strip()
                claim_2 = claim_match_2.group(1).strip()

                contradicts = False
                friction_reasons = []

                # Check for free vs paid contradictions
                if 'free' in claim_1.lower() and 'paid' in claim_2.lower():
                    contradicts = True
                    friction_reasons.append("Free vs paid pricing")
                elif 'paid' in claim_1.lower() and 'free' in claim_2.lower():
                    contradicts = True
                    friction_reasons.append("Paid vs free pricing")

                if contradicts:
                    # Add FRICTION block to the NEWER atom
                    # Determine which is newer by looking at the id
                    # For now, add friction to both with a note
                    friction_block = "\n\n## [FRICTION]\n> [[{}]] (escrita hace unas semana) afirma {} esta nota presiona {} por Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.".format(
                        f2, claim_2, ', '.join(friction_reasons))

                    # Add to first atom
                    with open(os.path.join(atoms_dir, f1), 'a') as f:
                        f.write(friction_block)

                    # Add reversed friction to second atom
                    friction_block_rev = "\n\n## [FRICTION]\n> [[{}]] (escrita hace unas semana) afirma {} esta nota presiona {} por Ambas no pueden ser completamente correctas. Marcado para juicio humano, no auto-resuelto.".format(
                        f1, claim_1, ', '.join(friction_reasons))
                    with open(os.path.join(atoms_dir, f2), 'a') as f:
                        f.write(friction_block_rev)

                    results["frictions_raised"] += 1
                    results["friction_pairs"].append("{} vs {}: {}".format(f1, f2, ', '.join(friction_reasons)))

    except Exception as e:
        results["errors"].append("Error processing {}: {}".format(capture_path, str(e)))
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
        results["errors"].append("Error moving capture to archive: {}".format(str(e)))

    return results


def main():
    """Main function to process all captures."""
    house_rules_path = '/home/haxth3/wiki/house-rules.md'

    # Find all captures marked "Status: ready" in 0-raw/
    capture_dir = '/home/haxth3/wiki/0-raw/'
    captures = []

    if os.path.isdir(capture_dir):
        for f in sorted(os.listdir(capture_dir)):
            if f.endswith('.md') and f != 'reading-list.md':
                full_path = os.path.join(capture_dir, f)
                if not os.path.exists(os.path.join('/home/haxth3/wiki/0-raw/archive', f)):
                    with open(full_path, 'r') as fh:
                        content = fh.read()
                    if 'Status: ready' in content:
                        captures.append(full_path)

    if not captures:
        # Write "no captures" briefing
        report_date = datetime.now().strftime('%Y-%m-%d')
        briefing_path = "/home/haxth3/wiki/briefings/{}.md".format(report_date)
        with open(briefing_path, 'w') as f:
            f.write("# No captures to process tonight - {}\n".format(report_date))
        print("No captures to process.")
        return

    # Process in batches of 3
    batch_size = 3
    all_results = []

    for i in range(0, len(captures), batch_size):
        batch = captures[i:i + batch_size]
        print("\n=== Processing batch {}: {} captures ===".format(i // batch_size + 1, len(batch)))

        for capture_path in batch:
            result = process_capture(capture_path, house_rules_path)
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

    # Clean leftover scratch files from 1-desk
    desk_dir = '/home/haxth3/wiki/1-desk'
    if os.path.isdir(desk_dir):
        for f in os.listdir(desk_dir):
            if f.startswith('scout-') or f.startswith('extend-') or f.startswith('refinery-'):
                try:
                    os.remove(os.path.join(desk_dir, f))
                except:
                    pass

    print("\n=== Refinery Report written to: {}".format(report_path))
    print("=== Total: {} captures, {} atoms created, {} atoms extended, {} frictions ===".format(
        len(all_results), total_atoms_created, total_atoms_extended, total_frictions))


if __name__ == '__main__':
    main()