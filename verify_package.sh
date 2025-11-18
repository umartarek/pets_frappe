#!/bin/bash

# Pets Store - Package Verification Script
# This script verifies the package is ready for installation

echo "🔍 Pets Store - Package Verification"
echo "======================================"
echo ""

# Check if we're in the right directory
if [ ! -f "setup.py" ]; then
    echo "❌ Error: setup.py not found. Please run this from the pets_store app directory."
    exit 1
fi

echo "✓ Found setup.py"

# Check for requirements.txt
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: requirements.txt not found"
    exit 1
fi

echo "✓ Found requirements.txt"

# Check for MANIFEST.in
if [ ! -f "MANIFEST.in" ]; then
    echo "❌ Error: MANIFEST.in not found"
    exit 1
fi

echo "✓ Found MANIFEST.in"

# Check Python version
echo ""
echo "🐍 Python Version Check:"
python3 --version

# Get package version
echo ""
echo "📦 Package Information:"
python3 setup.py --version 2>/dev/null | tail -1

# Check if pets_store module exists
if [ ! -d "pets_store" ]; then
    echo "❌ Error: pets_store module directory not found"
    exit 1
fi

echo "✓ Found pets_store module"

# Count doctypes
echo ""
echo "📊 Package Contents:"
doctype_count=$(find pets_store -name "*.json" -path "*/doctype/*" | grep -v ".pyc" | wc -l | xargs)
report_count=$(find pets_store -name "*.py" -path "*/reports/*" | grep -v ".pyc" | wc -l | xargs)

echo "  - Doctypes: $doctype_count"
echo "  - Reports: $report_count"

# Test if package can be imported (in theory)
echo ""
echo "🧪 Installation Test:"
echo "  To install on a Frappe bench, run:"
echo "  bench get-app $(pwd)"
echo ""
echo "  Or copy to server and run:"
echo "  cd /path/to/frappe-bench"
echo "  ./env/bin/pip install -e ./apps/pets_store"
echo ""

# Create distribution package
echo "📦 To create distribution package:"
echo "  python3 setup.py sdist bdist_wheel"
echo ""

# All checks passed
echo "✅ Package verification complete!"
echo ""
echo "📋 Next Steps:"
echo "  1. Review DEPLOYMENT.md for installation instructions"
echo "  2. Upload to your server"
echo "  3. Install using bench commands"
echo ""
