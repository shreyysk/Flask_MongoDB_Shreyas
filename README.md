# Flask and MongoDB Atlas

Flask app with a JSON api route and a form that saves data in MongoDB Atlas.

- `/api` - returns the list from data.json as JSON
- `/` - form, saves name, email and message in MongoDB Atlas
- `/success` - shown after the data is saved
- if saving fails the error is shown on the same page

## Run

1. `pip install -r requirements.txt`
2. copy `.env.example` to `.env` and put your Atlas connection string in it
3. `python app.py`
4. open http://127.0.0.1:5000/api and http://127.0.0.1:5000/

`.env` is not uploaded because it has the password.
