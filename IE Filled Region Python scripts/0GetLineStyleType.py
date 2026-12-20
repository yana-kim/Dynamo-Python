# Get Line Style
# IN[0]: lineStyleName (string), e.g. "HH_Pen 03"
# OUT:   the matching line style (GraphicsStyle), or None if no line style has that name
# Matching ignores capitalization and extra spaces.

import clr
clr.AddReference("RevitAPI")
from Autodesk.Revit.DB import Category, BuiltInCategory, GraphicsStyleType

clr.AddReference("RevitServices")
from RevitServices.Persistence import DocumentManager

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.Elements)

doc = DocumentManager.Instance.CurrentDBDocument


def norm(s):
    return " ".join(str(s).split()).lower()


target = norm(IN[0]) if IN[0] else None
match = None

if target:
    # Line styles are the subcategories of the Lines category
    lines_cat = Category.GetCategory(doc, BuiltInCategory.OST_Lines)
    for sub in lines_cat.SubCategories:
        if norm(sub.Name) == target:
            match = sub.GetGraphicsStyle(GraphicsStyleType.Projection)
            break

OUT = match.ToDSType(True) if match else None