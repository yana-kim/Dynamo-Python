# Set Region Line Style
# IN[0]: region (from Create Frame Region)
# IN[1]: lineStyle (from Get Line Style)
# OUT:   the region, or None if the line style couldn't be applied
#
# The Revit API applies one line style to every boundary edge of a filled
# region. The outer edges sit beyond the crop and are clipped, so only the
# inner edges print.

import clr
clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import FilledRegion

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager
from RevitServices.Transactions import TransactionManager

doc = DocumentManager.Instance.CurrentDBDocument

region_in = IN[0]
region = UnwrapElement(region_in)
line_style = UnwrapElement(IN[1])
OUT = None

if region is not None and line_style is not None:
    style_id = line_style.Id

    if FilledRegion.IsValidLineStyleIdForFilledRegion(doc, style_id):
        TransactionManager.Instance.EnsureInTransaction(doc)
        region.SetLineStyleId(style_id)
        TransactionManager.Instance.TransactionTaskDone()
        OUT = region_in