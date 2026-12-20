# Get View Frame
# IN[0]: view (the elevation view, from Viewport.View)
# OUT:   [origin, right, up, viewDir]
#        origin  - Dynamo Point on the view plane, in project units
#        right   - Dynamo Vector, the view's left-to-right direction
#        up      - Dynamo Vector, the view's bottom-to-top direction
#        viewDir - Dynamo Vector, points TOWARD the viewer (out of the screen)

import clr
clr.AddReference("RevitAPI")
import Autodesk

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.GeometryConversion)

view = UnwrapElement(IN[0])

if view is None:
    OUT = None
else:
    origin = view.Origin.ToPoint()               # converts feet to project units
    right = view.RightDirection.ToVector()       # unit vectors, no conversion needed
    up = view.UpDirection.ToVector()
    viewDir = view.ViewDirection.ToVector()
    OUT = [origin, right, up, viewDir]