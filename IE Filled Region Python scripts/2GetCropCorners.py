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
    shapes = list(shapes) if shapes is not None else []
    if len(shapes) > 0:
        OUT = [crv.GetEndPoint(0).ToPoint() for crv in shapes[0]]