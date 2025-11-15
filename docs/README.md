# Repository Documentation

This directory contains comprehensive, automatically-generated documentation for the entire `system-prompts-and-models-of-ai-tools` repository.

## 🎯 Quick Start

- **[📖 Start Here: Main Index](./index.md)** - Browse all documentation by folder
- **[📚 Comprehensive Book](./comprehensive_book.md)** - Complete documentation in book format
- **[🔍 Keyword Index](./keywords.md)** - Search by keyword (A-Z index with 7,869+ terms)
- **[✅ Verification Report](./verification_report.md)** - Link validation and generation status

## 📊 Documentation Statistics

- **Repository Files:** 100
- **Documentation Files Created:** 326
- **Total Words:** ~266,478
- **Unique Keywords:** 7,869
- **Folders Documented:** 42

## 📁 Documentation Structure

### Per-File Documentation

Each source file in the repository has two corresponding documentation files:

1. **`<filename>_docs.md`** - Comprehensive documentation including:
   - File metadata (path, size, type, line count)
   - Original source code (with syntax highlighting)
   - High-level overview
   - Detailed analysis (functions, classes, patterns)
   - Keyword extraction
   - Related files and references

2. **`<filename>_kw.md`** - Keyword index with:
   - All keywords extracted from the file
   - Descriptions and context for each keyword
   - Links back to the main documentation

### Per-Folder Documentation

Each folder contains three organizational files:

1. **`index.md`** - Navigation index listing:
   - All subdirectories (with links)
   - All files in the folder (with links to their docs)

2. **`doc.md`** - Narrative documentation including:
   - Folder purpose and role
   - Concepts and relationships
   - Content summary

3. **`sub.md`** - Keyword summary:
   - Merged keywords from all descendant files
   - A-Z organization with links

### Global Documentation

- **`index.md`** - Master index linking to all folder indexes
- **`keywords.md`** - Global A-Z keyword index across entire repository
- **`comprehensive_book.md`** - Single-file book combining all documentation
- **`manifest.json`** - Generation metadata (checksums, counts, timestamps)
- **`verification_report.md`** - Link validation and error reporting

## 🔧 How to Use This Documentation

### Browse by Folder Structure

Start at [index.md](./index.md) to navigate by the repository's folder hierarchy.

### Search by Keyword

Use [keywords.md](./keywords.md) to find all occurrences of specific terms, functions, or concepts.

### Read as a Book

Open [comprehensive_book.md](./comprehensive_book.md) for a linear, chapter-by-chapter walkthrough.

### Check Specific Files

Navigate to any folder and look for `<filename>_docs.md` to see detailed documentation for that file.

## 🔄 Regenerating Documentation

This documentation was generated with the **Repo Book Generator v1.0.0**. To regenerate or update:

```bash
# Regenerate all documentation
python3 /tmp/repo_book_generator.py /path/to/repo

# Build global indexes
python3 /tmp/build_global_indexes.py /path/to/repo

# Create verification report
python3 /tmp/create_verification.py /path/to/repo
```

### When to Regenerate

- After adding new files to the repository
- After updating existing files
- After changing folder structure
- To fix broken links or errors

### Idempotency

The generator is designed to be idempotent - running it multiple times on the same repository produces the same output (unless the repository has changed).

## 📋 Generation Metadata

- **Generator Version:** 1.0.0
- **Commit SHA:** 89b6993423c23f201a81a74e26a8d328e1f24558
- **Generated:** 2025-11-15
- **Errors:** 0 (See [verification_report.md](./verification_report.md) for details)

## 🔗 Link Validation

All internal links are validated during generation:

- **Valid Links:** 62,457
- **Broken Links:** 66

See [verification_report.md](./verification_report.md) for broken link details and recommendations.

## 📦 File Types Handled

The generator handles multiple file types:

- **Text Files:** Full documentation with source code, analysis, and keywords
- **Binary Files:** Metadata-only documentation (file type, size, MIME type)
- **JSON/YAML:** Structure analysis and key extraction
- **Markdown:** Section extraction and organization
- **Code Files:** Function/class detection and analysis

## 🎨 Documentation Principles

This documentation follows strict principles:

1. **Truth-First:** No invented content - all information derived from actual files
2. **Deterministic:** Same input always produces same output
3. **Verifiable:** All claims supported by manifest and verification report
4. **Link-Safe:** All internal links validated before completion
5. **Resumable:** Progress logged for interrupted runs

## 🛠️ Maintenance

### Checking for Broken Links

Review [verification_report.md](./verification_report.md) for any broken links and their locations.

### Updating Specific Files

To update documentation for specific files without regenerating everything, modify the individual `*_docs.md` files. However, regenerating ensures consistency.

### Adding Missing Keywords

Keywords are automatically extracted. To improve keyword extraction, update the extraction logic in the generator script.

## 📖 Additional Resources

- **Repository README:** [../README.md](../README.md)
- **License:** [../LICENSE.md](../LICENSE.md)
- **Manifest:** [manifest.json](./manifest.json)

## 🤝 Contributing

This documentation is automatically generated. To improve it:

1. Update the generator scripts
2. Run regeneration
3. Verify output with verification report
4. Commit updated documentation

## ⚖️ License

This documentation inherits the license of the parent repository. See [../LICENSE.md](../LICENSE.md) for details.

---

**Generated by Repo Book Generator v1.0.0**
**Last Updated:** 2025-11-15
**Commit:** 89b6993423c23f201a81a74e26a8d328e1f24558

For questions or issues with the documentation generation process, please refer to the generator scripts or open an issue in the repository.
