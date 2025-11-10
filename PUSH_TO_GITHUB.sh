#!/bin/bash

# GitHub Repository Setup Script
# Run this script to push your project to GitHub

echo "🚀 Setting up GitHub repository for Maersk E-Commerce Analytics Agent"
echo ""

# Repository name
REPO_NAME="maersk-ecommerce-analytics-agent"
GITHUB_USER="Amit-sr08"

echo "📝 Repository: $GITHUB_USER/$REPO_NAME"
echo ""

# Step 1: Initialize git (if not already done)
if [ ! -d ".git" ]; then
    echo "1️⃣ Initializing git repository..."
    git init
else
    echo "✅ Git repository already initialized"
fi

# Step 2: Add all files
echo ""
echo "2️⃣ Adding files to git..."
git add .

# Step 3: Make initial commit
echo ""
echo "3️⃣ Creating initial commit..."
git commit -m "Initial commit: Maersk E-Commerce Analytics Agent

- GenAI-powered natural language to SQL conversion
- Conversational AI with memory retention
- Auto-visualization with Plotly
- Knowledge base integration
- Smart utilities (location, translation, definitions)
- Professional Streamlit UI
- Complete documentation"

# Step 4: Add remote
echo ""
echo "4️⃣ Adding GitHub remote..."
git remote remove origin 2>/dev/null
git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git

# Step 5: Set main branch
echo ""
echo "5️⃣ Setting main branch..."
git branch -M main

# Step 6: Show status
echo ""
echo "6️⃣ Current status:"
git status

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "✅ Setup complete! Next steps:"
echo ""
echo "1. Create the repository on GitHub:"
echo "   Go to: https://github.com/new"
echo "   Repository name: $REPO_NAME"
echo "   Description: GenAI-powered analytics agent for e-commerce data. Natural language to SQL conversion with conversational AI, auto-visualizations, and knowledge integration."
echo "   Set to Public (or Private)"
echo "   DO NOT initialize with README, .gitignore, or license"
echo "   Click 'Create repository'"
echo ""
echo "2. Push to GitHub:"
echo "   git push -u origin main"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

