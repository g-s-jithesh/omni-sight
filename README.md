# Omni-Sight 👁️

An expert-level, real-time desktop AI copilot built on a zero-freeze Python architecture. Instead of waiting for users to manually trigger screenshots or prompts, **Omni-Sight** uses computer vision to autonomously detect structural shifts on your screen (e.g., a sudden terminal traceback or a critical visual event in a game) and projects contextual AI insights seamlessly onto your desktop via a transparent UI overlay.

## 🚀 The Architecture (Zero-Cost & Zero-Freeze)

Recruiters note: This pipeline was engineered explicitly to demonstrate high-speed, rate-limit aware multimodal data flow without relying on heavy or expensive enterprise infrastructure.

1. **Producer Queue**: `mss` continuously captures screen frames up to 10 FPS asynchronously.
2. **Visual Change Detection (VCD)**: Instead of expensive SSIM, frames are immediately converted to grayscale and run through OpenCV `absdiff` and `count_nonzero` logic to ensure we are only tracking meaningful structural shifts.
3. **Dynamic Debouncing**: To adhere safely to the **free tier** limits of the Gemini 2.5 Flash API (15 req/min), an internal debouncer throttles outgoing payload requests even during massive, cascading UI transitions.
4. **Multimodal Evaluation**: When a meaningful frame is confirmed, the BGR buffer is processed and dispatched to `gemini-2.5-flash` in-memory with context prompts.
5. **Non-Blocking UI**: Using `PyQt6` and Python's `ThreadPoolExecutor`, the heavy matrix operations and network I/O run on separate threads, entirely neutralizing UI freezing or input lag.

## 🛠️ Setup (PC Desktop Engine)

1. Clone the repository to your local machine.
2. Create a virtual environment: `python -m venv venv` and activate it.
3. Install the engine dependencies: `pip install -r requirements.txt`
4. Add your API Key into an `.env` file at the root: `GEMINI_API_KEY=YOUR_KEY`
5. Run the engine: `python main.py`

## 🌐 The GitHub Pages Web Demo
If you are reviewing this repository without a Python environment, you can view the simulated architecture on our GitHub Pages branch/deployment. 

The React application (found inside `web-demo/`) visually demystifies the technical flow by simulating the VCD Diff Ratios, active thread counters, and API debouncer constraints acting in real-time.
