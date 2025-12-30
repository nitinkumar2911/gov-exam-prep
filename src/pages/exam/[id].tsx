import { useState, useEffect } from 'react';
import dbConnect from '../../lib/db';
import Paper from '../../models/Paper';

// --- SERVER SIDE ---
export async function getServerSideProps(context: any) {
  await dbConnect();
  const paper = await Paper.findById(context.params.id).lean();
  const serializedPaper = JSON.parse(JSON.stringify(paper));
  return { props: { paper: serializedPaper } };
}

// --- CLIENT SIDE ---
export default function ExamPage({ paper }: any) {
  const [currentQ, setCurrentQ] = useState(0);
  const [answers, setAnswers] = useState<any>({});
  const [showResult, setShowResult] = useState(false);
  const [score, setScore] = useState(0);

  useEffect(() => { window.scrollTo(0, 0); }, [currentQ]);

  const handleOptionClick = (optId: string) => {
    if (!showResult) {
      setAnswers({ ...answers, [currentQ]: optId });
    }
  };

  const submitTest = () => {
    let tempScore = 0;
    paper.questions.forEach((q: any, idx: number) => {
      if (answers[idx] === q.correctOptionId) tempScore += 2;
    });
    setScore(tempScore);
    setShowResult(true);
    setCurrentQ(0);
  };

  const q = paper.questions[currentQ];

  return (
    <div className="min-h-screen bg-slate-100 font-sans text-slate-900">
      
      {/* --- TOP NAVBAR (Dark Blue) --- */}
      <div className="bg-blue-950 text-white shadow-xl sticky top-0 z-50 border-b-4 border-yellow-500">
        <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
            <div>
                <h1 className="font-bold text-xl md:text-2xl tracking-wide">{paper.title}</h1>
                <p className="text-blue-200 text-sm font-medium">{paper.shift}</p>
            </div>
            {showResult && (
                <div className="bg-yellow-500 text-black px-6 py-2 rounded-lg font-bold shadow-lg border border-yellow-600">
                    Score: {score} / {paper.questions.length * 2}
                </div>
            )}
        </div>
      </div>

      <div className="max-w-7xl mx-auto p-4 md:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8">

        {/* --- LEFT: QUESTION CARD --- */}
        <div className="lg:col-span-9">
          <div className="bg-white rounded-xl shadow-2xl border border-slate-200 p-8 min-h-[500px] flex flex-col relative overflow-hidden">
            
            {/* Decorative Top Line */}
            <div className="absolute top-0 left-0 w-full h-2 bg-gradient-to-r from-blue-900 to-blue-700"></div>

            {/* Question Header */}
            <div className="mb-6 flex items-center justify-between">
                <span className="bg-blue-100 text-blue-900 font-bold px-4 py-2 rounded-md text-sm uppercase tracking-wider">
                    Question {currentQ + 1}
                </span>
                <span className="text-slate-500 font-medium">
                    Total: {paper.questions.length}
                </span>
            </div>

            {/* Question Text */}
            <h2 className="text-2xl font-bold text-slate-800 mb-8 leading-snug">
              {q.text}
            </h2>

            {/* OPTIONS GRID */}
            <div className="grid gap-4 mb-8">
              {q.options.map((opt: any) => {
                 const isSelected = answers[currentQ] === opt.id;
                 const isCorrect = opt.id === q.correctOptionId;
                 
                 // --- COLOR LOGIC ---
                 let cardStyle = "bg-slate-50 border-2 border-slate-200 hover:border-blue-400 hover:bg-white text-slate-700"; // Default
                 let circleStyle = "bg-white border-slate-300 text-slate-500";

                 if (showResult) {
                    if (isCorrect) {
                        cardStyle = "bg-green-100 border-green-600 text-green-900 font-bold"; 
                        circleStyle = "bg-green-600 text-white border-green-600";
                    } else if (isSelected) {
                        cardStyle = "bg-red-100 border-red-600 text-red-900 font-bold"; // WRONG = DARK RED
                        circleStyle = "bg-red-600 text-white border-red-600";
                    } else {
                        cardStyle = "opacity-50 grayscale";
                    }
                 } else {
                    if (isSelected) {
                        cardStyle = "bg-yellow-400 border-yellow-500 text-black font-bold shadow-md transform scale-[1.01]"; // SELECTED = YELLOW
                        circleStyle = "bg-black text-yellow-500 border-black";
                    }
                 }

                 return (
                   <button 
                     key={opt.id} 
                     onClick={() => handleOptionClick(opt.id)} 
                     className={`p-4 rounded-lg text-left transition-all duration-200 flex items-center gap-4 group ${cardStyle}`}
                   >
                     <span className={`flex-shrink-0 w-10 h-10 flex items-center justify-center rounded-full font-bold text-lg border-2 ${circleStyle}`}>
                       {opt.id}
                     </span>
                     <span className="text-lg">{opt.text}</span>
                   </button>
                 );
              })}
            </div>

            {/* SOLUTION BOX */}
            {showResult && (
                <div className="bg-blue-50 p-6 rounded-xl border-l-8 border-blue-900 mb-8">
                    <h3 className="text-blue-900 font-bold mb-2 flex items-center gap-2 text-lg">
                       💡 Explanation
                    </h3>
                    <p className="text-blue-800 leading-relaxed text-md">{q.solution}</p>
                </div>
            )}

            {/* NAVIGATION BUTTONS */}
            <div className="flex justify-between mt-auto pt-8 border-t border-slate-100">
              <button 
                disabled={currentQ === 0} 
                onClick={() => setCurrentQ(currentQ - 1)} 
                className="px-6 py-3 rounded-lg font-bold text-slate-600 bg-slate-200 hover:bg-slate-300 disabled:opacity-50 transition-colors"
              >
                Previous
              </button>
              
              {currentQ === paper.questions.length - 1 && !showResult ? (
                <button 
                  onClick={submitTest} 
                  className="px-10 py-3 bg-red-700 text-white rounded-lg font-bold hover:bg-red-800 shadow-xl shadow-red-200 transition-all hover:scale-105"
                >
                  SUBMIT EXAM
                </button>
              ) : (
                <button 
                  disabled={currentQ === paper.questions.length - 1} 
                  onClick={() => setCurrentQ(currentQ + 1)} 
                  className="px-10 py-3 bg-blue-900 text-white rounded-lg font-bold hover:bg-blue-800 shadow-xl shadow-blue-200 transition-all hover:scale-105"
                >
                  Save & Next
                </button>
              )}
            </div>
          </div>
        </div>

        {/* --- RIGHT: PALETTE (Dark Blue Header) --- */}
        <div className="lg:col-span-3">
          <div className="bg-white rounded-xl shadow-xl border border-slate-200 sticky top-28 overflow-hidden">
            <div className="bg-blue-900 p-4 text-white text-center font-bold tracking-wide">
                QUESTION PALETTE
            </div>
            
            <div className="p-6">
                <div className="grid grid-cols-5 gap-3 max-h-[60vh] overflow-y-auto pr-2 custom-scrollbar">
                {paper.questions.map((_: any, idx: number) => {
                    let btnClass = "bg-slate-100 text-slate-600 border border-slate-300 hover:bg-slate-200"; // Default
                    
                    if (showResult) {
                        if (answers[idx] === paper.questions[idx].correctOptionId) btnClass = "bg-green-600 text-white border-green-700"; // Correct
                        else if (answers[idx]) btnClass = "bg-red-600 text-white border-red-700"; // Wrong
                    } else {
                        if (idx === currentQ) btnClass = "ring-4 ring-yellow-400 bg-white text-blue-900 font-bold border-blue-900 z-10"; // Current
                        else if (answers[idx]) btnClass = "bg-blue-900 text-white border-blue-950"; // Answered
                    }

                    return (
                    <button
                        key={idx}
                        onClick={() => setCurrentQ(idx)}
                        className={`h-11 w-full rounded-md text-sm font-bold transition-all duration-150 ${btnClass}`}
                    >
                        {idx + 1}
                    </button>
                    );
                })}
                </div>
                
                {/* LEGEND */}
                <div className="mt-6 space-y-3 text-sm font-semibold text-slate-600 border-t pt-4">
                    <div className="flex items-center gap-3"><div className="w-4 h-4 rounded bg-blue-900"></div> Answered</div>
                    <div className="flex items-center gap-3"><div className="w-4 h-4 rounded ring-4 ring-yellow-400 bg-white border border-gray-400"></div> Current</div>
                    <div className="flex items-center gap-3"><div className="w-4 h-4 rounded bg-slate-200 border border-slate-300"></div> Not Visited</div>
                </div>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}