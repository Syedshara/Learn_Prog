# 1. Import the wx library
import wx

# 2. Create the application object
app = wx.App()

# 3. Create a top-level window (a Frame)
# The first argument 'None' means it has no parent.
frame = wx.Frame(None, title="My First App", size=(300, 200))

# 4. Add a Panel. It's good practice to place widgets on a panel, not the frame itself.
panel = wx.Panel(frame)

# Add a static text widget (a simple label) to the panel.
# We specify its parent (the panel), its text, and its position (x, y).
label = wx.StaticText(panel, label="Hello World", pos=(100, 50))
# Create a vertical box sizer


# Create a flexible grid sizer with 3 rows, 2 columns, and 10px gaps
fgs = wx.FlexGridSizer(3, 2, 10, 10)

# Create labels and text input fields
title_label = wx.StaticText(panel, label="Title")
review_text = wx.TextCtrl(panel, style=wx.TE_MULTILINE) # A multi-line text box

# Make the second column (index 1) and third row (index 2) growable
fgs.AddGrowableRow(2, 1) 
fgs.AddGrowableCol(1, 1)

# Add widgets to the sizer. The wx.EXPAND flag makes them fill their cell.
fgs.AddMany([
    (title_label), (wx.TextCtrl(panel), 1, wx.EXPAND),
    (wx.StaticText(panel, label="Author")), (wx.TextCtrl(panel), 1, wx.EXPAND),
    (wx.StaticText(panel, label="Review")), (review_text, 1, wx.EXPAND)
])

panel.SetSizer(fgs)

# 5. Make the frame visible
frame.Show(True)

# 6. Start the application's event loop.
# This makes the app wait for events until the window is closed.
app.MainLoop() 