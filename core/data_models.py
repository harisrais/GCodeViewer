"""Shared geometry and print data models, independent of the user interface."""
from __future__ import annotations

from dataclasses import dataclass, field

Point = tuple[float, float]
Segment = tuple[Point, Point]

FEATURES = {
    'Outer wall': '#f0b429',
    'Inner wall': '#34b878',
    'Infill': '#e25c54',
    'Top surface': '#438bd8',
    'Bottom surface': '#a77ad9',
    'Support / adhesion': '#37bfc2',
    'Other extrusion': '#8695a7',
}


@dataclass
class Layer:
    z: float
    paths: dict[str, list[Segment]] = field(default_factory=dict)

    def add(self, feature: str, segments: list[Segment]) -> None:
        self.paths.setdefault(feature, []).extend(segments)

    @property
    def segment_count(self) -> int:
        return sum(map(len, self.paths.values()))


@dataclass
class PrintModel:
    filename: str
    layers: list[Layer]
    bounds: tuple[float, float, float, float]
    bed_bounds: tuple[float, float, float, float] | None
    slicer: str = ''
    printer: str = ''
    warnings: list[str] = field(default_factory=list)


