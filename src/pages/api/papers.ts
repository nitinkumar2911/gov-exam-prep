import { NextApiRequest, NextApiResponse } from 'next';
import mongoose from 'mongoose';
import dbConnect from '../../lib/db'; 
import Paper from '../../models/Paper';

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  try {
    await dbConnect();

    // --- SPY CODE STARTS HERE ---
    console.log("--------------------------------------------------");
    console.log("🔥 CONNECTED TO DB NAME:", mongoose.connection.db ? mongoose.connection.db.databaseName : "Unknown");
    console.log("🔥 LOOKING IN COLLECTION:", Paper.collection.name);
    
    const count = await Paper.countDocuments({});
    console.log("🔥 DOCUMENTS FOUND:", count);
    
    const allPapers = await Paper.find({});
    console.log("🔥 ACTUAL DATA:", JSON.stringify(allPapers).substring(0, 100) + "...");
    console.log("--------------------------------------------------");
    // --- SPY CODE ENDS HERE ---

    res.status(200).json({ success: true, data: allPapers });
  } catch (error) {
    console.error("❌ API ERROR:", error);
    res.status(500).json({ success: false, error: "Server Error" });
  }
}