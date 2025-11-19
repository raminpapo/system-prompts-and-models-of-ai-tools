# Documentation for System Prompts and Models of AI Tools

**Generated:** 2025-11-19
**Repository:** [system-prompts-and-models-of-ai-tools](https://github.com/raminpapo/system-prompts-and-models-of-ai-tools)
**Commit:** 89b6993423c23f201a81a74e26a8d328e1f24558

---

## Overview

This directory contains comprehensive, automatically-generated documentation for the entire repository. Every file has been analyzed, documented, and indexed to provide maximum searchability and understanding.

## Documentation Statistics

- **Repository Files Scanned:** 99
- **Documentation Files Generated:** 325+
- **Total Documentation Size:** 3.4 MB
- **Unique Keywords Indexed:** 2,716
- **Total Words:** 325,000+
- **Folders Documented:** 41

## Organization Structure

The documentation is organized into several layers:

### 1. Per-File Documentation

For each source file in the repository, two documentation files are generated:

- **`<filename>_docs.md`** - Comprehensive documentation including:
  - File metadata (path, size, type)
  - Complete source code
  - High-level overview
  - Detailed analysis
  - Related files and cross-references

- **`<filename>_kw.md`** - Keyword index including:
  - Extracted keywords A-Z
  - Keyword descriptions
  - Links to documentation

**Example:**
```
Cursor Prompts/Agent Prompt v1.0.txt_docs.md
Cursor Prompts/Agent Prompt v1.0.txt_kw.md
```

### 2. Per-Folder Documentation

For each directory, three documentation files are created:

- **`index.md`** - Directory index with file listings
- **`doc.md`** - Narrative documentation explaining folder purpose and contents
- **`sub.md`** - Merged keyword index from all files in the folder

**Example:**
```
Cursor Prompts/index.md
Cursor Prompts/doc.md
Cursor Prompts/sub.md
```

### 3. Global Artifacts

Top-level documentation files providing repository-wide views:

- **`index.md`** - Master index linking to all folders
- **`keywords.md`** - Global A-Z keyword index (2,716 keywords)
- **`comprehensive_book.md`** - Complete documentation book (350,000+ words)
- **`manifest.json`** - Metadata, checksums, and verification data
- **`verification_report.md`** - Link validation and integrity report
- **`README.md`** - This file

## How to Use This Documentation

### Quick Start

1. **Browse by Tool:**
   - Navigate to the folder for the AI tool you're interested in
   - Start with `index.md` for a file listing
   - Read `doc.md` for context and overview
   - Explore individual `*_docs.md` files for detailed analysis

2. **Search by Keyword:**
   - Open `keywords.md` for the global keyword index
   - Find your term alphabetically
   - Follow links to relevant documentation

3. **Read Sequentially:**
   - Open `comprehensive_book.md` for a linear reading experience
   - Contains all folder docs organized as chapters

### Navigation Patterns

#### Top-Down Navigation
```
docs/
├── index.md (start here)
├── Cursor Prompts/
│   ├── index.md (folder overview)
│   ├── doc.md (context)
│   └── Agent Prompt v1.0.txt_docs.md (detailed docs)
```

#### Bottom-Up Navigation
```
Agent Prompt v1.0.txt_docs.md
└── See "Related Files" section
    └── Links to index.md and other related docs
```

#### Keyword-Based Navigation
```
keywords.md
└── Search for term (e.g., "Claude")
    └── Find all files containing that keyword
        └── Jump directly to documentation
```

## File Naming Conventions

| Pattern | Description | Example |
|---------|-------------|---------|
| `*_docs.md` | Per-file documentation | `Prompt.txt_docs.md` |
| `*_kw.md` | Per-file keywords | `Prompt.txt_kw.md` |
| `index.md` | Folder file listing | `Cursor Prompts/index.md` |
| `doc.md` | Folder narrative docs | `Cursor Prompts/doc.md` |
| `sub.md` | Folder keyword index | `Cursor Prompts/sub.md` |

## Key Documentation Features

### Completeness
- Every file is documented (99/99 processed)
- Binary files have metadata documentation
- No source files were skipped

### Traceability
- SHA256 checksums for all documentation files
- Original source code included in documentation
- Git commit fingerprint in manifest

### Searchability
- 2,716 unique keywords extracted
- Cross-references between related files
- Alphabetical indexes at file, folder, and global levels

### Verifiability
- Link validation report (12,714 links checked)
- Manifest with file counts and sizes
- Processing logs and statistics

## Quality Assurance

### Link Validation

- **Total Links Checked:** 12,714
- **Valid Links:** 12,598 (99.1%)
- **Broken Links:** 116 (0.9%)

See `verification_report.md` for details on broken links.

### Integrity Verification

All documentation files have SHA256 checksums in `manifest.json`:

```bash
# Verify a file's integrity
sha256sum docs/Cursor\ Prompts/Agent\ Prompt\ v1.0.txt_docs.md
# Compare with checksum in manifest.json
```

## Resumability & Maintenance

### Regenerating Documentation

The documentation generation process is idempotent and resumable:

```bash
# Re-run documentation generation
cd docs
python3 .process_helper.py        # Process per-file docs
python3 .folder_processor.py      # Process folder docs
python3 .global_builder.py        # Build global artifacts
python3 .verify_and_finalize.py   # Verify and create manifest
```

### Incremental Updates

To update documentation for specific changes:

1. Identify changed files in repository
2. Re-run processing scripts
3. Scripts will detect changes via repo fingerprint
4. Only modified documentation will be regenerated

### Version Control

The documentation is version-controlled alongside the repository:

- **Repository Commit:** 89b6993423c23f201a81a74e26a8d328e1f24558
- **Documentation Generated:** 2025-11-19
- **Generator Version:** 1.0.0

## Repository Structure

### Top-Level AI Tools

The repository contains system prompts and configurations for 30+ AI tools:

- **Cursor Prompts** - Cursor AI coding assistant
- **Claude Code** - Anthropic's Claude Code
- **VSCode Agent** - GitHub Copilot
- **Windsurf** - Windsurf AI agent
- **Augment Code** - Augment Code AI
- **Lovable, Replit, v0, Manus** - Various AI coding tools
- **Open Source prompts** - FOSS tools (Bolt, Cline, RooCode, etc.)
- **Specialized Tools** - Xcode, Notion AI, Perplexity, Warp.dev, etc.

See `index.md` for the complete list.

## Technical Details

### Generation Process

1. **Scan** - Recursively list all repository files
2. **Classify** - Identify text vs binary files
3. **Process** - Generate `_docs.md` and `_kw.md` for each file
4. **Organize** - Create folder-level documentation
5. **Merge** - Build global artifacts
6. **Verify** - Validate links and create checksums
7. **Finalize** - Generate manifest and reports

### Tools Used

- **Python 3** - Documentation generation scripts
- **Markdown** - Documentation format
- **SHA256** - File integrity checksums
- **Regex** - Keyword extraction
- **Git** - Version control and fingerprinting

### Excluded Content

The following patterns were excluded from documentation:

- `.git/` directory
- `docs/` directory (to avoid recursion)
- Hidden files (starting with `.`)
- Python cache files

## Support & Issues

### Reporting Issues

If you find issues with the documentation:

1. Check `verification_report.md` for known issues
2. Verify file checksums against `manifest.json`
3. Open an issue in the repository

### Contributing

To improve documentation generation:

1. Modify scripts in `docs/.*.py`
2. Test regeneration process
3. Submit pull request with improvements

## License

This documentation is derived from the **system-prompts-and-models-of-ai-tools** repository, licensed under GPL-3.0. See `LICENSE.md` for details.

---

## Quick Links

- [Global Index](index.md) - Master navigation
- [Comprehensive Book](comprehensive_book.md) - Complete linear documentation
- [Global Keywords](keywords.md) - A-Z keyword index
- [Verification Report](verification_report.md) - Quality assurance
- [Manifest](manifest.json) - Metadata and checksums

---

**Last Updated:** 2025-11-19
**Documentation Version:** 1.0.0
**Status:** Complete ✓
