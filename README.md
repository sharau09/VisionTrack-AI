<!--

[![CI](https://github.com/sharau09/VisionTrack-AI/actions/workflows/ci.yml/badge.svg)](https://github.com/sharau09/VisionTrack-AI/actions/workflows/ci.yml)
  VisionTrack AI
  A clean, technical README designed for GitHub rendering.
-->

<div align="center">

# 🎯 VisionTrack AI

### See More. Track Smarter. Protect Every Asset.

**An intelligent computer-vision platform for object detection, multi-object tracking, and visual zone monitoring.**

<br/>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![YOLO](https://img.shields.io/badge/YOLO-Ultralytics-8B5CF6?style=for-the-badge)](https://docs.ultralytics.com/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

<br/>

[Overview](#-overview) · [Features](#-core-capabilities) · [Architecture](#-system-architecture) · [Setup](#-getting-started) · [API](#-api-reference) · [Roadmap](#-roadmap)

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:0F172A,50:1D4ED8,100:38BDF8&height=3&section=header" width="100%" alt=""/>

</div>

## ✦ Overview

VisionTrack AI transforms visual data into actionable asset intelligence. It analyzes images and video, detects objects, follows them across frames, and provides the building blocks for monitoring movement through defined operational zones.

Designed around practical computer-vision workflows, the project combines a YOLO detection pipeline, ByteTrack-based tracking, a zone-event engine, a FastAPI service, and a Streamlit interface.

> **Project status — Working engineering prototype**
>
> The repository includes YOLO inference integration, video tracking, polygon zone-event logic, API endpoints, a Streamlit upload interface, tests and container configuration. It is not a production surveillance or asset-management product. Domain-specific equipment recognition, persistent physical asset identity, production alerting and deployment hardening remain future work.

## ✨ Core Capabilities

<table>
<tr>
<td width="50%">

### 👁️ Object Detection
- YOLO-based visual detection
- Confidence and IoU thresholds
- Class-aware predictions
- Bounding-box coordinates

</td>
<td width="50%">

### 🧭 Multi-Object Tracking
- ByteTrack integration
- Frame-level track identifiers
- Object trajectories in video
- Tracking output for downstream analysis

</td>
</tr>
<tr>
<td width="50%">

### 📍 Zone Intelligence
- Configurable polygon zones
- Zone entry and exit events
- Frame-based event metadata
- Foundation for restricted-area monitoring

</td>
<td width="50%">

### 📊 Operator Interface
- Streamlit upload dashboard
- FastAPI inference endpoints
- Structured detection responses
- Health endpoint and service configuration

</td>
</tr>
</table>

## 🏗️ System Architecture

<div align="center">

```mermaid
flowchart TB
    A["📹 Visual Input<br/>Images · Video · Camera Streams"] --> B["OpenCV<br/>Frame Processing"]
    B --> C["YOLO<br/>Object Detection"]
    C --> D["ByteTrack<br/>Multi-Object Tracking"]
    D --> E["Zone Event Engine<br/>Entry · Exit · Movement"]
    E --> F["Event Storage<br/>Development Adapter"]
    F --> G["FastAPI<br/>Inference Services"]
    G --> H["Streamlit<br/>Operator Dashboard"]
    G -. future integration .-> I[("PostgreSQL")]
```

</div>

| Layer | Implementation |
|---|---|
| Visual processing | OpenCV, NumPy |
| Detection | Ultralytics YOLO |
| Tracking | ByteTrack |
| Model runtime | PyTorch |
| Zone processing | Python polygon geometry |
| Backend | FastAPI, Pydantic |
| Dashboard | Streamlit |
| Configuration | Environment variables |
| Packaging | Docker, Docker Compose |
| Quality checks | Pytest, GitHub Actions |

## 🧠 How It Works

1. **Ingest** — receive an image or an authorized video file.
2. **Process** — prepare visual input for model inference.
3. **Detect** — predict object classes, confidence scores, and bounding boxes.
4. **Track** — associate detections across video frames using tracker IDs.
5. **Analyze zones** — evaluate object-center positions against configured polygons and emit entry/exit events.
6. **Serve results** — expose inference output through the API and operator dashboard.

### Important: Track ID ≠ Asset ID

A tracking ID is temporary and belongs to a tracking session. It can change after occlusion, tracker reset, or a camera transition. A permanent physical asset identity requires independent verification, such as a QR/barcode, RFID, label OCR, or a validated visual re-identification workflow.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sharau09/VisionTrack-AI.git
cd VisionTrack-AI
```

### 2. Create a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the environment

Copy `.env.example` to `.env` and adjust values as needed.

| Variable | Default | Description |
|---|---|---|
| `VISIONTRACK_MODEL` | `yolo11n.pt` | Model weights or model path |
| `VISIONTRACK_CONFIDENCE` | `0.35` | Detection confidence threshold |
| `VISIONTRACK_IOU` | `0.50` | NMS IoU threshold |
| `VISIONTRACK_DEVICE` | `cpu` | Inference device |
| `VISIONTRACK_TRACKER` | `bytetrack.yaml` | Tracking configuration |
| `MAX_UPLOAD_MB` | `200` | API upload limit |

### 5. Add your test media

Place authorized images or videos inside `assets/`.

Example expected local files:

```text
assets/
├── sample.jpg
└── sample.mp4
```

Media and model weights are intentionally excluded from Git.

### 6. Run object detection

```bash
python -m visiontrack.cli detect --source assets/sample.jpg
```

### 7. Run video tracking

```bash
python -m visiontrack.cli track --source assets/sample.mp4
```

The first inference run may download the configured pretrained YOLO weights.

## ⚡ Run the Application

### Start the FastAPI backend

```bash
uvicorn visiontrack.api.main:app --reload
```

- API base: `http://127.0.0.1:8000`
- Interactive API docs: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

### Start the Streamlit dashboard

Open a second terminal:

```bash
streamlit run dashboard/app.py
```

The dashboard is available at `http://localhost:8501`.

### Run with Docker

```bash
docker compose up --build
```

The default Compose configuration starts the API and dashboard. PostgreSQL is an optional profile and is not yet wired into application persistence.

## 🔌 API Reference

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Check API health and model configuration |
| `POST` | `/v1/detect` | Submit an image for object detection |
| `POST` | `/v1/track` | Submit a video for object tracking |

**Example — image detection**

```bash
curl -X POST "http://127.0.0.1:8000/v1/detect" \
  -F "file=@assets/sample.jpg"
```

## 🗂️ Dataset & Evaluation Strategy

A robust asset intelligence system depends on representative data, annotation quality, and leakage-resistant evaluation.

| Dataset | Potential use |
|---|---|
| COCO | General-purpose object detection baseline |
| VisDrone | Crowded-scene detection and tracking research |
| MOT17 | Multi-object tracking evaluation |
| SKU-110K | Dense retail object detection |
| Custom annotated footage | Domain-specific equipment and asset classes |

Always review dataset licences, attribution requirements, and permitted use before downloading or redistributing data.

### Recommended metrics

| Area | Metrics |
|---|---|
| Detection | mAP50, mAP50-95, precision, recall |
| Tracking | HOTA, IDF1, MOTA, ID switches |
| Runtime | FPS, inference latency, memory usage |
| Operations | False alerts per camera-hour, missed zone events |

**Evaluation discipline:** split by camera, site, or recording session instead of randomly splitting adjacent video frames. Keep a held-out test set and publish only metrics actually measured on that set. No benchmark scores are claimed by this repository.

More detail: [Data & Evaluation Protocol](docs/DATA_AND_EVALUATION.md).

## 📁 Project Structure

```text
VisionTrack-AI/
│
├── visiontrack/
│   ├── api/                 # FastAPI routes and schemas
│   ├── core/                # Detection, tracking and zone logic
│   ├── storage/              # Development event store
│   ├── config.py             # Environment configuration
│   └── cli.py                # Command-line interface
│
├── dashboard/
│   └── app.py                # Streamlit operator dashboard
│
├── tests/                    # Unit and API tests
├── configs/                  # Example zone configuration
├── docs/                     # Architecture and evaluation notes
├── assets/                   # Local media (not committed)
├── outputs/                  # Generated outputs (not committed)
│
├── .github/workflows/        # CI pipeline
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-test.txt
├── .env.example
└── README.md
```

## 🧪 Tests & Quality Checks

Install the test dependencies:

```bash
pip install -r requirements-test.txt
```

Run the test suite:

```bash
pytest -q
```

GitHub Actions is configured to run the tests on pushes and pull requests. Check the Actions tab for the latest workflow result.

## 🛣️ Roadmap

- [x] YOLO detection abstraction
- [x] Video tracking integration
- [x] Polygon zone-event engine
- [x] FastAPI inference endpoints
- [x] Streamlit upload dashboard
- [x] Initial unit tests and CI workflow
- [ ] Custom annotated equipment dataset and fine-tuning
- [ ] Persistent asset registry and verified identity matching
- [ ] Cross-camera re-identification
- [ ] PostgreSQL persistence and schema migrations
- [ ] Configurable alert rules and delivery integrations
- [ ] Authentication, authorization, and audit logging
- [ ] Edge inference profiling and model optimization

## 🔐 Privacy & Responsible Use

- Process only footage you are authorized to use.
- Provide required notices and obtain applicable consent.
- Restrict access to video files and generated outputs.
- Establish retention and deletion policies.
- Avoid unnecessary collection of personally identifiable information.

This repository is an engineering starter and does not yet include production authentication, access control, or a full privacy-management layer.

## 📚 Technical References

- [Ultralytics documentation](https://docs.ultralytics.com/)
- [OpenCV documentation](https://docs.opencv.org/)
- [PyTorch documentation](https://pytorch.org/docs/)
- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Streamlit documentation](https://docs.streamlit.io/)

## 📄 License

Distributed under the MIT License. See [LICENSE](LICENSE). Review third-party model and dataset terms separately.

---

<div align="center">

### Built to turn visual data into operational intelligence.

**VisionTrack AI** · Computer Vision · AI Engineering

<sub>Maintained by <a href="https://github.com/sharau09">Sharau Jagtap</a></sub>

</div>
