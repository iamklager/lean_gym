from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.uix.tab import MDTabsItem


class BodyWeightTabItem(MDTabsItem):
    tab_icon = StringProperty()
    tab_name = StringProperty()

    Builder.load_file("app/screens/body_weight/widgets/body_weight_tab_item.kv")
