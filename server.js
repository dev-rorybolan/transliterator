import express from "express";
import cors from "cors";
import { exec } from "child_process";

const app = express();
app.use(cors()); // <--- allow cross-origin requests

app.get("/run-command", (req, res) => {
    const cmd = req.query.cmd;
    exec(cmd, (err, stdout, stderr) => {
        if (err) return res.status(500).send(stderr);
        res.send(stdout);
    });
});

app.listen(3001, () => console.log("Server running on port 3001"));
