# Get Elevation Marker Location
# IN[0]: view (the elevation view, from Viewport.View)
# OUT:   Dynamo Point at the center of the elevation marker that hosts this view,
#        in project units, or None if no marker is found.
#        Only X and Y are meaningful; the probe takes its Z from the crop.
#
# Unlike the view plane, the marker stays in the room being elevated even if
# the view's plane has been dragged elsewhere in plan.

import clr
clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import FilteredElementCollector, ElevationMarker, ViewPlan, XYZ

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.GeometryConversion)

doc = DocumentManager.Instance.CurrentDBDocument

view = UnwrapElement(IN[0])
OUT = None


def find_marker(view_id):
    # Each marker holds up to 4 views; find the one holding this view
    target = view_id.Value
    for marker in FilteredElementCollector(doc).OfClass(ElevationMarker):
        for i in range(marker.MaximumViewCount):
            if marker.GetViewId(i).Value == target:
                return marker
    return None


def marker_bounding_box(marker):
    # Markers often have no model bounding box, only one in the plan views
    # that show them, so fall back to the first plan view that has one
    bb = marker.get_BoundingBox(None)
    if bb is not None:
        return bb
    for plan in FilteredElementCollector(doc).OfClass(ViewPlan):
        if plan.IsTemplate:
            continue
        bb = plan and marker.get_BoundingBox(plan)
        if bb is not None:
            return bb
    return None


if view is not None:
    marker = find_marker(view.Id)
    if marker is not None:
        bb = marker_bounding_box(marker)
        if bb is not None:
            center = XYZ((bb.Min.X + bb.Max.X) / 2.0,
                         (bb.Min.Y + bb.Max.Y) / 2.0,
                         (bb.Min.Z + bb.Max.Z) / 2.0)
            OUT = center.ToPoint()  # feet -> project units