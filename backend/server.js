const express = require('express');
const { spawn } = require('child_process');
const redis = require('redis');
const cors = require('cors');
const path = require('path');

const app = express();
app.use(cors());
app.use(express.json());

const client = redis.createClient({
    url: 'redis://localhost:6379'
});
client.on('error', err => console.log('Redis Error:', err));
client.connect();

app.post('/api/predict', async (req, res) => {
    const { text } = req.body;
    if (!text) return res.status(400).json({ error: "Text required" });

    try {
        const prediction = await new Promise((resolve, reject) => {
            const py = spawn('python', [path.join(__dirname, 'predict.py'), text]);

            let output = '';
            py.stdout.on('data', data => output += data.toString());
            py.stderr.on('data', data => console.error(data.toString()));

            py.on('close', code => {
                if (code !== 0) reject("Python error");
                else resolve(output.trim() || "Unknown Card");
            });
        });

        const entry = {
            text: text,
            card: prediction,
            timestamp: new Date().toISOString()
        };

        await client.lPush('tarot_history', JSON.stringify(entry));
        await client.lTrim('tarot_history', 0, 999); // keep last 1000

        res.json({ card: prediction, timestamp: entry.timestamp });
    } catch (err) {
        res.status(500).json({ error: "Prediction failed" });
    }
});

app.get('/api/history', async (req, res) => {
    const raw = await client.lRange('tarot_history', 0, -1);
    const history = raw.map(JSON.parse).reverse();
    res.json(history);
});

app.listen(5000, () => console.log('Backend → http://localhost:5000'));