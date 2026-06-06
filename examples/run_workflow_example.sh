#!/bin/bash
# CaseFlow Tools workflow demo script.
# This script demonstrates how to render Mermaid diagrams, convert Markdown to Word, and run a Google Patents search.

# Exit on error
set -e

echo "=== Step 1: Running Google Patents search for prior art ==="
if python3 google_patents_search.py --query "任务调度 异构资源" --country CN > examples/search_results.json; then
    echo "Google Patents search succeeded! Results saved in examples/search_results.json."
else
    echo "Warning: Google Patents search failed (e.g. rate limit/503). Writing mock fallback results to examples/search_results.json."
    echo '[{"pub_number": "CN110046168B", "title": "一种增量数据一致性实现方法及装置", "abstract": "一种增量数据一致性实现方法及装置"}]' > examples/search_results.json
fi
echo ""

echo "=== Step 2: Rendering Mermaid diagrams in Markdown ==="
# Note: mermaid_render.py requires Node.js and @mermaid-js/mermaid-cli installed.
# If you don't have it installed, you can skip this step or run it when ready.
if command -v npm &> /dev/null; then
    echo "Running mermaid_render.py on example_design.md..."
    python3 mermaid_render.py --input examples/example_design.md --output examples/example_design_rendered.md --no-docx
    echo "Mermaid rendering complete! Rendered file: examples/example_design_rendered.md"
else
    echo "npm not found. Copying input as draft..."
    cp examples/example_design.md examples/example_design_rendered.md
fi
echo ""

echo "=== Step 3: Converting Markdown to Word Document (.docx) ==="
python3 md_to_docx.py --input examples/example_design_rendered.md --output examples/example_design_rendered.docx
echo "Word conversion succeeded! Document created: examples/example_design_rendered.docx"
echo ""

echo "=== Workflow Demo Completed Successfully! ==="
