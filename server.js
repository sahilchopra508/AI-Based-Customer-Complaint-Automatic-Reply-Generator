const express = require("express");
const path = require("path");
const cors = require("cors");
const { spawn } = require("child_process");

const app = express();
const PORT = process.env.PORT || 3000;
const PYTHON_CMD = process.env.PYTHON || "python";

app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname)));

app.post("/classify", (req, res) => {
  const complaint = (req.body?.complaint || "").trim();

  if (!complaint) {
    return res.status(400).json({
      success: false,
      error: "Complaint text is required",
    });
  }

  const pyProcess = spawn(PYTHON_CMD, ["bridge.py"]);
  let stdout = "";
  let stderr = "";

  pyProcess.stdout.on("data", (data) => {
    stdout += data.toString();
  });

  pyProcess.stderr.on("data", (data) => {
    stderr += data.toString();
  });

  pyProcess.on("error", (err) => {
    console.error("Failed to start Python process:", err);
    res.status(500).json({
      success: false,
      error: "Failed to start Python process",
    });
  });

  pyProcess.on("close", () => {
    if (stderr) {
      console.error("Python stderr:", stderr);
    }

    try {
      const result = JSON.parse(stdout || "{}");
      if (!result.success) {
        return res.status(500).json({
          success: false,
          error: result.error || "Unknown error from classifier",
        });
      }
      res.json(result);
    } catch (error) {
      console.error("Failed to parse Python output:", error, stdout);
      res.status(500).json({
        success: false,
        error: "Failed to parse classifier output",
      });
    }
  });

  pyProcess.stdin.write(JSON.stringify({ complaint }));
  pyProcess.stdin.end();
});

app.listen(PORT, () => {
  console.log(`Express server running at http://localhost:${PORT}`);
});



