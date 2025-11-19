# Documentation: README.md

## File Metadata
- **File Path:** `Amp/README.md`
- **File Type:** .md
- **File Size:** 614 bytes
- **Lines:** 20
- **Last Modified:** 2025-11-19T02:12:36.741068

## Original Source

```md
# How to obtain the system prompt for [Amp](https://ampcode.com)

1. Login with Amp using VScode
2. Issue a short query into Amp
3. Hold down Alt (windows) or Option (macOS) and click on the workspace button

![](./view-thread-yaml.png)

4. Click view Thread YAML

# Notes

The system prompt used by Amp is tuned to Sonnet 4.x and has other LLMs registered into it as tools ("the oracle"). To obtain the `GPT-5` tuned system prompt then you need to configure VSCode user settings with the following and then follow the steps above again

```json
{
    "amp.url": "https://ampcode.com/",
    "amp.gpt5": true
}
```

```

## Overview

This file contains Markdown documentation (20 lines).

## Key Components

- 2 markdown headers
- 0 list items

## Related Files

See [folder index](index.md) for related files in this directory.

---
**Documentation generated:** 2025-11-19T02:18:33.511993
**Word count:** ~106 words
