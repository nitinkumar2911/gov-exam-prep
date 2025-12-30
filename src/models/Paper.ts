import mongoose from 'mongoose';

const PaperSchema = new mongoose.Schema({
  title: String,
  exam_date: String,
  shift: String,
  duration_mins: Number,
  questions: [{
    text: String,
    options: [{ id: String, text: String }],
    correctOptionId: String,
    solution: String
  }],
  createdAt: { type: Date, default: Date.now }
}, { collection: 'papers' });  // <--- THIS FIXES THE "EMPTY LIST" PROBLEM

export default mongoose.models.Paper || mongoose.model('Paper', PaperSchema);