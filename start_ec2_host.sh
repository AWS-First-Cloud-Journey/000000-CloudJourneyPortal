#!/bin/bash

# Get EC2 public IP
PUBLIC_IP=$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)

echo "🚀 Starting CloudJourney Portal on EC2..."

# Kill existing processes
pkill python3 2>/dev/null
pkill hugo 2>/dev/null

# Build static site
echo "🏗️  Building static site..."
hugo --minify --cleanDestinationDir

# Start web server
echo "🌐 Starting web server..."
cd public
python3 -m http.server 8080 --bind 0.0.0.0 > ../server.log 2>&1 &
SERVER_PID=$!
cd ..

# Wait for server to start
sleep 3

# Check if server is running
if curl -s http://127.0.0.1:8080 > /dev/null; then
    echo ""
    echo "🎉 Portal is now live on EC2!"
    echo "🌍 Public URL: http://$PUBLIC_IP:8080"
    echo "🏠 Local URL: http://127.0.0.1:8080"
    echo ""
    echo "🌐 Language versions:"
    echo "   English: http://$PUBLIC_IP:8080"
    echo "   Vietnamese: http://$PUBLIC_IP:8080/vi/"
    echo ""
    echo "📊 Server PID: $SERVER_PID"
    echo "🛑 To stop: pkill python3"
    echo ""
    echo "⚠️  Note: Make sure EC2 Security Group allows inbound port 8080"
else
    echo "❌ Server failed to start"
    cat server.log
fi
