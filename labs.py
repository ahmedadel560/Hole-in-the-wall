"""The two networks from the labs. Replace them with your own lab code if it differs."""
import cv2
import torch
from torchvision.models import detection, segmentation

seg_net = segmentation.lraspp_mobilenet_v3_large(weights="DEFAULT").eval()
det_net = detection.ssdlite320_mobilenet_v3_large(weights="DEFAULT").eval()


def to_tensor(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    return torch.from_numpy(rgb).permute(2, 0, 1).float() / 255


def person_prob(frame):
    """Lab 8: the probability (0 to 1) that each pixel is a person."""
    mean = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    with torch.no_grad():
        out = seg_net(((to_tensor(frame) - mean) / std)[None])["out"][0]
    return out.softmax(0)[15].numpy()  # class 15 is "person"


def detect(frame):
    """Lab 5: boxes (x1, y1, x2, y2) around the people."""
    with torch.no_grad():
        out = det_net([to_tensor(frame)])[0]
    keep = (out["labels"] == 1) & (out["scores"] > 0.5)  # label 1 is "person"
    return out["boxes"][keep].int().tolist()
