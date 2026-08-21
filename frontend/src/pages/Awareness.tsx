import React, { useEffect, useState } from 'react';
import { awarenessService } from '../services/api';
import { AwarenessCourse } from '../types';
import { GraduationCap, CheckCircle2, Award, ArrowRight } from 'lucide-react';

export const Awareness: React.FC = () => {
  const [courses, setCourses] = useState<AwarenessCourse[]>([]);
  const [selectedCourse, setSelectedCourse] = useState<AwarenessCourse | null>(null);
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [quizResult, setQuizResult] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCourses();
  }, []);

  const fetchCourses = async () => {
    setLoading(true);
    try {
      const data = await awarenessService.getCourses();
      setCourses(data);
      if (data.length > 0) setSelectedCourse(data[0]);
    } catch (err) {
      console.error('Error fetching courses', err);
    } finally {
      setLoading(false);
    }
  };

  const handleOptionSelect = (qIdx: number, oIdx: number) => {
    setAnswers({ ...answers, [qIdx]: oIdx });
  };

  const handleQuizSubmit = async () => {
    if (!selectedCourse) return;
    const answerArray = (selectedCourse.quiz || []).map((_, idx) => answers[idx] ?? -1);
    try {
      const res = await awarenessService.submitQuiz(selectedCourse.id, answerArray);
      setQuizResult(res);
      fetchCourses();
    } catch (err) {
      console.error('Quiz submission failed', err);
    }
  };

  return (
    <div className="p-6 space-y-6 font-sans bg-[#F8F3E8] min-h-screen text-[#332A24]">
      {/* Page Header */}
      <div className="border-b border-[#DED3C5] pb-4">
        <h1 className="text-2xl font-semibold text-[#332A24] tracking-tight flex items-center gap-2">
          <GraduationCap className="w-5 h-5 text-[#A96542]" />
          Security Awareness Training & Quiz Center
        </h1>
        <p className="text-xs text-[#75675A] mt-1">Interactive Micro-Learning Modules for Phishing & CEO Fraud Defense</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Course Sidebar */}
        <div className="space-y-3">
          <h2 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono">Available Training Modules</h2>
          {courses.map((crs) => (
            <div
              key={crs.id}
              onClick={() => { setSelectedCourse(crs); setQuizResult(null); setAnswers({}); }}
              className={`p-4 rounded-[8px] border cursor-pointer transition ${
                selectedCourse?.id === crs.id
                  ? 'bg-[#F0E2D3] border-[#A96542] shadow-sm'
                  : 'bg-[#FFFDF8] border-[#DED3C5] hover:bg-[#F1E9DC]'
              }`}
            >
              <div className="flex items-center justify-between mb-1">
                <span className="px-2 py-0.5 bg-[#F1E9DC] text-[#A96542] rounded text-[10px] uppercase font-mono font-semibold">{crs.category}</span>
                {crs.is_completed && <CheckCircle2 className="w-4 h-4 text-[#16A34A]" />}
              </div>
              <h3 className="text-sm font-semibold text-[#332A24] mt-1">{crs.title}</h3>
              <p className="text-xs text-[#75675A] line-clamp-2 mt-1">{crs.description}</p>
            </div>
          ))}
        </div>

        {/* Selected Course Content & Quiz */}
        {selectedCourse && (
          <div className="lg:col-span-2 space-y-6">
            <div className="soc-panel p-6 space-y-4">
              <h2 className="text-lg font-semibold text-[#332A24]">{selectedCourse.title}</h2>
              <div
                className="text-xs text-[#332A24] space-y-2 leading-relaxed"
                dangerouslySetInnerHTML={{ __html: selectedCourse.content_html }}
              ></div>
            </div>

            {/* Quiz Section */}
            <div className="soc-panel p-6 space-y-6">
              <h3 className="text-xs font-semibold text-[#A66F4A] uppercase tracking-wider font-mono flex items-center gap-2">
                <Award className="w-4 h-4 text-[#D97706]" /> Module Knowledge Assessment Quiz
              </h3>

              {(selectedCourse.quiz || []).map((q, qIdx) => (
                <div key={qIdx} className="space-y-2">
                  <p className="text-xs font-semibold text-[#332A24]">{qIdx + 1}. {q.question}</p>
                  <div className="space-y-1.5">
                    {q.options.map((opt, oIdx) => (
                      <label
                        key={oIdx}
                        className={`flex items-center gap-3 p-3 rounded-[6px] border text-xs cursor-pointer transition ${
                          answers[qIdx] === oIdx
                            ? 'bg-[#F0E2D3] border-[#A96542] text-[#332A24] font-semibold'
                            : 'bg-[#FFFDF8] border-[#DED3C5] text-[#332A24] hover:bg-[#F1E5D7]'
                        }`}
                      >
                        <input
                          type="radio"
                          name={`q-${qIdx}`}
                          checked={answers[qIdx] === oIdx}
                          onChange={() => handleOptionSelect(qIdx, oIdx)}
                          className="accent-[#A96542]"
                        />
                        <span>{opt}</span>
                      </label>
                    ))}
                  </div>
                </div>
              ))}

              <button
                onClick={handleQuizSubmit}
                className="w-full py-2.5 bg-[#A96542] hover:bg-[#8B5234] text-white font-semibold rounded-[6px] text-xs transition flex items-center justify-center gap-2"
              >
                <span>Submit Quiz Evaluation</span>
                <ArrowRight className="w-4 h-4" />
              </button>

              {quizResult && (
                <div className={`p-4 rounded-[8px] border text-xs text-center font-mono ${
                  quizResult.is_passed
                    ? 'bg-[#F0F7EE] border-[#CDE5C7] text-[#16A34A]'
                    : 'bg-[#DC2626]/10 border-[#DC2626]/30 text-[#DC2626]'
                }`}>
                  <p className="text-sm font-bold">{quizResult.is_passed ? 'PASSED! Module Competency Verified' : 'NEEDS IMPROVEMENT'}</p>
                  <p className="mt-1">Score: {quizResult.score_percent}% ({quizResult.correct_answers}/{quizResult.total_questions} correct)</p>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
