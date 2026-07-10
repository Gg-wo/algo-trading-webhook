from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# Basic authentication token for webhook security
WEBHOOK_SECRET = "my_secure_trading_token_123"

@app.route('/webhook', methods=['POST'])
def handle_webhook():
    """
    Handles incoming POST requests from TradingView webhooks.
    Parses the JSON payload and logs the automated trading signals.
    """
    try:
        # Parse incoming JSON payload
        signal_data = request.json
        if not signal_data:
            return jsonify({"status": "error", "message": "Missing JSON payload"}), 400
            
        # Verify webhook security token
        token = signal_data.get('token')
        if token != WEBHOOK_SECRET:
            print("❌ [Security Alert] Unauthorized webhook attempt detected.")
            return jsonify({"status": "error", "message": "Unauthorized token"}), 401

        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("\n" + "="*40)
        print(f"🔔 [{current_time}] New Trading Signal Received")
        print("="*40)

        # Extract core trading metrics from payload
        ticker = signal_data.get('ticker', 'UNKNOWN')
        action = signal_data.get('action', '').upper()
        contracts = signal_data.get('contracts', 1)
        price = signal_data.get('price', 0.0)

        # Process market-specific logic
        if ticker == 'MNQ':
            print(f"📈 Asset Class: Micro E-mini Nasdaq-100 (MNQ)")
            print(f"⚡ Execution Order: {action} {contracts} contract(s) @ {price}")
            print("✅ Payload mapped successfully. Ready for order execution API.")
        else:
            print(f"⚠️ Received signal for unconfigured ticker: {ticker}")

        print("="*40 + "\n")

        return jsonify({
            "status": "success",
            "message": f"Signal for {ticker} processed successfully"
        }), 200

    except Exception as e:
        print(f"❌ Error processing webhook payload: {e}")
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    # Running on port 5001 to avoid conflicts with frontend servers
    app.run(host='0.0.0.0', port=5001, debug=True)