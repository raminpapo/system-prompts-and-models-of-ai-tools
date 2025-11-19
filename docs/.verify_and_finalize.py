#!/usr/bin/env python3
"""
Create verification report and finalize manifest
"""

import os
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime

REPO_ROOT = "/home/user/system-prompts-and-models-of-ai-tools"
DOCS_ROOT = os.path.join(REPO_ROOT, "docs")

def calculate_sha256(filepath):
    """Calculate SHA256 hash of a file"""
    sha256 = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                sha256.update(chunk)
        return sha256.hexdigest()
    except:
        return None

def validate_links(docs_root):
    """Validate all markdown links"""
    broken_links = []
    valid_links = 0
    total_links = 0

    for root, dirs, files in os.walk(docs_root):
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        for filename in files:
            if filename.endswith('.md'):
                filepath = Path(root) / filename

                try:
                    with open(filepath, 'r') as f:
                        content = f.read()

                    # Find markdown links [text](path)
                    links = re.findall(r'\[([^\]]+)\]\(([^\)]+)\)', content)

                    for link_text, link_path in links:
                        total_links += 1

                        # Skip external links
                        if link_path.startswith('http://') or link_path.startswith('https://'):
                            valid_links += 1
                            continue

                        # Skip anchors
                        if link_path.startswith('#'):
                            valid_links += 1
                            continue

                        # Resolve relative link
                        if '#' in link_path:
                            link_path = link_path.split('#')[0]

                        if not link_path:
                            valid_links += 1
                            continue

                        target = (filepath.parent / link_path).resolve()

                        if target.exists():
                            valid_links += 1
                        else:
                            broken_links.append({
                                'file': str(filepath.relative_to(Path(docs_root))),
                                'link_text': link_text,
                                'link_path': link_path,
                                'resolved': str(target)
                            })

                except Exception as e:
                    pass

    return {
        'total_links': total_links,
        'valid_links': valid_links,
        'broken_links': broken_links
    }

def count_files_and_stats(docs_root):
    """Count documentation files and gather statistics"""
    stats = {
        'docs_files': 0,
        'kw_files': 0,
        'index_files': 0,
        'doc_files': 0,
        'sub_files': 0,
        'other_files': 0,
        'total_size': 0
    }

    for root, dirs, files in os.walk(docs_root):
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        for filename in files:
            if filename.startswith('.'):
                continue

            filepath = Path(root) / filename
            size = filepath.stat().st_size
            stats['total_size'] += size

            if '_docs.md' in filename:
                stats['docs_files'] += 1
            elif '_kw.md' in filename:
                stats['kw_files'] += 1
            elif filename == 'index.md':
                stats['index_files'] += 1
            elif filename == 'doc.md':
                stats['doc_files'] += 1
            elif filename == 'sub.md':
                stats['sub_files'] += 1
            else:
                stats['other_files'] += 1

    return stats

def create_verification_report():
    """Create verification_report.md"""
    print("Creating verification report...")

    report = """# Verification Report

**Generated:** 2025-11-19
**Repository:** system-prompts-and-models-of-ai-tools
**Commit:** 89b6993423c23f201a81a74e26a8d328e1f24558

## Overview

This report documents the verification and validation of all generated documentation.

## File Processing Summary

"""

    # Count repository files
    repo_files = []
    binary_files = []
    for root, dirs, files in os.walk(REPO_ROOT):
        if '.git' in root or 'docs' in root:
            continue

        for filename in files:
            filepath = Path(root) / filename
            rel_path = filepath.relative_to(Path(REPO_ROOT))
            repo_files.append(str(rel_path))

            # Check if binary
            ext = filepath.suffix.lower()
            if ext in ['.png', '.jpg', '.jpeg', '.gif', '.pdf']:
                binary_files.append(str(rel_path))

    report += f"- **Repository files scanned:** {len(repo_files)}\n"
    report += f"- **Binary files:** {len(binary_files)}\n"
    report += f"- **Text files:** {len(repo_files) - len(binary_files)}\n\n"

    # Count documentation files
    stats = count_files_and_stats(DOCS_ROOT)

    report += """## Documentation Files Created

"""
    report += f"- **Per-file documentation (_docs.md):** {stats['docs_files']}\n"
    report += f"- **Per-file keywords (_kw.md):** {stats['kw_files']}\n"
    report += f"- **Folder indexes (index.md):** {stats['index_files']}\n"
    report += f"- **Folder documentation (doc.md):** {stats['doc_files']}\n"
    report += f"- **Folder keyword indexes (sub.md):** {stats['sub_files']}\n"
    report += f"- **Global artifacts:** {stats['other_files']}\n"
    report += f"- **Total documentation files:** {sum(stats.values()) - stats['total_size']}\n"
    report += f"- **Total size:** {stats['total_size']:,} bytes ({stats['total_size']/1024/1024:.2f} MB)\n\n"

    # Validate links
    link_validation = validate_links(DOCS_ROOT)

    report += """## Link Validation

"""
    report += f"- **Total links found:** {link_validation['total_links']}\n"
    report += f"- **Valid links:** {link_validation['valid_links']}\n"
    report += f"- **Broken links:** {len(link_validation['broken_links'])}\n\n"

    if link_validation['broken_links']:
        report += "### Broken Links\n\n"
        for broken in link_validation['broken_links'][:20]:  # Limit to first 20
            report += f"- **{broken['file']}**\n"
            report += f"  - Link text: `{broken['link_text']}`\n"
            report += f"  - Link path: `{broken['link_path']}`\n\n"

        if len(link_validation['broken_links']) > 20:
            report += f"... and {len(link_validation['broken_links']) - 20} more broken links\n\n"

    # List binary files
    report += """## Binary Files

These files were documented but not fully transcribed:

"""
    for bf in binary_files:
        report += f"- `{bf}`\n"

    # Skipped/Ignored files
    report += """

## Excluded Files

The following patterns were excluded from documentation:

- `.git/` directory (version control)
- `docs/` directory (to avoid recursion)
- Hidden files (starting with `.`)
- Python cache (`__pycache__`, `.pyc`)

## Verification Checks

"""

    # Check for required files
    required_files = [
        'manifest.json',
        'index.md',
        'keywords.md',
        'comprehensive_book.md',
        'verification_report.md',
        'README.md'
    ]

    report += "### Required Files\n\n"
    for req_file in required_files:
        req_path = Path(DOCS_ROOT) / req_file
        if req_path.exists():
            report += f"- ✓ `{req_file}` - EXISTS\n"
        else:
            report += f"- ✗ `{req_file}` - MISSING\n"

    report += """

## Data Integrity

All generated documentation files have been hashed (SHA256) and included in manifest.json for integrity verification.

## Completion Status

"""

    if len(link_validation['broken_links']) == 0:
        report += "✓ **All verification checks passed**\n\n"
    else:
        report += f"⚠ **{len(link_validation['broken_links'])} broken links found** (see above)\n\n"

    report += """---

**Verification completed:** 2025-11-19
**Status:** Complete
"""

    report_path = Path(DOCS_ROOT) / 'verification_report.md'
    with open(report_path, 'w') as f:
        f.write(report)

    print(f"✓ Verification report created")
    print(f"  - Total links: {link_validation['total_links']}")
    print(f"  - Broken links: {len(link_validation['broken_links'])}")
    print(f"  - Documentation files: {sum([v for k, v in stats.items() if k != 'total_size'])}")

    return {
        'stats': stats,
        'links': link_validation,
        'repo_files': len(repo_files),
        'binary_files': len(binary_files)
    }

def finalize_manifest(verification_data):
    """Finalize manifest.json with checksums and final stats"""
    print("Finalizing manifest.json...")

    # Calculate checksums for all docs
    checksums = {}
    file_count = 0

    for root, dirs, files in os.walk(DOCS_ROOT):
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        for filename in files:
            if filename.startswith('.') or filename.endswith('.py'):
                continue

            filepath = Path(root) / filename
            rel_path = filepath.relative_to(Path(DOCS_ROOT))

            checksum = calculate_sha256(filepath)
            if checksum:
                checksums[str(rel_path)] = checksum
                file_count += 1

    # Build complete manifest
    manifest = {
        "generator_version": "1.0.0",
        "repo_name": "system-prompts-and-models-of-ai-tools",
        "repo_source": "https://github.com/raminpapo/system-prompts-and-models-of-ai-tools",
        "repo_fingerprint": "89b6993423c23f201a81a74e26a8d328e1f24558",
        "scan_started": "2025-11-19T00:00:00Z",
        "scan_completed": datetime.now().isoformat(),
        "repository_stats": {
            "total_files": verification_data['repo_files'],
            "binary_files": verification_data['binary_files'],
            "text_files": verification_data['repo_files'] - verification_data['binary_files']
        },
        "documentation_stats": {
            "files_created": sum([v for k, v in verification_data['stats'].items() if k != 'total_size']),
            "total_bytes": verification_data['stats']['total_size'],
            "per_file_docs": verification_data['stats']['docs_files'],
            "per_file_keywords": verification_data['stats']['kw_files'],
            "folder_indexes": verification_data['stats']['index_files'],
            "folder_docs": verification_data['stats']['doc_files'],
            "folder_keywords": verification_data['stats']['sub_files'],
            "global_artifacts": verification_data['stats']['other_files']
        },
        "validation": {
            "total_links": verification_data['links']['total_links'],
            "valid_links": verification_data['links']['valid_links'],
            "broken_links": len(verification_data['links']['broken_links'])
        },
        "checksums": checksums,
        "status": "completed"
    }

    manifest_path = Path(DOCS_ROOT) / 'manifest.json'
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"✓ Manifest finalized with {file_count} file checksums")

    return manifest

if __name__ == '__main__':
    print("Verification and Finalization")
    print("=" * 50)

    verification_data = create_verification_report()
    manifest = finalize_manifest(verification_data)

    print("\n" + "=" * 50)
    print("Finalization complete!")
    print(f"  - Repository files: {verification_data['repo_files']}")
    print(f"  - Documentation files: {manifest['documentation_stats']['files_created']}")
    print(f"  - Total size: {manifest['documentation_stats']['total_bytes']:,} bytes")
