#!/bin/bash

echo "🚀 Starting CloudJourney Portal..."

# Kill existing processes
pkill hugo 2>/dev/null
pkill cloudflared 2>/dev/null

# Start Hugo server
echo "📝 Starting Hugo server..."
hugo server --bind 127.0.0.1 --port 1313 --buildDrafts --buildFuture > hugo.log 2>&1 &
HUGO_PID=$!

# Wait for Hugo to start
sleep 3

# Check if Hugo is running
if curl -s http://127.0.0.1:1313 > /dev/null; then
    echo "✅ Hugo server started successfully"
else
    echo "❌ Hugo server failed to start"
    exit 1
fi

# Start Cloudflare tunnel
echo "🌐 Creating Cloudflare tunnel..."
cloudflared tunnel --url http://127.0.0.1:1313 > tunnel.log 2>&1 &
TUNNEL_PID=$!

# Wait for tunnel to establish
sleep 8

# Extract tunnel URL
TUNNEL_URL=$(grep -o 'https://[^[:space:]]*\.trycloudflare\.com' tunnel.log | head -1)

if [ -n "$TUNNEL_URL" ]; then
    echo ""
    echo "🎉 Portal is now live!"
    echo "📱 Public URL: $TUNNEL_URL"
    echo "🏠 Local URL: http://127.0.0.1:1313"
    echo ""
    echo "📊 Process IDs:"
    echo "   Hugo: $HUGO_PID"
    echo "   Tunnel: $TUNNEL_PID"
    echo ""
    echo "🛑 To stop: pkill hugo && pkill cloudflared"
else
    echo "❌ Failed to create tunnel"
    cat tunnel.log
fi
