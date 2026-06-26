from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI()

    @app.get("/")
    def root():
        return {"msg": "py-fastapi-factory"}

    return app


# Note: there is intentionally NO module-level `app = ...`; the app must be
# created via the factory create_app() (uvicorn --factory).
