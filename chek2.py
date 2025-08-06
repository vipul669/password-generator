from dearpygui.dearpygui import *
import random
import string

def generate_password():
    length = get_value("length_slider")
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    set_value("password_output", password)

# Setup Dear PyGui context
create_context()
create_viewport(title="Password Generator", width=400, height=200)

with window(label="Password Generator"):
    add_text("Select Password Length:")
    add_slider_int(label="Length", tag="length_slider", default_value=12, min_value=4, max_value=32)
    add_button(label="Generate Password", callback=generate_password)
    add_input_text(label="Generated Password", tag="password_output", readonly=True, width=300)

setup_dearpygui()
show_viewport()
start_dearpygui()
destroy_context()
