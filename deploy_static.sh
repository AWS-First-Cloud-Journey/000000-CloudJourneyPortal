#!/bin/bash

echo "🏗️  Building static site..."

# Clean and build
hugo --minify --cleanDestinationDir

echo "📦 Static build complete!"
echo "📁 Files generated in: ./public/"
echo ""
echo "🌐 You can now:"
echo "1. Upload ./public/ folder to any web hosting"
echo "2. Use GitHub Pages"
echo "3. Deploy to Netlify/Vercel"
echo "4. Upload to S3 + CloudFront"
echo ""

# Show file count
echo "📊 Generated files:"
find public -type f | wc -l | xargs echo "   Total files:"
du -sh public | cut -f1 | xargs echo "   Total size:"

echo ""
echo "✅ Ready for deployment!"
