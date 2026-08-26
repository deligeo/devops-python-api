from fastapi import FASTAPI

app = FastAPI()

@app.get("/")
def home():
  return {
    "message": "Hello from my new API"
  }

  @app.get("/health")
  def health():
    return {
      "status": "healthy"
    }

  @app.get("/users")
  def users():
    return{
      "users": [
        {
          "id": 1,
          "name": "Alice"
        }
        {
          "id": 2,
          "name": "Bob"
        }
      ]
    }