# Set Crop Shape
# IN[0]: view (from Element.SetParameterByName "Crop View" = true)
# IN[1]: crop (Dynamo Polygon from Task 6, the rectangle 1' beyond the boundaries)
# IN[2]: wait (sheetLoc0 from Get Anchor Sheet Location)
#        Ensures the anchor is read before the crop changes. If it is null,
#        the crop is NOT changed, so the viewport can never shift unrecorded.
# OUT:   the view, or None if the crop was not set

import clr
clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import CurveLoop

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager
from RevitServices.Transactions import TransactionManager

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.GeometryConversion)

doc = DocumentManager.Instance.CurrentDBDocument

view_in = IN[0]
view = UnwrapElement(view_in)
crop = IN[1]
wait = IN[2]
OUT = None

if view is not None and crop is not None and wait is not None:
    # Dynamo Polygon -> Revit CurveLoop (ToRevitType converts project units to feet)
    loop = CurveLoop()
    for crv in crop.Curves():
        loop.Append(crv.ToRevitType())

    manager = view.GetCropRegionShapeManager()
    if manager.IsCropRegionShapeValid(loop):
        TransactionManager.Instance.EnsureInTransaction(doc)
        manager.SetCropShape(loop)
        TransactionManager.Instance.TransactionTaskDone()
        OUT = view_in