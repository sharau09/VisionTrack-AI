# VisionTrack AI
### Enterprise Visual Asset Intelligence, Multi-Object Tracking & Zone Monitoring

VisionTrack AI is an extensible computer-vision platform for detecting objects in images and video, tracking them across frames, recording zone events, and exposing results through an API and operator dashboard.

> **Status:** Engineering starter implementation. It includes YOLO inference and tracking integrations, polygon zone-event primitives, a FastAPI service, a Streamlit dashboard, tests, Docker configuration, and an evaluation protocol. Benchmark results and production readiness must be established by running the workflow on documented data.

## Capabilities
- YOLO-based object detection with configurable confidence and class filters.
- Multi-object tracking with per-video track IDs using ByteTrack.
- Polygon-based zone entry and exit event primitives.
- Separate concepts for object classes, temporary track IDs, and verified business asset identities.
- FastAPI inference endpoints and a Streamlit operator dashboard.
- Environment-based configuration, Docker, and GitHub Actions CI.

## Architecture
```mermaid
flowchart TD
  A[Image / Video / Camera] --> B[OpenCV Frame Reader]
  B --> C[YOLO Detector]
  C --> D[ByteTrack Multi-object Tracker]
  D --> E[Zone & Event Engine]
  E --> F[Asset Event Store]
  F --> G[FastAPI]
  G --> H[Streamlit Dashboard]
  G --> I[PostgreSQL - future integration]
```

## Quick start
Python 3.10–3.12 recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. Add authorized media to `assets/`, then run:

```bash
python -m visiontrack.cli detect --source assets/sample.jpg
python -m visiontrack.cli track --source assets/sample.mp4
```

The first run downloads the configured pretrained YOLO weights. Media and model weights are git-ignored and are not included in this repository.

## Run the API and dashboard
```bash
uvicorn visiontrack.api.main:app --reload
```
Open `http://127.0.0.1:8000/docs`. In another terminal:

```bash
streamlit run dashboard/app.py
```

Or run the services with Docker:

```bash
docker compose up --build
```

## API
- `GET /health` — service health and model configuration.
- `POST /v1/detect` — upload an image for object detection.
- `POST /v1/track` — upload a video for multi-object tracking.

Example:

```bash
curl -X POST "http://127.0.0.1:8000/v1/detect" -F "file=@assets/sample.jpg"
```

## Tests
Install the lightweight test dependencies and run the unit/API checks:

```bash
pip install -r requirements-test.txt
pytest -q
```

## Data strategy
Use datasets in accordance with their licences and terms:
- **COCO** — broad object-detection baseline.
- **VisDrone** — aerial object detection and tracking.
- **MOT17** — multi-object tracking evaluation.
- **SKU-110K** — dense retail object detection.
- **Custom annotated footage** — equipment-specific categories and operational settings.

Split data by camera, site, or recording session rather than randomly splitting adjacent video frames. Report detection metrics (mAP50, mAP50-95, precision, recall), tracking metrics (HOTA, IDF1, MOTA, ID switches), and systems metrics (FPS, latency, memory). Never publish fabricated scores.

## Critical identity distinction
A tracker ID is temporary and can change after occlusion, camera changes, or tracker resets. It is **not** a verified serial-number-level asset identity. Persistent asset identity requires independent evidence such as QR/barcode/RFID, OCR of labels, a re-identification model trained on labelled examples, or human confirmation.

## Repository layout
```text
visiontrack/
  api/        FastAPI routes and schemas
  core/       Detection, tracking, video and zone logic
  storage/    Development event persistence adapter
  config.py   Environment-backed settings
  cli.py      Command-line interface
dashboard/    Streamlit operator dashboard
tests/        Unit and API tests
configs/      Example zone configuration
docs/         Architecture, identity and evaluation guidance
.github/      CI workflow
```

## Roadmap
- [x] YOLO inference abstraction
- [x] Video tracking integration
- [x] Polygon zone event engine
- [x] FastAPI endpoints
- [x] Streamlit upload dashboard
- [x] Unit tests and CI workflow
- [ ] Domain-specific labelled equipment dataset
- [ ] Visual re-identification and cross-camera identity resolution
- [ ] PostgreSQL repository and migrations
- [ ] Alert delivery, authentication, and role-based access
- [ ] Edge deployment profiling and model quantization

## Privacy and security
Only process footage you are authorized to use. Restrict access to video storage, define retention periods, and provide required notices and consent. This starter does not yet implement production authentication or access control.

## Licence
MIT. Review third-party model and dataset licences independently.
