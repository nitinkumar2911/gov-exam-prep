import { useEffect, useState } from 'react';
import Link from 'next/link';

export default function Home() {
  const [papers, setPapers] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/papers')
      .then((res) => res.json())
      .then((data) => {
        setPapers(data.data);
        setLoading(false);
      })
      .catch((err) => console.error("Failed to load papers", err));
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <h1 className="text-3xl font-bold text-center mb-8 text-blue-900">
        🇮🇳 Govt Exam Preparation Portal
      </h1>
      
      <div className="max-w-4xl mx-auto grid gap-4">
        {loading ? (
           <p className="text-center text-gray-500">Loading exams...</p>
        ) : papers.length === 0 ? (
          <div className="text-center p-8 bg-white rounded shadow">
             <p className="text-gray-500 mb-2">No exams found.</p>
             <p className="text-sm text-gray-400">Run your Python script to upload questions.</p>
          </div>
        ) : (
          papers.map((paper: any) => (
            <Link key={paper._id} href={`/exam/${paper._id}`} className="block group">
              <div className="bg-white p-6 rounded-lg shadow hover:shadow-md transition border-l-4 border-blue-500 group-hover:border-blue-700">
                <h2 className="text-xl font-bold group-hover:text-blue-700">{paper.title}</h2>
                <div className="flex gap-4 mt-2 text-sm text-gray-600">
                   <span>📅 {paper.exam_date}</span>
                   <span>⏰ {paper.shift}</span>
                   <span>📝 {paper.questions.length} Questions</span>
                </div>
              </div>
            </Link>
          ))
        )}
      </div>
    </div>
  );
}