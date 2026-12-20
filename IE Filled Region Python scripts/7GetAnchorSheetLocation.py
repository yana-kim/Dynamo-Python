# Get Anchor Sheet Location
# IN[0]: viewport (from Select Model Element)
# IN[1]: anchor (Dynamo Point, the inner rectangle's center from Task 6)
# OUT:   the anchor's location on the sheet, as a Revit XYZ in sheet
#        coordinates (internal feet), or None if anything is missing.
#        Read BEFORE the crop changes; Task 9 compares against it.

import clr
clr.AddReference("RevitAPI")
import Autodesk

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.GeometryConversion)

doc = DocumentManager.Instance.CurrentDBDocument

viewport = UnwrapElement(IN[0])
anchor = IN[1]
OUT = None

if viewport is not None and anchor is not None:
    view = doc.GetElement(viewport.ViewId)
    p = anchor.ToXyz()  # project units -> internal feet

    # Model -> view projection, then projection -> sheet
    transforms = list(view.GetModelToProjectionTransforms())
    if len(transforms) > 0:
        model_to_proj = transforms[0].GetModelToProjectionTransform()
        proj_to_sheet = viewport.GetProjectionToSheetTransform()
        OUT = proj_to_sheet.OfPoint(model_to_proj.OfPoint(p))