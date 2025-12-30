#!/bin/bash

# Security Scan Script
# Performs comprehensive security scanning including dependency checks, secret detection, and code analysis

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

echo "🔒 Starting security scan..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check for vulnerable dependencies
echo "📦 Checking dependencies for vulnerabilities..."
if command_exists npm && [ -f "$PROJECT_ROOT/package.json" ]; then
    if command_exists npm-audit; then
        npm audit --audit-level=moderate || {
            echo -e "${RED}❌ Dependency vulnerabilities found${NC}"
            exit 1
        }
    fi
fi

if command_exists pip && [ -f "$PROJECT_ROOT/requirements.txt" ]; then
    if command_exists safety; then
        safety check || {
            echo -e "${RED}❌ Python dependency vulnerabilities found${NC}"
            exit 1
        }
    fi
fi

# Secret detection (basic check)
echo "🔐 Scanning for exposed secrets..."
if command_exists git; then
    # Check for common secret patterns
    if git diff --cached | grep -E "(password|secret|api_key|token|credential)" > /dev/null; then
        echo -e "${YELLOW}⚠️  Potential secrets detected in staged changes${NC}"
        echo "Please review before committing."
    fi
fi

# Code security analysis
echo "🔍 Performing code security analysis..."
if command_exists bandit && find "$PROJECT_ROOT" -name "*.py" | grep -q .; then
    bandit -r "$PROJECT_ROOT" -f json -o "$PROJECT_ROOT/security-report.json" || true
fi

if command_exists eslint && find "$PROJECT_ROOT" -name "*.js" -o -name "*.ts" | grep -q .; then
    npx eslint "$PROJECT_ROOT" --ext .js,.ts --format json --output-file "$PROJECT_ROOT/eslint-report.json" || true
fi

echo -e "${GREEN}✅ Security scan completed${NC}"
exit 0

