from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import HTMLResponse
from src.database.data_access_layer.student_dal import StudentDAL
from src.database.data_access_layer.score_dal import ScoreDAL
from src.database.database_dependencies import get_score_dal, get_student_dal
from src.services.statistics.graph_service import grade_bar_plot, failed_vs_passed, grade_bar_plot_by_class, student_grade_graph

graph_router = APIRouter()

@graph_router.get("/distribution/{test_name}", response_class=HTMLResponse, status_code=200)
def show_grade_distribution(test_name: str, score_dal: ScoreDAL = Depends(get_score_dal)):
    try:
        graph_html = grade_bar_plot(test_name, score_dal)
        if graph_html:
            return HTMLResponse(content=graph_html)
        else:
            return {"message": f"couldn't create a graph of the grades of the following test name: {test_name}"}

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

@graph_router.get("/passed-and-failed", response_class=HTMLResponse, status_code=200)
def failed_and_passed_graph(test_name: str, score_dal: ScoreDAL = Depends(get_score_dal)):
    try:
        graph = failed_vs_passed(test_name, score_dal)
        if graph:
            return HTMLResponse(content=graph)
        else:
            return {"message": f"couldn't create a graph of the grades of the following test name: {test_name}"}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

@graph_router.get("/distribution/{test_name}/{grade_level}", response_class=HTMLResponse,
                  status_code=200)
def grade_plot_by_class(test_name: str, grade_level: str, grades_db: ScoreDAL = Depends(get_score_dal),
                        students_db: StudentDAL = Depends(get_student_dal)):
    try:
        returning_graph = grade_bar_plot_by_class(test_name, grade_level, grades_db, students_db)
        if returning_graph:
            return HTMLResponse(content=returning_graph)
        else:
            return {"message": f"couldn't create a graph of the grades of the following test name: {test_name} and class {grade_level}"}

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

@graph_router.get("/student_grade_spread/{student_id}", response_class=HTMLResponse, status_code=200)
def student_grades_graph(student_id: int, db: ScoreDAL = Depends(get_score_dal)):
    try:
        returned_graph = student_grade_graph(student_id, db)
        if returned_graph:
            return HTMLResponse(content=returned_graph)
        else:
            return {"message": f"couldn't create a graph of the grades of the following student: {student_id}"}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))


