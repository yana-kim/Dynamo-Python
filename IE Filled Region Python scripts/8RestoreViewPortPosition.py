# Restore Viewport Position
# IN[0]: viewport (from Select Model Element)
# IN[1]: anchor (Dynamo Point from Task 6, the same point used in Task 7)
# IN[2]: sheetLoc0 (from Get Anchor Sheet Location, recorded before the crop changed)
# IN[3]: wait (OUT of Set Crop Shape), so this runs only after the crop has changed
# OUT:   the viewport, or None if nothing was done
#
# After the crop changes, Revit keeps the viewport's box center fixed, which
# shifts the drawing on the sheet. This finds where the anchor point ended up
# and moves the viewport back so the anchor sits exactly where it was.

import clr
clr.AddReference("RevitAPI")
import Autodesk

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager
from RevitServices.Transactions import TransactionManager

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.GeometryConversion)

doc = DocumentManager.Instance.CurrentDBDocument

viewport_in = IN[0]
viewport = UnwrapElement(viewport_in)
anchor = IN[1]
sheet_loc0 = IN[2]
wait = IN[3]
OUT = None


def sheet_location(vp, model_pt):
    # Same math as Get Anchor Sheet Location: model -> projection -> sheet
    view = doc.GetElement(vp.ViewId)
    transforms = list(view.GetModelToProjectionTransforms())
    if len(transforms) == 0:
        return None
    model_to_proj = transforms[0].GetModelToProjectionTransform()
    proj_to_sheet = vp.GetProjectionToSheetTransform()
    return proj_to_sheet.OfPoint(model_to_proj.OfPoint(model_pt))


if viewport is not None and anchor is not None and sheet_loc0 is not None and wait is not None:
    TransactionManager.Instance.EnsureInTransaction(doc)

    # The new crop must be applied before the viewport's transforms are current
    doc.Regenerate()

    sheet_loc1 = sheet_location(viewport, anchor.ToXyz())
    if sheet_loc1 is not None:
        # CPython3 doesn't support +/- on Revit XYZ, so use the methods
        delta = sheet_loc0.Subtract(sheet_loc1)

        if delta.GetLength() > 1e-9:
            # A pinned viewport can't be moved; unpin, move, then restore the pin
            was_pinned = viewport.Pinned
            if was_pinned:
                viewport.Pinned = False

            viewport.SetBoxCenter(viewport.GetBoxCenter().Add(delta))

            if was_pinned:
                viewport.Pinned = True

        OUT = viewport_in

    TransactionManager.Instance.TransactionTaskDone()