from kivy.lang.builder import Builder
from kivymd.uix.navigationbar import MDNavigationItem
from kivy.properties import StringProperty


KV = """
<NavItem>:
    MDNavigationItemIcon:
        icon: root.icon
    MDNavigationItemLabel:
        text: root.text
"""

class NavItem(MDNavigationItem):
    Builder.load_string(KV)
    
    icon = StringProperty()
    text = StringProperty()
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
