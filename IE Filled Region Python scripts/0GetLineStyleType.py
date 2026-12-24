# Get Line Style
# IN[0]: lineStyleName (string), e.g. "HH_Pen 03"
# OUT:   the matching line style (GraphicsStyle), or None if no line style has that name
# Matching ignores capitalization and extra spaces.

# import common language runtime, the bridge between .NET libraries and Python 
import clr
# load the RevitAPI DLL assembly to access RevitAPI namespaces and classes
clr.AddReference("RevitAPI")
# From the database (DB), load 1 class (Category) and 2 enums(GraphicsStyleType, BuiltInCategory)
from Autodesk.Revit.DB import Category, BuiltInCategory, GraphicsStyleType

# Load the RevitServices DLL, Dynamo-Specific 
clr.AddReference("RevitServices")
# Load DocumentManager to keep track of the current session's document 
from RevitServices.Persistence import DocumentManager

# Load RevitNodes DLL, Dynamo-Specific 
clr.AddReference("RevitNodes")
# Import's Dynamo's namespace called Revit from RevitNodes.dll
import Revit
# Attaches Dynamo's extension methods to Revit API classes. The one this script needs is .ToDSType()
clr.ImportExtensions(Revit.Elements)

# Set the current open document's data to 'doc'. Document Manager is a singleton, so there's only ever one manager in the Dynamo session (all nodes know to work on one doc)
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
    # from Category class, call .GetCategory() method, which returns a Category object , that we can then call methods on
    # OST_Lines is a *value* of BuiltInCategory enum
    # store it as lines_cat
    lines_cat = Category.GetCategory(doc, BuiltInCategory.OST_Lines)
    # iterate through the line styles within lines_cat
    # new: lines are a category. line styles are nested under SubCategories. one sub = one line style
    for sub in lines_cat.SubCategories:
        # normalize the Name of the line (a property). check if it equals target
        if norm(sub.Name) == target:
            # get the line's graphic style through the .GetGraphicsStyle method
            # Projection is the style that applies for a 2D line
            # Revit's API asks for a graphics style when you assign a line, hence GraphicsStyleType
            match = sub.GetGraphicsStyle(GraphicsStyleType.Projection)
            break # end the loop if match is found 

# convert the match to a Dynamo wrapper element, set to True so it doesn't delete the element from Revit. 
# set it to OUT so it can feed into the next Dynamo wire
OUT = match.ToDSType(True) if match else None #check for truthiness of match 