from fastapi import FastAPI
import uvicorn
from starlette.responses import RedirectResponse
from src.database.database_connection import engine
from src.database.tables import Base
from src.routers.adminestration_routers import admin_router
from src.routers.graph_routers import graph_router
from src.routers.stats_router import stats_router
from src.routers.teacher_routers import teacher_router
from src.utils.restapi_utils import replace_openapi, restapi_middleware

app = FastAPI(
    title="Teacher Evaluation API",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.openapi = replace_openapi
app.middleware("http")(restapi_middleware)


app.include_router(graph_router, prefix="/plots", tags=["plots"])
app.include_router(admin_router, prefix="/admin", tags=["admin"])
app.include_router(stats_router, prefix="/stats", tags=["stats"])
app.include_router(teacher_router, prefix="/teacher", tags=["teacher"])


@app.get("/health_check", tags=["system"])
def health_check():
    return {"status": "running"}

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

if __name__ == "__main__":
    uvicorn.run(app="main:app", host="127.0.0.1", port=8080, reload=True)