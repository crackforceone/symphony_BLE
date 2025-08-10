import asyncio
from bleak import BleakClient
import pickle

import tkinter as tk
import customtkinter as ctk
from CTkColorPicker import *




#data = [bright]

address = "BE:16:85:53:3C:51"

async def main(address):
    async with BleakClient(address) as client:
        ble_uuid = "0000fff3-0000-1000-8000-00805f9b34fb"
        header = bytes.fromhex("7e070503")
        headers = bytes.fromhex("8e070503")
        param_led = bytes.fromhex("10ef")
        param_door = bytes.fromhex("1020")
        param_foot = bytes.fromhex("1010")
        global get_color
        #color = colorpicker.get()
        color = get_color.lstrip("#") 
        color_brg = color[-2:] + color[:4] #Fußraum und Tür nutzen BRG statt RGB
        colorhex = bytes.fromhex(color)
        colorhex_brg = bytes.fromhex(color_brg)
        #if switch_led_var.get() == "on":
        if switch_door_var.get() == "on":
            await client.write_gatt_char(ble_uuid, headers + colorhex_brg + param_door)
        if switch_foot_var.get() == "on":
            await client.write_gatt_char(ble_uuid, headers + colorhex_brg + param_foot)

async def animation(address):        
    async with BleakClient(address) as client:
        ble_uuid = "0000fff3-0000-1000-8000-00805f9b34fb"
        await client.write_gatt_char(ble_uuid, anim_string)
        await client.write_gatt_char(ble_uuid, speed_string)
        

def execute_code():
    asyncio.run(main(address))        


def end():
    exit()   





def get_slider_value_bright():
    global brightness_string
    value = hex(int(slider.get()))[2:]
    value_bright_hex = bytes.fromhex(value.zfill(2))
    header_bright = bytes.fromhex("7e0401")
    ending_bright = bytes.fromhex("ffffff00ef")
    brightness_string = header_bright + value_bright_hex + ending_bright

def get_slider_value_speed():
    global speed_string
    value = hex(int(slider_speed.get()))[2:]
    value_speed_hex = bytes.fromhex(value.zfill(2))
    header_speed = bytes.fromhex("7e0702")
    ending_speed = bytes.fromhex("ffffff00ef")
    speed_string = header_speed + value_speed_hex + ending_speed
    #print(speed_string)

root = ctk.CTk()
ctk.set_appearance_mode("dark")
#root.wm_attributes('-type', 'splash') #title bar ausblenden

frame = ctk.CTkFrame(master=root, corner_radius=20)
frame.place(x=0, y=0.01, relwidth = 0.6, relheight=0.98)



global get_color
get_color="#000000"






def but_blue():
    global get_color
    get_color = "#0000ff"
    getcol()

def but_green():
    global get_color
    get_color = "#00ff00"
    getcol()

def but_red():
    global get_color
    get_color = "#ff0000"
    getcol()   

def but_light_blue():
    global get_color
    get_color = "#b3f7ff"
    getcol()

def but_orange():
    global get_color
    get_color = "ff7b10"
    getcol()    

def but_custom(value):
    global get_color
    get_color = colorpicker.get()
    getcol()        

def but_off():
    global get_color
    get_color = "000000"
    getcol()     


def but_wave():
    global anim_string
    anim = bytes.fromhex("7e0703d606ffff00ef")
    anim_string = anim
    get_slider_value_speed()
    asyncio.run(animation(address)) 

def but_all_col():
    global anim_string
    anim = bytes.fromhex("7e0703e606ffff00ef")
    anim_string = anim
    get_slider_value_speed()
    asyncio.run(animation(address)) 

def but_candle():
    global anim_string
    anim = bytes.fromhex("7e07310407ffff00ef")
    anim_string = anim
    get_slider_value_speed()
    asyncio.run(animation(address)) 

def but_yel_oran():
    global anim_string
    anim = bytes.fromhex("7e0703e906ffff00ef")
    anim_string = anim
    get_slider_value_speed()
    asyncio.run(animation(address)) 

 


def getcol():
    label1.configure(fg_color=get_color)
    
colorpicker = CTkColorPicker(root, width=600, command=but_custom)
colorpicker.place(relx=0.6, y=0.01, relwidth = 0.4 , relheight=0.98)

def switch_led_event():
    print("switch toggled, current value:", switch_led_var.get())

def switch_door_event():
    print("switch toggled, current value:", switch_door_var.get())

def switch_foot_event():
    print("switch toggled, current value:", switch_foot_var.get())

switch_led_var = ctk.StringVar(value="on")
switch_led = ctk.CTkSwitch(frame, text="LED Strip", command=switch_led_event,
                                 variable=switch_led_var, onvalue="on", offvalue="off",
                                 switch_height=50, switch_width=100)

switch_door_var = ctk.StringVar(value="on")
switch_door = ctk.CTkSwitch(frame, text="Door", command=switch_door_event, 
                                 variable=switch_door_var, onvalue="on", offvalue="off",
                                 switch_height=50, switch_width=100)

switch_foot_var = ctk.StringVar(value="on")
switch_foot = ctk.CTkSwitch(frame, text="Foot", command=switch_foot_event,
                                 variable=switch_foot_var, onvalue="on", offvalue="off",
                                 switch_height=50, switch_width=100)

label1 = ctk.CTkLabel(frame, fg_color=get_color, text="Preview", text_color="black")

button_blue          = ctk.CTkButton(frame, text="blue", fg_color="#0000ff", command=but_blue)
button_green         = ctk.CTkButton(frame, text="green", fg_color="#00ff00", command=but_green)
button_red           = ctk.CTkButton(frame, text="red", fg_color="#ff0000", command=but_red)
button_light_blue    = ctk.CTkButton(frame, text="light_blue", fg_color="#b3f7ff", command=but_light_blue)
button_orange        = ctk.CTkButton(frame, text="orange", fg_color="#ff7b10", command=but_orange)
button_off           = ctk.CTkButton(frame, text="off", fg_color="#000000", command=but_off)


button_red_wave      = ctk.CTkButton(frame, text="exit", command=but_wave)
button_all_col       = ctk.CTkButton(frame, text="exit", command=but_all_col)
button_candle        = ctk.CTkButton(frame, text="exit", command=but_candle)
button_yel_oran      = ctk.CTkButton(frame, text="exit", command=but_yel_oran)

button_test          = ctk.CTkButton(frame, text="exit", command=end)
button_test_too      = ctk.CTkButton(frame, text="exit", command=end)

button_end          = ctk.CTkButton(frame, text="exit", command=end)
button_apply        = ctk.CTkButton(frame, text="apply", command=lambda:[get_slider_value_bright(), execute_code()])
#button_get_col        = ctk.CTkButton(frame, text="getcol", fg_color="#ff7b10", command=end)


slider = ctk.CTkSlider(frame, from_=0, to=128, command=lambda:[get_slider_value_bright(), execute_code()])
slider_speed = ctk.CTkSlider(frame, from_=0, to=128)

frame.columnconfigure((0,1,2,3,4,5,6,7), weight =1)
frame.rowconfigure((0,1,2,3,4,5), weight =1)

switch_led.grid(row=0, column=1, sticky = "nswe", columnspan = 2)
switch_door.grid(row=0, column=3, sticky = "nswe", columnspan = 2)
switch_foot.grid(row=0, column=5, sticky = "nswe", columnspan = 2)

button_blue.grid(row=1, column = 0, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_green.grid(row=1, column = 2, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_light_blue.grid(row=2, column = 0, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_red.grid(row=2, column = 2, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_orange.grid(row=3, column = 0, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_off.grid(row=3, column = 2, sticky = "nswe", columnspan = 2, padx=5, pady=5)

button_red_wave.grid(row=1, column = 4, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_all_col.grid(row=1, column = 6, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_candle.grid(row=2, column = 4, sticky = "nswe", columnspan = 2, padx=5, pady=5)
button_yel_oran.grid(row=2, column = 6, sticky = "nswe", columnspan = 2, padx=5, pady=5)

slider.grid(row=4, column = 0, sticky = "nswe", columnspan = 4, padx=5, pady=5)
slider_speed.grid(row=4, column = 4, sticky = "nswe", columnspan = 4, padx=5, pady=5)

button_end.grid(row=5, column = 0, sticky = "nswe", columnspan = 1, padx=5, pady=5)
button_apply.grid(row=5, column = 1, sticky = "nswe", columnspan = 5, padx=5, pady=5)
label1.grid(row=5, column=6, sticky = "nswe", columnspan = 2, padx=5, pady=5)

root.mainloop()
