# Data & Evaluation Protocol

## Dataset selection
- COCO: broad object classes and initial baseline.
- VisDrone: aerial scenes and tracking.
- MOT17: multi-object tracking evaluation.
- SKU-110K: dense retail object detection.
- Domain dataset: collect and annotate authorized warehouse, factory, or campus footage for target assets.

Check each dataset's official licence, attribution, and permitted use before downloading or redistributing it.

## Annotation schema
Record image_id, camera_id, sequence_id, timestamp, class_id, bbox_xyxy, track_id, and optional asset_reference_id. Only populate asset_reference_id when identity is independently verified.

## Split policy
Split by site, camera, or recording session rather than randomly splitting adjacent video frames. Keep a locked test set. Document class imbalance and annotation quality checks.

## Metrics
Detection: mAP50, mAP50-95, precision, recall, per-class AP.
Tracking: HOTA, IDF1, MOTA, ID switches, track fragmentation.
Systems: frames/second, end-to-end latency, memory, GPU utilization.
Operational: false alerts per camera-hour, missed zone events, alert acknowledgement time.

## Reporting
Record model weights, package versions, device, image size, confidence/IoU thresholds, dataset version, split manifest, and random seed. Do not report scores until measured on a held-out set.
