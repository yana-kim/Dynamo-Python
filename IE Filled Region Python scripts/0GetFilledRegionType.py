# Get Filled Region Type
# IN[0]: typeName (string), e.g. "Solid White"
# OUT:   the matching FilledRegionType, or None if no type has that name
# Matching ignores capitalization and extra spaces.

import clr
clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import FilteredElementCollector, FilledRegionType, BuiltInParameter

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.Elements)

doc = DocumentManager.Instance.CurrentDBDocument


def norm(s):
    return " ".join(str(s).split()).lower()


def type_name(t):
    # Read the name from its parameter; more reliable than t.Name in Python 3
    p = t.get_Parameter(BuiltInParameter.SYMBOL_NAME_PARAM)
    return p.AsString() if p else ""


target = norm(IN[0]) if IN[0] else None
match = None

if target:
    for t in FilteredElementCollector(doc).OfClass(FilledRegionType):
        if norm(type_name(t)) == target:
            match = t
            break

OUT = match.ToDSType(True) if match else None