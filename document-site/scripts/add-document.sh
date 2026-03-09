#!/usr/bin/env bash
# =============================================================================
# add-document.sh — Add a new PDF document to the site
# =============================================================================
#
# Usage:
#   ./scripts/add-document.sh \
#     --title "New Contract" \
#     --category "contracts" \
#     --file ~/Downloads/new-contract.pdf \
#     --description "Updated client contract template"
#
# Add --html to also create a blank markdown file for an online-readable version:
#   ./scripts/add-document.sh \
#     --title "New Guide" \
#     --category "guides" \
#     --file ~/Downloads/new-guide.pdf \
#     --description "A guide for new employees" \
#     --html
# =============================================================================

set -e

# ---- Defaults ----
TITLE=""
CATEGORY=""
FILE=""
DESCRIPTION=""
CREATE_HTML=false

# ---- Parse arguments ----
while [[ $# -gt 0 ]]; do
  case "$1" in
    --title)       TITLE="$2";       shift 2 ;;
    --category)    CATEGORY="$2";    shift 2 ;;
    --file)        FILE="$2";        shift 2 ;;
    --description) DESCRIPTION="$2"; shift 2 ;;
    --html)        CREATE_HTML=true;  shift   ;;
    *)
      echo "Unknown option: $1"
      echo "Usage: ./scripts/add-document.sh --title \"...\" --category \"...\" --file path/to/file.pdf --description \"...\""
      exit 1
      ;;
  esac
done

# ---- Validate required args ----
if [[ -z "$TITLE" || -z "$CATEGORY" || -z "$FILE" || -z "$DESCRIPTION" ]]; then
  echo "Error: --title, --category, --file, and --description are all required."
  echo ""
  echo "Example:"
  echo "  ./scripts/add-document.sh \\"
  echo "    --title \"My Document\" \\"
  echo "    --category \"contracts\" \\"
  echo "    --file ~/Downloads/my-document.pdf \\"
  echo "    --description \"A short description of the document\""
  exit 1
fi

# ---- Validate file exists ----
if [[ ! -f "$FILE" ]]; then
  echo "Error: File not found: $FILE"
  exit 1
fi

# ---- Validate jq is available ----
if ! command -v jq &> /dev/null; then
  echo "Error: jq is required but not installed."
  echo "Install it with: brew install jq (macOS) or sudo apt install jq (Linux)"
  exit 1
fi

# ---- Set up paths ----
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
PDF_DIR="$PROJECT_DIR/public/pdfs/$CATEGORY"
JSON_FILE="$PROJECT_DIR/src/data/documents.json"
CONTENT_DIR="$PROJECT_DIR/src/content/docs"

# ---- Get filename ----
FILENAME="$(basename "$FILE")"
SLUG="${FILENAME%.pdf}"
DATE_ADDED="$(date +%Y-%m-%d)"

# ---- Create category folder if needed ----
mkdir -p "$PDF_DIR"

# ---- Copy PDF ----
cp "$FILE" "$PDF_DIR/$FILENAME"
echo "✓ Copied PDF to public/pdfs/$CATEGORY/$FILENAME"

# ---- Update documents.json ----
# Build new document entry
HTML_SLUG="null"
HAS_HTML="false"
if $CREATE_HTML; then
  HTML_SLUG="\"$SLUG\""
  HAS_HTML="true"
fi

# Add document to the matching category
UPDATED_JSON=$(jq \
  --arg cat "$CATEGORY" \
  --arg title "$TITLE" \
  --arg filename "$FILENAME" \
  --arg desc "$DESCRIPTION" \
  --arg date "$DATE_ADDED" \
  --argjson hasHtml "$HAS_HTML" \
  --argjson htmlSlug "${HTML_SLUG}" \
  '
  .categories = [
    .categories[] |
    if .slug == $cat then
      .documents += [{
        title: $title,
        filename: $filename,
        description: $desc,
        dateAdded: $date,
        hasHtmlVersion: $hasHtml,
        htmlSlug: $htmlSlug
      }]
    else
      .
    end
  ]
  ' "$JSON_FILE")

echo "$UPDATED_JSON" > "$JSON_FILE"
echo "✓ Added entry to src/data/documents.json"

# ---- Optionally create markdown file ----
if $CREATE_HTML; then
  MD_FILE="$CONTENT_DIR/$SLUG.md"

  if [[ -f "$MD_FILE" ]]; then
    echo "⚠  Markdown file already exists: src/content/docs/$SLUG.md (skipping)"
  else
    cat > "$MD_FILE" << EOF
---
title: "$TITLE"
pdfFilename: "$FILENAME"
pdfCategory: "$CATEGORY"
lastUpdated: "$DATE_ADDED"
description: "$DESCRIPTION"
---

# $TITLE

<!-- TODO: Replace this placeholder with the actual document content -->

Add your document content here. You can use standard Markdown formatting:

- **Bold text** for emphasis
- *Italic text* for titles or terms
- \`---\` for horizontal dividers between sections

## Section Heading

Write your content here...

## Another Section

More content...
EOF

    echo "✓ Created markdown file: src/content/docs/$SLUG.md"
    echo "  → Open that file and replace the placeholder with your document content."
  fi
fi

# ---- Done ----
echo ""
echo "✅ Document added successfully!"
echo ""
echo "Next steps:"
echo "  1. Run: npm run dev"
echo "  2. Visit: http://localhost:4321/documents"
if $CREATE_HTML; then
  echo "  3. Edit: src/content/docs/$SLUG.md (add the document content)"
  echo "  4. Preview at: http://localhost:4321/docs/$SLUG"
fi
echo ""
