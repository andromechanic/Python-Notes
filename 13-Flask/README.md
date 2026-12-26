# Flask and HTTP

From the repository root, activate the course environment and install Flask. Start the JSON example with `python -m flask --app flask/api.py run` **from this directory**. In another terminal, send requests to the local server.

```text
curl.exe http://127.0.0.1:5000/items
curl.exe http://127.0.0.1:5000/items/1
```

Use `curl` on systems without `curl.exe`. A request has a method, a path, optional headers, and sometimes a body. A response has a status code, headers, and a body. `GET` reads, `POST` creates, `PUT` replaces a representation, and `DELETE` removes one. The demo keeps items in memory for the lifetime of the process.

For HTML examples, see `flask/jinja.py` and its templates. Run the selected example by passing its filename to `--app`. The development server is for experimenting locally.

## Practice

Use Flask's test client with `app.test_client()` to check that a valid item returns 200 and a missing item returns 404. Add SQLite persistence using parameterized queries and test a write followed by a read. Verify that malformed JSON or missing fields receive a 400 response.
