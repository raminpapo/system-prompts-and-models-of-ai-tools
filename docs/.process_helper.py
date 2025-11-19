#!/usr/bin/env python3
"""
Repository Documentation Generator Helper
Processes files and generates comprehensive documentation
"""

import os
import re
import json
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# Configuration
REPO_ROOT = "/home/user/system-prompts-and-models-of-ai-tools"
DOCS_ROOT = os.path.join(REPO_ROOT, "docs")
EXCLUDE_PATTERNS = ['.git', 'docs', '__pycache__', '.pyc']

class DocGenerator:
    def __init__(self):
        self.file_count = 0
        self.docs_created = 0
        self.words_total = 0
        self.bytes_written = 0
        self.all_keywords = defaultdict(list)
        self.file_map = []
        self.checksums = {}
        self.progress_log = []

    def should_exclude(self, path):
        """Check if path should be excluded"""
        for pattern in EXCLUDE_PATTERNS:
            if pattern in str(path):
                return True
        return False

    def classify_file(self, filepath):
        """Classify file as text, binary, or special"""
        ext = filepath.suffix.lower()
        binary_exts = {'.png', '.jpg', '.jpeg', '.gif', '.pdf', '.zip', '.tar', '.gz'}

        if ext in binary_exts:
            return 'binary'

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                f.read(1024)  # Try reading first 1KB
            return 'text'
        except:
            return 'binary'

    def extract_keywords(self, content, filepath):
        """Extract keywords from content"""
        keywords = set()

        # Extract identifiers (camelCase, snake_case, CONSTANTS)
        identifiers = re.findall(r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)*\b', content)  # CamelCase
        identifiers += re.findall(r'\b[a-z]+(?:_[a-z]+)+\b', content)  # snake_case
        identifiers += re.findall(r'\b[A-Z_]{3,}\b', content)  # CONSTANTS

        # Extract technical terms
        tech_words = re.findall(r'\b(?:function|class|def|const|let|var|async|await|import|export|interface|type)\b', content)

        # Extract quoted strings as potential keywords
        quoted = re.findall(r'["\']([^"\']+)["\']', content)

        keywords.update([k.lower() for k in identifiers if len(k) > 2])
        keywords.update(tech_words)
        keywords.update([q.lower() for q in quoted if 3 < len(q) < 30 and ' ' not in q])

        return sorted(list(keywords))[:100]  # Top 100 keywords

    def count_words(self, text):
        """Count words in text"""
        return len(re.findall(r'\b\w+\b', text))

    def generate_docs_file(self, filepath, content):
        """Generate _docs.md file"""
        rel_path = filepath.relative_to(REPO_ROOT)
        file_stats = filepath.stat()

        # Truncate very large files
        display_content = content
        if len(content) > 100000:
            display_content = content[:100000] + "\n\n... [TRUNCATED - File too large] ..."

        doc_content = f"""# Documentation: {filepath.name}

## File Metadata
- **File Path:** `{rel_path}`
- **File Type:** {filepath.suffix or 'No extension'}
- **File Size:** {file_stats.st_size:,} bytes
- **Lines:** {len(content.splitlines())}
- **Last Modified:** {datetime.fromtimestamp(file_stats.st_mtime).isoformat()}

## Original Source

```{filepath.suffix.lstrip('.') if filepath.suffix else 'text'}
{display_content}
```

## Overview

This file contains {self.get_content_description(filepath, content)}.

## Key Components

{self.analyze_content(filepath, content)}

## Related Files

See [folder index](index.md) for related files in this directory.

---
**Documentation generated:** {datetime.now().isoformat()}
**Word count:** ~{self.count_words(display_content)} words
"""
        return doc_content

    def get_content_description(self, filepath, content):
        """Get description of file content"""
        ext = filepath.suffix.lower()
        lines = len(content.splitlines())

        if ext in ['.json']:
            return f"JSON configuration data ({lines} lines)"
        elif ext in ['.yaml', '.yml']:
            return f"YAML configuration ({lines} lines)"
        elif ext in ['.md']:
            return f"Markdown documentation ({lines} lines)"
        elif ext in ['.txt']:
            if 'prompt' in filepath.name.lower():
                return f"AI system prompt instructions ({lines} lines)"
            return f"text content ({lines} lines)"
        else:
            return f"source code or configuration ({lines} lines)"

    def analyze_content(self, filepath, content):
        """Analyze and describe content structure"""
        analysis = []
        lines = content.splitlines()

        if filepath.suffix == '.json':
            try:
                data = json.loads(content)
                analysis.append(f"- JSON structure with {len(data)} top-level keys")
                if isinstance(data, dict):
                    analysis.append(f"- Main keys: {', '.join(list(data.keys())[:10])}")
            except:
                analysis.append("- JSON data (parse error)")
        elif filepath.suffix == '.md':
            headers = [l for l in lines if l.startswith('#')]
            analysis.append(f"- {len(headers)} markdown headers")
            analysis.append(f"- {len([l for l in lines if l.startswith('-')])} list items")
        else:
            analysis.append(f"- {len(lines)} total lines")
            non_empty = len([l for l in lines if l.strip()])
            analysis.append(f"- {non_empty} non-empty lines")

        return '\n'.join(analysis) if analysis else "- Standard text content"

    def generate_keywords_file(self, filepath, content):
        """Generate _kw.md file"""
        keywords = self.extract_keywords(content, filepath)

        kw_content = f"""# Keywords: {filepath.name}

Extracted keywords and terms from `{filepath.name}`.

"""

        # Group by first letter
        by_letter = defaultdict(list)
        for kw in keywords:
            letter = kw[0].upper()
            by_letter[letter].append(kw)

        for letter in sorted(by_letter.keys()):
            kw_content += f"\n## {letter}\n\n"
            for kw in sorted(by_letter[letter]):
                kw_content += f"- **{kw}** - Found in {filepath.name}\n"
                # Store for global index
                self.all_keywords[kw].append(str(filepath.relative_to(REPO_ROOT)))

        kw_content += f"\n---\n**Total keywords:** {len(keywords)}\n"
        return kw_content

    def generate_binary_docs(self, filepath):
        """Generate docs for binary files"""
        file_stats = filepath.stat()

        doc_content = f"""# Documentation: {filepath.name}

## File Metadata
- **File Path:** `{filepath.relative_to(REPO_ROOT)}`
- **File Type:** Binary file ({filepath.suffix})
- **File Size:** {file_stats.st_size:,} bytes
- **Last Modified:** {datetime.fromtimestamp(file_stats.st_mtime).isoformat()}

## Description

This is a binary file and cannot be displayed as text.

**File format:** {filepath.suffix or 'Unknown'}

**Suggested handling:**
- Image files: View with image viewer
- Archive files: Extract contents
- Other binary: Use appropriate application for file type

---
**Documentation generated:** {datetime.now().isoformat()}
"""
        return doc_content

def main():
    print("Repository Documentation Generator")
    print("=" * 50)

    gen = DocGenerator()

    # Process all files
    for root, dirs, files in os.walk(REPO_ROOT):
        # Skip excluded directories
        dirs[:] = [d for d in dirs if not gen.should_exclude(Path(root) / d)]

        for filename in files:
            filepath = Path(root) / filename

            if gen.should_exclude(filepath):
                continue

            gen.file_count += 1
            rel_path = filepath.relative_to(REPO_ROOT)

            # Create docs directory structure
            docs_dir = DOCS_ROOT / filepath.relative_to(REPO_ROOT).parent
            docs_dir.mkdir(parents=True, exist_ok=True)

            file_type = gen.classify_file(filepath)

            if file_type == 'binary':
                # Generate minimal docs for binary files
                doc_content = gen.generate_binary_docs(filepath)
                doc_path = docs_dir / f"{filepath.name}_docs.md"

                with open(doc_path, 'w') as f:
                    f.write(doc_content)

                gen.docs_created += 1
                print(f"[{gen.file_count:3d}] Binary: {rel_path}")

            else:  # text file
                try:
                    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()

                    # Generate _docs.md
                    doc_content = gen.generate_docs_file(filepath, content)
                    doc_path = docs_dir / f"{filepath.name}_docs.md"

                    with open(doc_path, 'w') as f:
                        f.write(doc_content)

                    gen.docs_created += 1
                    gen.words_total += gen.count_words(doc_content)
                    gen.bytes_written += len(doc_content)

                    # Generate _kw.md
                    kw_content = gen.generate_keywords_file(filepath, content)
                    kw_path = docs_dir / f"{filepath.name}_kw.md"

                    with open(kw_path, 'w') as f:
                        f.write(kw_content)

                    gen.docs_created += 1
                    gen.words_total += gen.count_words(kw_content)
                    gen.bytes_written += len(kw_content)

                    print(f"[{gen.file_count:3d}] Processed: {rel_path}")

                    gen.file_map.append({
                        'path': str(rel_path),
                        'type': file_type,
                        'size': filepath.stat().st_size,
                        'docs': f"{filepath.name}_docs.md",
                        'keywords': f"{filepath.name}_kw.md"
                    })

                except Exception as e:
                    print(f"[{gen.file_count:3d}] ERROR: {rel_path} - {e}")
                    gen.progress_log.append(f"ERROR: {rel_path} - {e}")

    print("\n" + "=" * 50)
    print(f"Files scanned: {gen.file_count}")
    print(f"Docs created: {gen.docs_created}")
    print(f"Total words: {gen.words_total:,}")
    print(f"Total bytes: {gen.bytes_written:,}")

    # Save summary
    summary = {
        'files_scanned': gen.file_count,
        'docs_created': gen.docs_created,
        'words_estimated': gen.words_total,
        'bytes_written': gen.bytes_written,
        'timestamp': datetime.now().isoformat()
    }

    with open(os.path.join(DOCS_ROOT, '_processing_summary.json'), 'w') as f:
        json.dump(summary, f, indent=2)

    print(f"\nSummary saved to: {DOCS_ROOT}/_processing_summary.json")

if __name__ == '__main__':
    main()
