# Created by BEN AVNI for AET 326E 3D Animation & Rigging

import maya.cmds as c

# --- Utility Methods ---

def split_str(str):
    return str.split(' ')

def list_dict_template():
    return {
        "list_name": "",
        "isEnabled": True,
        "checkbox": "",
        "text_field": "",
        "value": "",
        "isOther": False,
        "text_field_value": ""
    }


# --- Constants ---

WIN_WIDTH = 330
WIDTH = 300
HEIGHT = 900
ROW_SPACING = 2
TITLE = 'Rig Object Renaming Tool'
WIN_NAME = 'test'

LABEL_1 = 'Component Type'
LABEL_2 = 'FK / IK'
LABEL_3 = 'Left / Right'
LABEL_4 = 'Body Part'
BUTTON_LABEL = 'Rename Selected To ""'
BUTTON_LABEL_NOQUOTES = 'Rename Selected To'

VALUE_OTHER = 'Other'
PLACEHOLDER_OTHER = 'Insert other text here...'

prefix_1 = split_str('pad_cc_ cc_ jnt_ loc_ grp_ Other')
prefix_2 = split_str('fk_ ik_ Other')
prefix_3 = split_str('L_ R_ Other')
upper_body = split_str('finger wrist elbow upperArm shoulder head jaw neck spine COG')
lower_body = split_str('pelvis upperLeg knee foot heel ball toe Other')


# --- Variables ---

lists = []          # <--- MAIN INFO CONTAINER (ui component names, stored values, states)
button = ''         # <--- final 'apply' button on the bottom

# --- UI Event Methods ---

def query_list(name):
    return c.textScrollList(name, query=True, selectItem=True)[0]
    
def on_item_selected(index):
    value = query_list(lists[index]['list_name'])
    lists[index]['value'] = value
    lists[index]['isOther'] = (value == VALUE_OTHER)
    change_label_fullname()


def toggle_list(index):
    value = not lists[index]['isEnabled']
    lists[index]['isEnabled'] = value
    c.textScrollList(lists[index]['list_name'], edit=True, enable=value)
    c.textField(lists[index]['text_field'], edit=True, enable=value)
    change_label_fullname()


def read_other_text(index):
    value = c.textField(lists[index]['text_field'], query=True, text=True)
    lists[index]['text_field_value'] = value
    change_label_fullname()

def generate_name():
    result = ''
    for i in range(0, 4):
        if not lists[i]['isEnabled']:
            continue
        if lists[i]['isOther']:
            result += lists[i]['text_field_value']
        else:
            result += lists[i]['value']
    return result

def name_selected_object(*args):
    name = generate_name()
    c.rename(name)

def change_label_fullname():
    name = generate_name()
    c.button(button, edit=True, label=f'{BUTTON_LABEL_NOQUOTES} "{name}"')

# --- UI Section-Specific (Indexed) Methods ---

# - ON SELECT -
def select_component_type(*args):
    on_item_selected(0)

def select_fk_ik(*args):
    on_item_selected(1)

def select_left_right(*args):
    on_item_selected(2)

def select_body_part(*args):
    on_item_selected(3)


# - ON TOGGLE -
def toggle_component_type(*args):
    toggle_list(0)
    
def toggle_fk_ik(*args):
    toggle_list(1)
    
def toggle_left_right(*args):
    toggle_list(2)
    
def toggle_body_part(*args):
    toggle_list(3)


# - ON TEXT TYPED (for 'Other' option) -
def other_component_type(*args):
    read_other_text(0)
    
def other_fk_ik(*args):
    read_other_text(1)

def other_left_right(*args):
    read_other_text(2)

def other_body_part(*args):
    read_other_text(3)



# --- UI Construction Methods ---

def ui_list(label, items, selectCommand):
    return c.textScrollList(label, width=WIDTH, append=items, numberOfRows=len(items), selectCommand=selectCommand)

def build_list_controls(label, items, onToggle, selectCommand, otherChangeCommand):
    checkbox = c.checkBox(label, value=True, changeCommand=onToggle, width=WIDTH)
    text_scroll_list = ui_list(label, items, selectCommand=selectCommand) 
    text_field = c.textField(label + ' Other', textChangedCommand=otherChangeCommand, placeholderText=PLACEHOLDER_OTHER, width=WIDTH)
    c.separator(height=30)
    
    properties = list_dict_template()
    properties['list_name'] = text_scroll_list
    properties['checkbox'] = checkbox
    properties['text_field'] = text_field
    lists.append(properties)


# --- Window Setup ---

# - Initialization -

if c.window(WIN_NAME, exists=True):
    c.deleteUI(WIN_NAME, window=True)

window = c.window(WIN_NAME, title=TITLE, widthHeight=(WIN_WIDTH, HEIGHT))

c.columnLayout(rowSpacing=ROW_SPACING, columnAlign='center', columnAttach=('left', WIN_WIDTH/4))

# - UI Components -

c.separator(height=30)
build_list_controls(LABEL_1, prefix_1, toggle_component_type, select_component_type, other_component_type)
build_list_controls(LABEL_2, prefix_2, toggle_fk_ik, select_fk_ik, other_fk_ik)
build_list_controls(LABEL_3, prefix_3, toggle_left_right, select_left_right, other_left_right)
build_list_controls(LABEL_4, upper_body + lower_body, toggle_body_part, select_body_part, other_body_part)

button = c.button(BUTTON_LABEL, command=name_selected_object, width=WIDTH)

c.showWindow( window )