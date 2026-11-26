import tkinter as tk


def Banana_init():
    """Initializes the Banana enviroment."""
    print(f"Banana_init ready to go!")

def Banana_build(target, target_number=None):
    """builds or processes an object, item, function"""
    if target_number is not None:
        _built_items[target_number] = target
        print(f"Built {target} at ID #{target_number}")
    else:
        print(f"Built {target}")
    return target

def EatBanana():
    """Ends or cleans up process"""
    global _window, _text_box
    if _window is not None:
        try:
            _window.destroy()
        except tk.TclError:
            pass
        _window = None
        _text_box = None
        _built_items.clear()
    print("Thx for free banana's! bye!")

def Banana_destroy(target_number):
    """Destroys a built target if ID matches the destruction ID"""
    if isinstance(target_number, (int, float)) and target_number in _built_items:
        removed = _built_items.pop(target_number)
        print(f"Destroyed Target by ID.. {target_number}: {removed}")
        return True
    else:
        print(f"ERR! ERR! {target_number} DOES NOT EXIST! ERR")
        return False