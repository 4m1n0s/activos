# Fake API Server

A simple Flask server for testing device authorization functionality.

## Installation

Install the required dependencies:

```bash
pip install -r requirements-server.txt
```

Or install manually:

```bash
pip install flask flask-cors
```

## Usage

### Basic Usage

Start the server on the default port (5000):

```bash
python server.py
```

### Custom Host and Port

Start the server on a custom host and port:

```bash
python server.py --host 0.0.0.0 --port 8080
```

### Pre-authorize Devices

Pre-authorize one or more device serials when starting the server:

```bash
python server.py --authorize ABC123 XYZ789
```

### Debug Mode

Run the server in debug mode (auto-reload on code changes):

```bash
python server.py --debug
```

## API Endpoints

### POST /authorize
Check if a device serial is authorized for activation.

**Request:**
```bash
curl -X POST http://localhost:5000/authorize \
  -H "Content-Type: application/json" \
  -d '{"serial": "ABC123"}'
```

**Response (Authorized - 200):**
```json
{
  "status": "authorized",
  "serial": "ABC123",
  "message": "Device is authorized for activation"
}
```

**Response (Not Authorized - 401):**
```json
{
  "status": "not_authorized",
  "serial": "ABC123",
  "message": "Device is not authorized for activation"
}
```

### POST /admin/authorize
Authorize a device serial (admin endpoint).

**Request:**
```bash
curl -X POST http://localhost:5000/admin/authorize \
  -H "Content-Type: application/json" \
  -d '{"serial": "ABC123"}'
```

### POST /admin/revoke
Revoke authorization for a device serial (admin endpoint).

**Request:**
```bash
curl -X POST http://localhost:5000/admin/revoke \
  -H "Content-Type: application/json" \
  -d '{"serial": "ABC123"}'
```

### GET /admin/list
List all currently authorized serials.

**Request:**
```bash
curl http://localhost:5000/admin/list
```

**Response:**
```json
{
  "authorized_serials": ["ABC123", "XYZ789"],
  "count": 2
}
```

### GET /admin/history
View authorization request history.

**Request:**
```bash
curl http://localhost:5000/admin/history?limit=10
```

### POST /admin/clear
Clear all authorized serials.

**Request:**
```bash
curl -X POST http://localhost:5000/admin/clear
```

### GET /health
Health check endpoint.

**Request:**
```bash
curl http://localhost:5000/health
```

## Configuration

To use this server with the application, update the `API_URL` in `src/services/network.py`:

```python
API_URL = "http://127.0.0.1:5000"  # or your server URL
```

## Example Workflow

1. Start the server:
   ```bash
   python server.py
   ```

2. Check if a device is authorized (will return 401):
   ```bash
   curl -X POST http://localhost:5000/authorize \
     -H "Content-Type: application/json" \
     -d '{"serial": "TEST123"}'
   ```

3. Authorize the device:
   ```bash
   curl -X POST http://localhost:5000/admin/authorize \
     -H "Content-Type: application/json" \
     -d '{"serial": "TEST123"}'
   ```

4. Check again (will return 200):
   ```bash
   curl -X POST http://localhost:5000/authorize \
     -H "Content-Type: application/json" \
     -d '{"serial": "TEST123"}'
   ```

## Notes

- The server stores authorized serials in memory (they are lost when the server restarts)
- All endpoints support CORS
- The server logs all authorization requests
- Use the admin endpoints to manage authorized devices during testing

