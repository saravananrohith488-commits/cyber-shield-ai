from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.awareness import AwarenessCourse, AwarenessProgress
from pydantic import BaseModel

router = APIRouter(prefix="/awareness", tags=["Security Awareness"])

class QuizSubmit(BaseModel):
    course_id: str
    answers: List[int]  # Selected option indices

@router.get("/courses")
def list_courses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    courses = db.query(AwarenessCourse).all()
    user_prog = {
        p.course_id: p for p in db.query(AwarenessProgress).filter(AwarenessProgress.user_id == current_user.id).all()
    }
    
    res = []
    for c in courses:
        prog = user_prog.get(c.id)
        res.append({
            "id": c.id,
            "title": c.title,
            "category": c.category,
            "description": c.description,
            "duration_minutes": c.duration_minutes,
            "content_html": c.content_html,
            "quiz": c.quiz_json,
            "is_completed": prog.is_completed if prog else False,
            "quiz_score": prog.quiz_score if prog else None
        })
    return res

@router.post("/quiz/submit")
def submit_quiz(
    body: QuizSubmit,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    course = db.query(AwarenessCourse).filter(AwarenessCourse.id == body.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    quiz_questions = course.quiz_json or []
    correct_count = 0
    total = len(quiz_questions)
    
    for idx, q in enumerate(quiz_questions):
        if idx < len(body.answers) and body.answers[idx] == q.get("correct_option_index", 0):
            correct_count += 1
            
    score_pct = round((correct_count / total * 100)) if total > 0 else 100
    is_pass = score_pct >= 70
    
    prog = db.query(AwarenessProgress).filter(
        AwarenessProgress.user_id == current_user.id,
        AwarenessProgress.course_id == body.course_id
    ).first()
    
    if not prog:
        prog = AwarenessProgress(
            user_id=current_user.id,
            course_id=body.course_id,
            is_completed=is_pass,
            quiz_score=score_pct
        )
        db.add(prog)
    else:
        prog.is_completed = is_pass or prog.is_completed
        prog.quiz_score = max(score_pct, prog.quiz_score or 0)
        
    db.commit()
    
    return {
        "score_percent": score_pct,
        "is_passed": is_pass,
        "correct_answers": correct_count,
        "total_questions": total
    }
