#!/usr/bin/env python3
"""
Fake API server for testing device authorization.
Run this script to start a local server that responds to authorization requests.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import argparse
import logging

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Store authorized serials (can be modified at runtime)
AUTHORIZED_SERIALS = set()

# Store authorization history
authorization_history = []


@app.route('/authorize', methods=['POST'])
def authorize():
    """
    Authorize endpoint that checks if a device serial is authorized.
    
    Expected request:
        POST /authorize
        Content-Type: application/json
        Body: {"serial": "DEVICE_SERIAL"}
    
    Responses:
        - 200: Device is authorized
        - 401: Device is not authorized
        - 400: Invalid request (missing serial)
    """
    try:
        data = request.get_json()
        
        if not data:
            logger.warning("Received request without JSON data")
            return jsonify({
                "error": "Invalid request",
                "message": "Request body must be JSON"
            }), 400
        
        serial = data.get('serial')
        
        if not serial:
            logger.warning("Received request without serial number")
            return jsonify({
                "error": "Invalid request",
                "message": "Missing 'serial' field in request body"
            }), 400
        
        logger.info(f"Authorization request for serial: {serial}")
        
        # Record authorization attempt
        authorization_history.append({
            "serial": serial,
            "timestamp": request.environ.get('REQUEST_TIME', ''),
            "authorized": serial in AUTHORIZED_SERIALS
        })
        
        # Check if serial is authorized
        if serial in AUTHORIZED_SERIALS:
            logger.info(f"Serial {serial} is AUTHORIZED")
            return jsonify({
                "status": "authorized",
                "serial": serial,
                "message": "Device is authorized for activation"
            }), 200
        else:
            logger.info(f"Serial {serial} is NOT AUTHORIZED")
            return jsonify({
                "status": "not_authorized",
                "serial": serial,
                "message": "Device is not authorized for activation"
            }), 401
            
    except Exception as e:
        logger.error(f"Error processing authorization request: {e}", exc_info=True)
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500


@app.route('/admin/authorize', methods=['POST'])
def admin_authorize():
    """
    Admin endpoint to authorize a device serial.
    
    Expected request:
        POST /admin/authorize
        Content-Type: application/json
        Body: {"serial": "DEVICE_SERIAL"}
    """
    try:
        data = request.get_json()
        serial = data.get('serial') if data else None
        
        if not serial:
            return jsonify({
                "error": "Invalid request",
                "message": "Missing 'serial' field"
            }), 400
        
        AUTHORIZED_SERIALS.add(serial)
        logger.info(f"Serial {serial} has been AUTHORIZED via admin endpoint")
        
        return jsonify({
            "status": "success",
            "serial": serial,
            "message": f"Serial {serial} is now authorized"
        }), 200
        
    except Exception as e:
        logger.error(f"Error in admin authorize: {e}", exc_info=True)
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500


@app.route('/admin/revoke', methods=['POST'])
def admin_revoke():
    """
    Admin endpoint to revoke authorization for a device serial.
    
    Expected request:
        POST /admin/revoke
        Content-Type: application/json
        Body: {"serial": "DEVICE_SERIAL"}
    """
    try:
        data = request.get_json()
        serial = data.get('serial') if data else None
        
        if not serial:
            return jsonify({
                "error": "Invalid request",
                "message": "Missing 'serial' field"
            }), 400
        
        if serial in AUTHORIZED_SERIALS:
            AUTHORIZED_SERIALS.remove(serial)
            logger.info(f"Serial {serial} has been REVOKED via admin endpoint")
            return jsonify({
                "status": "success",
                "serial": serial,
                "message": f"Serial {serial} authorization has been revoked"
            }), 200
        else:
            return jsonify({
                "status": "not_found",
                "serial": serial,
                "message": f"Serial {serial} was not authorized"
            }), 404
        
    except Exception as e:
        logger.error(f"Error in admin revoke: {e}", exc_info=True)
        return jsonify({
            "error": "Internal server error",
            "message": str(e)
        }), 500


@app.route('/admin/list', methods=['GET'])
def admin_list():
    """
    Admin endpoint to list all authorized serials.
    """
    return jsonify({
        "authorized_serials": list(AUTHORIZED_SERIALS),
        "count": len(AUTHORIZED_SERIALS)
    }), 200


@app.route('/admin/history', methods=['GET'])
def admin_history():
    """
    Admin endpoint to view authorization history.
    """
    limit = request.args.get('limit', 50, type=int)
    return jsonify({
        "history": authorization_history[-limit:],
        "total": len(authorization_history)
    }), 200


@app.route('/admin/clear', methods=['POST'])
def admin_clear():
    """
    Admin endpoint to clear all authorized serials.
    """
    count = len(AUTHORIZED_SERIALS)
    AUTHORIZED_SERIALS.clear()
    logger.info(f"Cleared {count} authorized serials")
    return jsonify({
        "status": "success",
        "message": f"Cleared {count} authorized serials"
    }), 200


@app.route('/health', methods=['GET'])
def health():
    """
    Health check endpoint.
    """
    return jsonify({
        "status": "healthy",
        "authorized_count": len(AUTHORIZED_SERIALS)
    }), 200


@app.route('/', methods=['GET'])
def index():
    """
    Root endpoint with API information.
    """
    return jsonify({
        "name": "Fake Authorization API Server",
        "version": "1.0.0",
        "endpoints": {
            "POST /authorize": "Check device authorization",
            "POST /admin/authorize": "Authorize a device serial",
            "POST /admin/revoke": "Revoke device authorization",
            "GET /admin/list": "List all authorized serials",
            "GET /admin/history": "View authorization history",
            "POST /admin/clear": "Clear all authorized serials",
            "GET /health": "Health check"
        }
    }), 200


def main():
    parser = argparse.ArgumentParser(description='Fake API server for device authorization testing')
    parser.add_argument('--host', default='127.0.0.1', help='Host to bind to (default: 127.0.0.1)')
    parser.add_argument('--port', type=int, default=5000, help='Port to bind to (default: 5000)')
    parser.add_argument('--debug', action='store_true', help='Enable debug mode')
    parser.add_argument('--authorize', nargs='+', help='Pre-authorize one or more serial numbers')
    
    args = parser.parse_args()
    
    # Pre-authorize serials if provided
    if args.authorize:
        for serial in args.authorize:
            AUTHORIZED_SERIALS.add(serial)
            logger.info(f"Pre-authorized serial: {serial}")
    
    logger.info("=" * 60)
    logger.info("Fake Authorization API Server")
    logger.info("=" * 60)
    logger.info(f"Server starting on http://{args.host}:{args.port}")
    logger.info(f"Pre-authorized serials: {list(AUTHORIZED_SERIALS) if AUTHORIZED_SERIALS else 'None'}")
    logger.info("")
    logger.info("API Endpoints:")
    logger.info("  POST /authorize - Check device authorization")
    logger.info("  POST /admin/authorize - Authorize a device serial")
    logger.info("  POST /admin/revoke - Revoke device authorization")
    logger.info("  GET  /admin/list - List all authorized serials")
    logger.info("  GET  /admin/history - View authorization history")
    logger.info("  POST /admin/clear - Clear all authorized serials")
    logger.info("  GET  /health - Health check")
    logger.info("")
    logger.info("Example usage:")
    logger.info("  curl -X POST http://localhost:5000/authorize -H 'Content-Type: application/json' -d '{\"serial\":\"ABC123\"}'")
    logger.info("  curl -X POST http://localhost:5000/admin/authorize -H 'Content-Type: application/json' -d '{\"serial\":\"ABC123\"}'")
    logger.info("=" * 60)
    
    app.run(host=args.host, port=args.port, debug=args.debug)


if __name__ == '__main__':
    main()

