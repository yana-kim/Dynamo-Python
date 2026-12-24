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

doc = DocumentManager.Instance.CurrentDBDocument # set the current document instance to doc. singleton the script only acts on this doc throughout the entire Dynamo script

region_in = IN[0] # set the input from IN[0] to region_in
region = UnwrapElement(region_in) # unwrap element? what does that do? 
line_style = UnwrapElement(IN[1]) # same note as above. set input from IN[1] to line_style
OUT = None # set OUT to None

if region is not None and line_style is not None: # check for truthiness of region and line_style
    style_id = line_style.Id # get the line style's ID (is this elementID?) by calling .Id property ?

    # IsValidLineStyleIdForFilledRegion is a Filled Region method to check if the desired line style exists for the filled region
    # Check's in the current document, gets Id from the line above
    if FilledRegion.IsValidLineStyleIdForFilledRegion(doc, style_id):
        # hmm, i think this is a gap in my knowledge, might need a brief lesson on transactions
        # assuming this is the start of a transaction 
        TransactionManager.Instance.EnsureInTransaction(doc) 
        region.SetLineStyleId(style_id) # set the line style of the filled region. question: is SetLineStyleId a method of filled region class?
        TransactionManager.Instance.TransactionTaskDone() #this is the end of a transaction
        OUT = region_in #set OUT to the region_in. but when does region (which we just made changes to) become region_in?