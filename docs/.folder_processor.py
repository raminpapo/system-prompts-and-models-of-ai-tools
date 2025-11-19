#!/usr/bin/env python3
"""
Generate folder-level documentation
Creates index.md, doc.md, and sub.md for each folder
"""

import os
import json
from pathlib import Path
from collections import defaultdict

REPO_ROOT = "/home/user/system-prompts-and-models-of-ai-tools"
DOCS_ROOT = os.path.join(REPO_ROOT, "docs")

def get_folder_description(folder_name):
    """Get description for common folder names"""
    descriptions = {
        'Cursor Prompts': 'System prompts and agent configurations for Cursor AI coding assistant',
        'Claude Code': 'Anthropic Claude Code system prompts and tool definitions',
        'VSCode Agent': 'GitHub Copilot and VSCode AI agent configurations',
        'Open Source prompts': 'System prompts from open-source AI coding tools',
        'Windsurf': 'Windsurf AI agent prompts and tools (Wave 11)',
        'Augment Code': 'Augment Code AI assistant prompts and tool definitions',
        'Lovable': 'Lovable AI agent prompts and tools',
        'Replit': 'Replit AI coding assistant system prompts',
        'v0 Prompts and Tools': 'v0 by Vercel - AI prompts and tool definitions',
        'Manus Agent Tools & Prompt': 'Manus AI agent with comprehensive tool set',
        'Devin AI': 'Devin AI software engineer prompts',
        'Xcode': 'Apple Xcode AI features and action prompts',
        'NotionAi': 'Notion AI assistant prompts and tools',
        'Perplexity': 'Perplexity AI search and answer prompts',
        'Same.dev': 'Same.dev AI development tool prompts',
        'Warp.dev': 'Warp terminal AI feature prompts',
        'Z.ai Code': 'Z.ai code assistant prompts',
        'Qoder': 'Qoder AI coding assistant with quest system',
        'Junie': 'Junie AI assistant prompts',
        'Kiro': 'Kiro AI with mode classifier and vibe prompts',
        'Trae': 'Trae AI builder and chat prompts',
        'Poke': 'Poke AI agent with multi-part prompts',
        'Leap.new': 'Leap.new AI tool prompts',
        'Traycer AI': 'Traycer AI with phase and plan modes',
        'CodeBuddy Prompts': 'CodeBuddy chat and craft prompts',
        'Cluely': 'Cluely AI with default and enterprise prompts',
        'Emergent': 'Emergent AI tool prompts and definitions',
        'Orchids.app': 'Orchids app AI system and decision-making prompts',
        'Anthropic': 'Anthropic official prompts (Claude Code, Sonnet)',
        'Gemini': 'Google Gemini AI prompts',
        'dia': 'Dia AI assistant prompts',
        'Comet Assistant': 'Comet AI assistant system prompts',
        'Amp': 'Amp AI tool configurations',
        'assets': 'Repository assets (images, logos)',
        '.github': 'GitHub repository configuration',
    }
    return descriptions.get(folder_name, f'Documentation and prompts for {folder_name}')

def create_folder_index(docs_folder, rel_path):
    """Create index.md for a folder"""
    folder_name = rel_path.name if rel_path.name else 'Root'

    # Get all files in this docs folder
    files = sorted([f for f in docs_folder.iterdir() if f.is_file() and not f.name.startswith('.')])
    subdirs = sorted([d for d in docs_folder.iterdir() if d.is_dir() and not d.name.startswith('.')])

    # Group files by type
    docs_files = [f for f in files if '_docs.md' in f.name and not f.name.startswith('index')]
    kw_files = [f for f in files if '_kw.md' in f.name]
    other_files = [f for f in files if f not in docs_files and f not in kw_files and 'index' not in f.name]

    index_content = f"""# {folder_name} - Index

## Overview

{get_folder_description(folder_name)}

**Location:** `{rel_path}`

## Files in This Directory

"""

    if docs_files:
        index_content += "### Documentation Files\n\n"
        for doc in docs_files:
            original_name = doc.name.replace('_docs.md', '')
            index_content += f"- [{original_name}]({doc.name})\n"

    if subdirs:
        index_content += "\n### Subdirectories\n\n"
        for subdir in subdirs:
            index_content += f"- [{subdir.name}/]({subdir.name}/index.md)\n"

    index_content += f"\n---\n**Total files documented:** {len(docs_files)}\n"
    index_content += f"**Subdirectories:** {len(subdirs)}\n"

    return index_content

def create_folder_doc(docs_folder, rel_path):
    """Create doc.md for a folder with narrative context"""
    folder_name = rel_path.name if rel_path.name else 'Root'

    doc_content = f"""# {folder_name} - Documentation

## Purpose

{get_folder_description(folder_name)}

## Contents

This folder contains system prompts and configuration files for **{folder_name}**.

## Key Concepts

"""

    # Add specific concepts based on folder
    if 'prompt' in str(rel_path).lower():
        doc_content += """
### System Prompts

System prompts are the foundational instructions that define AI assistant behavior, including:

- **Capabilities:** What the AI can and cannot do
- **Persona:** Tone, style, and interaction patterns
- **Tools:** Available functions and APIs
- **Constraints:** Safety, ethical, and operational limits
- **Context:** Domain knowledge and expertise areas
"""

    if 'tools' in [f.name.lower() for f in docs_folder.iterdir() if f.is_file()]:
        doc_content += """
### Tool Definitions

Tool definitions specify the capabilities available to AI agents:

- **Function signatures:** Parameters and return types
- **Descriptions:** What each tool does
- **Usage examples:** How to invoke tools
- **Permissions:** Access control and safety
"""

    doc_content += f"""
## Organization

Files are organized by function and purpose. See [index.md](index.md) for complete file listing.

## Navigation

- **Up:** [Parent directory](../index.md)
- **Index:** [File listing](index.md)
- **Keywords:** [sub.md](sub.md) for keyword index

---
**Last updated:** 2025-11-19
"""

    return doc_content

def create_folder_sub(docs_folder, rel_path):
    """Create sub.md merging keywords from all _kw.md files"""
    folder_name = rel_path.name if rel_path.name else 'Root'

    # Collect all keywords from _kw.md files
    all_keywords = defaultdict(list)
    kw_files = [f for f in docs_folder.iterdir() if f.is_file() and '_kw.md' in f.name]

    for kw_file in kw_files:
        try:
            with open(kw_file, 'r') as f:
                content = f.read()
                # Extract keywords (simple parsing)
                for line in content.split('\n'):
                    if line.startswith('- **'):
                        # Format: - **keyword** - description
                        kw = line.split('**')[1].lower()
                        all_keywords[kw[0].upper()].append((kw, kw_file.name))
        except:
            pass

    sub_content = f"""# {folder_name} - Keyword Index

This file merges keywords from all files in this directory.

"""

    if all_keywords:
        for letter in sorted(all_keywords.keys()):
            sub_content += f"\n## {letter}\n\n"
            seen = set()
            for kw, source in sorted(all_keywords[letter]):
                if kw not in seen:
                    sub_content += f"- **{kw}** - from [{source}]({source})\n"
                    seen.add(kw)

        sub_content += f"\n---\n**Total unique keywords:** {len(seen)}\n"
    else:
        sub_content += "\nNo keywords found in this directory.\n"

    return sub_content

def process_all_folders():
    """Process all folders in docs/"""
    count = 0

    for root, dirs, files in os.walk(DOCS_ROOT):
        docs_folder = Path(root)
        rel_path = docs_folder.relative_to(DOCS_ROOT)

        # Skip hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]

        # Create index.md
        index_path = docs_folder / 'index.md'
        index_content = create_folder_index(docs_folder, rel_path)
        with open(index_path, 'w') as f:
            f.write(index_content)

        # Create doc.md
        doc_path = docs_folder / 'doc.md'
        doc_content = create_folder_doc(docs_folder, rel_path)
        with open(doc_path, 'w') as f:
            f.write(doc_content)

        # Create sub.md
        sub_path = docs_folder / 'sub.md'
        sub_content = create_folder_sub(docs_folder, rel_path)
        with open(sub_path, 'w') as f:
            f.write(sub_content)

        count += 1
        print(f"[{count:3d}] Created folder docs: {rel_path}")

    print(f"\nTotal folders processed: {count}")

if __name__ == '__main__':
    print("Folder Documentation Generator")
    print("=" * 50)
    process_all_folders()
