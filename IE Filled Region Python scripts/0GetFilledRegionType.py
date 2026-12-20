# Get Filled Region Type
# IN[0]: typeName (string), e.g. "Solid White"
# OUT:   the matching FilledRegionType, or None if no type has that name
# Matching ignores capitalization and extra spaces.

# Importing some library called "clr", unsure what it does
import clr
# clr adds the Revit API, assuming this is to get access to the RevitAPI libraries
clr.AddReference("RevitAPI")
# now that we have the Revit API, we can call the Autodesk.Revit.DB library, which is within the Revit API and import 3 functions
from Autodesk.Revit.DB import FilteredElementCollector, FilledRegionType, BuiltInParameter

# clr also adds something called RevitServices
clr.AddReference("RevitServices")
# RevitServices has a Persistence sublibrary (?) from which we can import a DocumentManager function
from RevitServices.Persistence import DocumentManager

# clr also adds something called RevitNodes
clr.AddReference("RevitNodes")
# import Revit (how does this differ from Revit API?)
import Revit
# import an extension from Revit called Elements?
clr.ImportExtensions(Revit.Elements)

# We set the current document to "doc". The way to call it is from DocumentManager, which we imported earlier from 
# DocumentManager. What is the purpose of Instance? also what do you call the stuff that goes after each ".", is 
# that called a function? Also what does "DB" stand for?
doc = DocumentManager.Instance.CurrentDBDocument

# defining a function called norm, which takes a variable (?) "s" and returns it as a trailing space and lowercase
# ex if input is Solid White, it'll become " solid white"
def norm(s):
    # convert "s" to a string 
    # split "s" (into what?)
    # join an empty space with "s" 
    # make it all lowercase and return 
    return " ".join(str(s).split()).lower() 

# defining a function called type_name which takes in a variable "t"
def type_name(t):
    # from t, get some parameter called SYMBOL_NAME_PARAM (what does that get?) and set it to p
    p = t.get_Parameter(BuiltInParameter.SYMBOL_NAME_PARAM)
    # return p as a string if it exists, otherwise return a blank string
    return p.AsString() if p else ""

# if there's an input into IN[0] of the Dynamo Python node, run the norm helper function on it, and set that to a new var target 
target = norm(IN[0]) if IN[0] else None
# initiate a variable match as None
match = None

# if target is not None
if target:
    # look through each Filled Region type in the current doc. 
    # FilteredElementCollector is a function that can filter elements based on what's in .OfClass. 
    # side note: curious to look into RevitAPI docs to see what other functions can go after the "." in FilterElementCollector(). 
    # and what else can go in the parentheses of .OfClass()
    for t in FilteredElementCollector(doc).OfClass(FilledRegionType):
        # if the lowercase version of that type equals the target type 
        if norm(type_name(t)) == target:
            # set match to the Filled Region type 
            match = t
            # stop 
            break
# return the match if it exists, if not return None. 
# what is .ToDSType?
OUT = match.ToDSType(True) if match else None