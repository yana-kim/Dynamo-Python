# Get Crop Corners
# IN[0]: view (the elevation view, from Viewport.View)
# OUT:   list of Dynamo Points, one per corner of the current crop region,
#        in model coordinates and project units (4 points for a rectangular crop),
#        or None if the view has no crop shape

import clr
clr.AddReference("RevitAPI")
import Autodesk

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.GeometryConversion)

view = UnwrapElement(IN[0])
OUT = None

if view is not None:
    shapes = view.GetCropRegionShapeManager().GetCropShape()
    # CPython3 may hand back a Python list instead of a .NET list, so use list()/len()
    shapes = list(shapes) if shapes is not None else []
    if len(shapes) > 0:
        # The first loop is the crop boundary; each curve's start point is a corner
        OUT = [crv.GetEndPoint(0).ToPoint() for crv in shapes[0]]