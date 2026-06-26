# py-fastapi-factory

FastAPI using the **app-factory** pattern: `create_app()` returns the app, with
**no module-level `app`**. Started via `uvicorn main:create_app --factory`
(committed `Procfile`).

## Expected on deploy
**The start target must resolve the factory.** A naive guess of `main:app` would
fail (there is no `app`); the correct target is `main:create_app --factory`.
Verify the platform uses the Procfile's factory start (rather than assuming
`main:app`). Should build and serve.

## Run
```bash
pip install -r requirements.txt
uvicorn main:create_app --factory --host 0.0.0.0 --port 8000
```
