# Get Line Style
# IN[0]: lineStyleName (string), e.g. "HH_Pen 03"
# OUT:   the matching line style (GraphicsStyle), or None if no line style has that name
# Matching ignores capitalization and extra spaces.

# import common language runtime, the bridge between .NET libraries and Python 
import clr
# load the RevitAPI DLL assembly to access RevitAPI libraries
clr.AddReference("RevitAPI")
# From the database (DB), load 2 classes (Category, GraphicsStyleType) and 1 enum (BuiltInCategory) 
from Autodesk.Revit.DB import Category, BuiltInCategory, GraphicsStyleType

# Load the RevitServices DLL, Dynamo-Specific 
clr.AddReference("RevitServices")
# Load DocumentManager to keep track of the current session's document 
from RevitServices.Persistence import DocumentManager

# Load RevitNodes DLL, Dynamo-Specific 
clr.AddReference("RevitNodes")
# Load Revit, Dynamo-Specific 
import Revit
# Revit.Elements allows Dynamo to call Revit elements in the current session 
clr.ImportExtensions(Revit.Elements)

# Set the current open document's data to 'doc'. A singleton, so it's the only document that's referenced in the script
doc = DocumentManager.Instance.CurrentDBDocument

# define a function norm, which takes in parameter s
def norm(s):
    # str(s) converts s to a string 
    # .split() makes a list of the words without spaces 
    # .join brings the words together with spaces in between 
    # .lower() makes it all lowercase 
    return " ".join(str(s).split()).lower() 

# normalize the input of IN[0]
target = norm(IN[0]) if IN[0] else None
# set a variable 'match' to None
match = None

if target: # check for truthiness of target 
    # from Category class, call .GetCategory() method, which returns an iterable of line types, selected from the enum BuiltInCategory and parameter OST_Lines.
    # store it as lines_cat
    lines_cat = Category.GetCategory(doc, BuiltInCategory.OST_Lines)
    # iterate through the lines within lines_cat
    for sub in lines_cat.SubCategories:
        # normalize the Name of the line. check if it equals target
        if norm(sub.Name) == target:
            # get the line's graphic style through the .GetGraphicsStyle method 
            # question: why do we need to do projection? 
            # set it to match 
            match = sub.GetGraphicsStyle(GraphicsStyleType.Projection)
            break # end the loop if match is found 

# convert the match to a Dynamo wrapper element, set to True so it doesn't delete the element from Revit. 
# set it to OUT so it can feed into the next Dynamo wire
OUT = match.ToDSType(True) if match else None #check for truthiness of match 