# quoteops
Simple Flask API for quotes (local and external)

##Endpoints
- `GET /status` - check if the API is running
- `GET /quotes` - returns list of all quotes
- `GET /quote/random` - returns a random quote (local + external)
- `POST /quote` - add a new quote (tested with Postman)

##Run locally
# activate virtual environment
.\venv\Scripts\activate # on Windows PowerShell
pip install -r requirements.txt
flask --app app run
