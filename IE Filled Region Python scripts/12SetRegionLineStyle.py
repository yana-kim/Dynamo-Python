# Set Region Line Style
# IN[0]: region (from Create Frame Region)
# IN[1]: lineStyle (from Get Line Style)
# OUT:   the region, or None if the line style couldn't be applied
#
# The Revit API applies one line style to every boundary edge of a filled
# region. The outer edges sit beyond the crop and are clipped, so only the
# inner edges print.


import clr # import clr, the .Net <-> Python bridge 
clr.AddReference("RevitAPI") # load the RevitAPI dll assembly 
from Autodesk.Revit.DB import FilledRegion # from the .DB namespace, import FilledRegion class

clr.AddReference("RevitServices") # load RevitServices dll
from RevitServices.Persistence import DocumentManager # from Persistence namespace, import DocumentManager class
from RevitServices.Transactions import TransactionManager # from Transactions namespace, import TransactionManager class

doc = DocumentManager.Instance.CurrentDBDocument  # set the current document instance to doc. Document Manager is  a singleton, the one shared manager that Instance hands me. The script only acts on one document because the script only asks for one.

region_in = IN[0] # set the input from IN[0] to region_in
region = UnwrapElement(region_in)  # unwraps Dynamo wrapper elements to get the real Revit element
line_style = UnwrapElement(IN[1])
OUT = None # set OUT to None

if region is not None and line_style is not None:  # check that region and line_style are not None, for instances when an upstream node failed and sent nothing
    style_id = line_style.Id  # get the line style's elementID property

    # IsValidLineStyleIdForFilledRegion is a Filled Region static method to check if the desired line style is allowed for the filled region
    # Check's in the current document, gets Id from the line above
    if FilledRegion.IsValidLineStyleIdForFilledRegion(doc, style_id):
        # every change to the model must happen inside a transaction. TransactionManager coordinates this in Dynamo
        TransactionManager.Instance.EnsureInTransaction(doc) 
        region.SetLineStyleId(style_id)  # set the line style of the filled region using SetLineStyleId method of filled region class
        TransactionManager.Instance.TransactionTaskDone() #this is the end of a transaction
        OUT = region_in  # set OUT to the region_in. region points to the Revit API element unwrapped. region_in still points to region. no ToDSType needed because its already a wrapper