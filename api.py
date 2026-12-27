
import io
import re

from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

import engine

app = FastAPI(title="HireSense AI API")

# Allow the React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://hire-sense-ai-phi-ecru.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "HireSense AI API is running!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(""),
    category: str = Form("All Industries")
):
    # Validate PDF
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file only."
        )

    try:
        pdf_content = await file.read()

        if len(pdf_content) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=400,
                detail="PDF size must not exceed 10 MB."
            )

        if not pdf_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        # Extract resume text
        uploaded_file = io.BytesIO(pdf_content)
        resume_text, error = engine.extract_text_from_pdf(uploaded_file)

        if error:
            raise HTTPException(status_code=400, detail=error)

        # Extract skills
        resume_skills = engine.extract_skills(resume_text)

        # Generate career recommendations
        recommendations = engine.recommend_jobs(
            resume_skills,
            category
        )

        # Match against a supplied job description
        if job_description.strip():
            result = engine.calculate_match(
                resume_text,
                job_description
            )
            learning = engine.generate_learning_suggestions(
                result["missing_skills"]
            )

        else:
            # Do not show a misleading match score without a job description
            result = {
                "resume_skills": resume_skills,
                "job_skills": [],
                "matched_skills": [],
                "missing_skills": [],
                "skill_coverage": 0,
                "text_similarity": 0,
                "match_score": 0
            }

            # Use the top career recommendation for learning suggestions
            missing = (
                recommendations[0]["missing"]
                if recommendations else []
            )

            learning = engine.generate_learning_suggestions(missing)

        return {
            "success": True,
            "filename": file.filename,
            "has_job_description": bool(job_description.strip()),
            "analysis": result,
            "recommendations": recommendations[:10],
            "learning": learning
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(error)}"
        )


@app.post("/download-report")
async def download_report(payload: dict = Body(...)):

    try:
        filename = payload.get("filename", "Resume.pdf")

        result = payload["analysis"]
        recommendations = payload["recommendations"]
        learning = payload["learning"]

        pdf_buffer = engine.generate_pdf_report(
            filename,
            result,
            recommendations,
            learning
        )

        safe_name = re.sub(
            r"[^a-zA-Z0-9_-]",
            "_",
            filename.rsplit(".", 1)[0]
        )

        return StreamingResponse(
            pdf_buffer,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                    f'attachment; filename="HireSense_{safe_name}_Report.pdf"'
            }
        )

    except KeyError as error:
        raise HTTPException(
            status_code=400,
            detail=f"Missing report data: {str(error)}"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Report generation failed: {str(error)}"
        )
