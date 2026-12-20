# Get Filled Region Type
# IN[0]: typeName (string), e.g. "Solid White"
# OUT:   the matching FilledRegionType, or None if no type has that name
# Matching ignores capitalization and extra spaces.

# clr = Common Language Runtime, an engine that runs .NET libraries
# clr  itself a *module*, i.e. a bridge that allows Python to run .NET libraries
import clr
# load RevitAPI.dll (a file)
clr.AddReference("RevitAPI")
# now that we have the Revit API, we can call the Autodesk.Revit.DB namespace, which is within the Revit API assembly. import  2 classes and 1 enumeration
from Autodesk.Revit.DB import FilteredElementCollector, FilledRegionType, BuiltInParameter

# Add RevitServices, a DLL that ships with Dynamo to help Dynamo talk to the Revit document
clr.AddReference("RevitServices")
# from RevitServices, load Persistence, a namespace (i.e. a folder)
# from Persistence, import DocumentManager, a class to keep track of the current Revit session
from RevitServices.Persistence import DocumentManager

# add RevitNodes, a DLL shipped with Dynamo that can convert RevitAPI elements into Dynamo wrapper elements that travel in wires
clr.AddReference("RevitNodes")
# import Dynamo's namespace (folder) for Revit
import Revit
# from Dynamo's Revit, add "extension methods" , to convert RevitAPI  elements to Dynamo's
clr.ImportExtensions(Revit.Elements)

# Set the current document to doc (only one instance). it serves as the dataset that every script runs against.
doc = DocumentManager.Instance.CurrentDBDocument

# norm is a function that accepts a string s and normalizes it
# ex if input is " Solid White", it'll become "solid white"
def norm(s):
    # str(s) makes sure its a string
    # .split() removes whitespace
    # " ".join(...) glues the pieces back together with one space between each
    # .lower() makes it lowercase
    return " ".join(str(s).split()).lower() 

# type_name receives a FilledRegionType t and returns the TypeName
def type_name(t):
    # extracts that Type Name from the Filled Region (ex. "Solid White") as p
    # SYMBOL_NAME_PARAM = Type Name
    p = t.get_Parameter(BuiltInParameter.SYMBOL_NAME_PARAM)
    # reads p's value and returns it, if it exists, or empty string if it doesn't
    return p.AsString() if p else ""

# if there's an input IN[0], run norm helper function to strip it, and set that to a new var "target"
target = norm(IN[0]) if IN[0] else None
# initiate a variable "match" as None
match = None

# test truthiness of target
if target:
    # look through each Filled Region type in the current doc.
    # FilteredElementCollector is a class that creates a collector scoped to the current doc.
    # .OfClass() is a method that adds a filter for Filled Regions only
    for t in FilteredElementCollector(doc).OfClass(FilledRegionType):
        # compares 2 strings: normalized type name with the normalized target
        if norm(type_name(t)) == target:
            # set match to the Filled Region type 
            match = t
            # leaves the loop at first match
            break
# sets OUT to the match if it exists, if not sets to None.
# ToDSType converts the selected match to a Dynamo DesignScript
# True = isRevitOwned. tells Dynamo it's a Revit element , and not to delete it
OUT = match.ToDSType(True) if match else None