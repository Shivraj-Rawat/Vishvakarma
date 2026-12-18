import speech_recognition as sr
import pyttsx3
from datetime import datetime
import pyautogui
import time
import subprocess
import socket
import screen_brightness_control as sbc
import glob
import wikipedia
import webbrowser
import random
import os
import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
import threading
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
from ctypes import cast, POINTER
#####################################################volume control
# Get the default speakers
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
###############################################################mini window ################
# -------------------- Global Variables --------------------
status_text = "-----WELCOME-----"
action_text = ""
mini = None  # Global reference to the Tk window

###########################################################################################

def is_connected_ne():###############################function to check wether the pc is connected to network of not
    try:
        # Try to connect to Google's DNS server
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False

def is_bluetooth_present():######################################################function to check wether the pc has bluetooth or not 
    try:
        # Run PowerShell command to list Bluetooth devices
        output = subprocess.check_output(
            "powershell -Command \"Get-PnpDevice -Class Bluetooth | Where-Object {$_.Status -eq 'OK'}\"",
            shell=True,
            universal_newlines=True
        )
        return bool(output.strip())  # True if output is not empty
    except subprocess.CalledProcessError:
        return False



print("lets get started ")
recognizer = sr.Recognizer()
mic = sr.Microphone()

def speak(text):
    local_engine = pyttsx3.init()
    local_engine.setProperty("rate", 180)
    local_engine.setProperty("volume", 1)
    local_engine.say(text)
    local_engine.runAndWait()
    local_engine.stop()
#######################################################################################################################
# -------------------- Mini Assistant GUI --------------------
def cross_button():
    import os
    os._exit(0)
def min_button():
    mini.overrideredirect(False)
    mini.iconify()
    mini.overrideredirect(True)
def start_mini_assistant():
    global status_text, action_text, mini,stop_threads
    def move_window(event):
        nonlocal current_pos

        screen_w = mini.winfo_screenwidth()
        screen_h = mini.winfo_screenheight()

        TOP_Y = 20
        LEFT_X = 20

        RIGHT_X = screen_w - 320
        BOTTOM_Y = screen_h - 440

        key = event.keysym

        if key == "Up":
            if current_pos == "bottom_left":
                mini.geometry(f"300x390+{LEFT_X}+{TOP_Y}")
                current_pos = "top_left"

            elif current_pos == "bottom_right":
                mini.geometry(f"300x390+{RIGHT_X}+{TOP_Y}")
                current_pos = "top_right"

        elif key == "Down":
            if current_pos == "top_left":
                mini.geometry(f"300x390+{LEFT_X}+{BOTTOM_Y}")
                current_pos = "bottom_left"

            elif current_pos == "top_right":
                mini.geometry(f"300x390+{RIGHT_X}+{BOTTOM_Y}")
                current_pos = "bottom_right"

        elif key == "Left":
            if current_pos == "top_right":
                mini.geometry(f"300x390+{LEFT_X}+{TOP_Y}")
                current_pos = "top_left"

            elif current_pos == "bottom_right":
                mini.geometry(f"300x390+{LEFT_X}+{BOTTOM_Y}")
                current_pos = "bottom_left"

        elif key == "Right":
            if current_pos == "top_left":
                mini.geometry(f"300x390+{RIGHT_X}+{TOP_Y}")
                current_pos = "top_right"

            elif current_pos == "bottom_left":
                mini.geometry(f"300x390+{RIGHT_X}+{BOTTOM_Y}")
                current_pos = "bottom_right"

    mini = tk.Tk()
    mini.title("--VISHVAKARMA--")
    mini.geometry("300x370+20+300")
    mini.config(bg="black")
    mini.overrideredirect(True)
    mini.attributes('-topmost', True)
    mini.attributes('-alpha', 0.9)
    #
    current_pos = "bottom_left"
    mini.bind("<Up>", move_window)
    mini.bind("<Down>", move_window)
    mini.bind("<Left>", move_window)
    mini.bind("<Right>", move_window)
    mini.focus_force()
    

    
    # RED CROSS BUTTON
    close_btn = tk.Button(
        mini,
        text="X",
        command=cross_button,
        bg="red",
        fg="white",
        bd=0,
        font=("Arial", 8, "bold"),
        activebackground="darkred",
        activeforeground="white",
        padx=2,
        pady=0
    )
    close_btn.place(x=5, y=5, width=20, height=20)

    # RED MIN  BUTTON
    min_btn = tk.Button(
        mini,
        text="-",
        command=min_button,
        bg="red",
        fg="white",
        bd=0,
        font=("Arial", 8, "bold"),
        activebackground="darkred",
        activeforeground="white",
        padx=2,
        pady=0
    )
    min_btn.place(x=30, y=5, width=20, height=20)
    
    assistent = tk.Label(mini, text="----VISHVAKARMA----", fg="lime", bg="black", font=("Arial", 10, "bold"))
    assistent.pack()
    # Canvas for GIF
    canvas = tk.Canvas(mini, width=300, height=300, bg="black", highlightthickness=0)
    canvas.pack()

    # Status and Action labels
    status_label = tk.Label(mini, text=status_text, fg="lime", bg="black", font=("Arial", 10, "bold"))
    status_label.pack()
    action_label = tk.Label(mini, text=action_text, fg="white", bg="black", font=("Arial", 10, "bold"), wraplength=280)
    action_label.pack()

    # Load GIF
    gif = Image.open("Mr3W.gif")
    #gif = Image.open("ApiG.gif")
    
    
    target_size = (300, 300)
    frames = [ImageTk.PhotoImage(frame.resize(target_size, Image.LANCZOS).convert("RGBA"))
              for frame in ImageSequence.Iterator(gif)]
    frame_index = 0

    # Update GIF frames
    def update_frame():
        nonlocal frame_index
        frame = frames[frame_index]
        frame_index = (frame_index + 1) % len(frames)
        canvas.delete("all")
        canvas.create_image(150, 150, image=frame)
        mini.after(50, update_frame)

    # Update Labels continuously
    def update_labels():
        status_label.config(text=status_text)
        action_label.config(text=action_text)
        mini.after(200, update_labels)

    # Make window draggable
    def start_move(event):
        mini.x = event.x
        mini.y = event.y

    def on_move(event):
        x = event.x_root - mini.x
        y = event.y_root - mini.y
        mini.geometry(f"+{x}+{y}")

    canvas.bind("<Button-1>", start_move)
    canvas.bind("<B1-Motion>", on_move)

    update_frame()
    update_labels()
    mini.mainloop()

# -------------------- Start GUI --------------------
threading.Thread(target=start_mini_assistant, daemon=True).start()
########################################################################################################################
    
def speak_greeting():
    # Get current hour
    hour = datetime.now().hour

    # Determine greeting
    if 5 <= hour < 12:
        greeting = "Good morning"
    elif 12 <= hour < 17:
        greeting = "Good afternoon"
    elif 17 <= hour < 21:
        greeting = "Good evening"
    else:
        greeting = "Good night"

    # Speak greeting
    print("Hiiiiiii Shiv ")
    action_text = f"Hi Shiv, {greeting}!"
    speak(f"Hi Shiv, {greeting}! It's Vishvakarma here, ready to help you.")

speak_greeting()###########################################greetings over after starting

#########################################################################################################################
###################################   FUNCTIONS TO BE ADDED UP HERE TO CONTROL THE PC ###################################
#########################################################################################################################
did_i_tried_connect_to_network=0
def listen_command():
    global did_i_tried_connect_to_network, status_text
    with mic as source:
        status_text = "Listening..."
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=4, phrase_time_limit=6)
        except sr.WaitTimeoutError:
            return ""

    try:
        command = recognizer.recognize_google(audio)
        print("You said ", command)
        status_text = f"You said: {command}"
        return command.lower()
    except sr.UnknownValueError:
        print("Could not understand audio")
        status_text = "I did not understand"
        speak("Sorry, I did not understand")
        return ""
    except sr.RequestError:
        status_text = "Network error"
        if not (is_connected_ne()) and did_i_tried_connect_to_network != 1:
            speak("seems like i am not connected to network ")
            speak("let me connect")
            

            if is_bluetooth_present():
                # Move to first position and click
                pyautogui.moveTo(1235, 749, duration=0.5)
                pyautogui.click()
                time.sleep(1)  # optional pause
                #Move to second position and click
                pyautogui.moveTo(1051, 181+50, duration=0.5)
                pyautogui.click()
                time.sleep(1)  # optional pause
                # Move to third position and click
                pyautogui.moveTo(1235, 264+50, duration=0.5)
                pyautogui.click()
                time.sleep(1)  # optional pause
                pyautogui.moveTo(1235, 749, duration=0.5)
                pyautogui.click()
                did_i_tried_connect_to_network=1 
            else:
                # Move to first position and click
                pyautogui.moveTo(1235, 749, duration=0.5)
                pyautogui.click()
                time.sleep(1)  # optional pause
                #Move to second position and click
                pyautogui.moveTo(1051, 181, duration=0.5)
                pyautogui.click()
                time.sleep(1)  # optional pause
                # Move to third position and click
                pyautogui.moveTo(1235, 264, duration=0.5)
                pyautogui.click()
                time.sleep(1)  # optional pause
                pyautogui.moveTo(1235, 749, duration=0.5)
                pyautogui.click()
                did_i_tried_connect_to_network=1
        else :
            action_text = "Turn on your Hotspot…"
            speak("Please Turn on your Hotspot ")
            time.sleep(15)
            did_i_tried_connect_to_network=0
            
        return ""


        
def close_app(command):
    # --- Calculator ---
    if "calculator" in command:
        action_text = "Closing Calculator…"
        speak("Closing Calculator")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im Calculator.exe", shell=True)
        

    # --- Microsoft Edge ---
    elif "microsoft edge" in command or "edge" in command:
        action_text = "Closing Microsoft Edge…"
        speak("Closing Microsoft Edge")
        pyautogui.hotkey("alt", "f4")
        
        #subprocess.run("taskkill /f /im msedge.exe", shell=True)

    # --- ChatGPT ---
    elif "chat gpt" in command or "gpt" in command:
        action_text = "Closing ChatGPT…"
        speak("Closing ChatGPT")
        #subprocess.run("taskkill /f /im ChatGPT.exe", shell=True)
        pyautogui.hotkey("alt", "f4")

    # --- Python IDLE ---
    elif "python" in command:
        action_text = "Closing Python IDLE…"
        speak("Closing Python IDLE")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im pythonw.exe", shell=True)

    # --- YouTube (likely runs inside Chrome or Edge) ---
    elif "youtube" in command:
        action_text = "Closing YouTube…"
        speak("Closing YouTube")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im chrome.exe", shell=True)
        #subprocess.run("taskkill /f /im msedge.exe", shell=True)

    # --- Google Chrome ---
    elif "chrome" in command:
        action_text = "Closing Chrome…"
        speak("Closing Chrome")
        #subprocess.run("taskkill /f /im chrome.exe", shell=True)
        pyautogui.hotkey("alt", "f4")

    # --- Settings ---
    elif "settings" in command or "windows settings" in command:
        action_text = "Closing Settings…"
        speak("Closing Settings")
        subprocess.run("taskkill /f /im SystemSettings.exe", shell=True)

    # --- File Explorer ---
    elif "file explorer" in command or "windows explorer" in command:
        action_text = "Closing File Explorer…"
        speak("Closing File Explorer")
        #subprocess.run("taskkill /f /im explorer.exe", shell=True)
        # Restart explorer so desktop/taskbar stays
        #subprocess.run("start explorer", shell=True)
        pyautogui.hotkey("alt", "f4")

    # --- WhatsApp ---
    elif "whatsapp" in command:
        action_text = "Closing WhatsApp…"
        speak("Closing WhatsApp")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im WhatsApp.exe", shell=True)

    # --- Telegram ---
    elif "telegram" in command:
        action_text = "Closing Telegram…"
        speak("Closing Telegram")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im Telegram.exe", shell=True)

    # --- Instagram ---
    elif "instagram" in command:
        action_text = "Closing Instagram…"
        speak("Closing Instagram")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im Instagram.exe", shell=True)
    elif "music" in command:
        action_text = "Closing Music…"
        speak("Closing Music")
        pyautogui.hotkey("alt", "f4") # change path to your folder

    # --- Gmail ---
    elif "gmail" in command:
        action_text = "Closing Gmail…"
        speak("Closing Gmail")
        # If opened in browser, close Chrome & Edge
        #subprocess.run("taskkill /f /im chrome.exe", shell=True)
        #subprocess.run("taskkill /f /im msedge.exe", shell=True)
        pyautogui.hotkey("alt", "f4")

    # --- Google Drive ---
    elif "google drive" in command or "drive" in command:
        action_text = "Closing Google Drive…"
        speak("Closing Google Drive")
        pyautogui.hotkey("alt", "f4")
        #subprocess.run("taskkill /f /im GoogleDriveFS.exe", shell=True)

    # --- Fallback ---
    else:
        action_text = "App not recognized"
        speak("App not recognized for closing")
        print("App not recognized for closing")
pdf_files = {
    "civil": r"C:/Users/Shiv/Downloads/null.pdf",
    "mechanical": r"C:/Users/Shiv/Downloads/BME_Lab_Manual.pdf"
}

def open_pdf(name):
    if name in pdf_files:
        file_path = pdf_files[name]
        if os.path.exists(file_path):
            speak(f"Opening {name} PDF")
            os.startfile(file_path)  # Opens with default PDF reader
        else:
            speak(f"{name} PDF file not found")
    else:
        speak("No PDF assigned to that command")
        
def open_app(command):
    # --- Calculator ---
    if "calculator" in command:
        action_text = "Opening Calculator…"
        speak("Opening Calculator")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Calculator")
        time.sleep(0.5)
        pyautogui.press("enter")
    elif "pdf civil" in command or "pdf bcem" in command:
            open_pdf("civil")
    elif "pdf mechanical" in command or "pdf machinical" in command or "pdf bme" in command :
        open_pdf("mechanical")

    # --- Microsoft Edge ---
    elif "microsoft edge" in command or "edge" in command:
        action_text = "Opening Microsoft Edge…"
        speak("Opening Microsoft Edge")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Microsoft Edge")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- ChatGPT ---
    elif "chat gpt" in command or "gpt" in command:
        action_text = "Opening ChatGPT…"
        speak("Opening ChatGPT")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("ChatGPT")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Python IDLE ---
    elif "python" in command:
        action_text = "Opening Python IDLE…"
        speak("Opening Python IDLE")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("IDLE (Python")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- YouTube ---
    elif "youtube" in command:
        action_text = "Opening YouTube…"
        speak("Opening YouTube")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("YouTube")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Google Chrome ---
    elif "chrome" in command:
        action_text = "Opening Chrome…"
        speak("Opening Chrome")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Google Chrome")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Settings ---
    elif "settings" in command or "windows settings" in command:
        action_text = "Opening Windows Settings…"
        speak("Opening Windows Settings")
        pyautogui.hotkey("win", "i")

    # --- File Explorer ---
    elif "file explorer" in command or "windows explorer" in command:
        action_text = "Opening File Explorer…"
        speak("Opening File Explorer")
        pyautogui.hotkey("win", "e")

    # --- WhatsApp ---
    elif "whatsapp" in command:
        action_text = "Opening WhatsApp…"
        speak("Opening WhatsApp")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("WhatsApp")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Telegram ---
    elif "telegram" in command:
        action_text = "Opening Telegram…"
        speak("Opening Telegram")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Telegram")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Instagram ---
    elif "instagram" in command:
        action_text = "Opening Instagram…"
        speak("Opening Instagram")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Instagram")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Gmail ---
    elif "gmail" in command or "check gmail" in command:
        action_text = "Opening Gmail…"
        speak("Opening Gmail")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Gmail")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Google Drive ---
    elif "google drive" in command or "drive" in command:
        action_text = "Opening Google Drive…"
        speak("Opening Google Drive")
        pyautogui.press("win")
        time.sleep(0.5)
        pyautogui.write("Google Drive")
        time.sleep(0.5)
        pyautogui.press("enter")

    # --- Fallback ---
    else:
        action_text = "App not recognized…"
        speak("App not recognized")
        print("App not recognized")
        
def turn_on_features():
    if "wi fi" in command.lower() or "wifi" in command.lower() or "wi-fi" in command.lower():
        status_net=is_connected_ne() 
        if status_net :
            action_text = "PC is connected"
            print("PC is connected to the network.")
            speak("PC is connected to the network.")
        else:
            # Move to first position and click
            pyautogui.moveTo(1235, 749, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)  # optional pause

            # Move to second position and click
            pyautogui.moveTo(1051, 181, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)  # optional pause

            # Move to third position and click
            pyautogui.moveTo(1235, 264, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)  # optional pause
    elif "bluetooth" in command.lower():
        if is_bluetooth_present():
            # Open Action Center (Win + A)
            pyautogui.hotkey('win', 'a')
            time.sleep(0.5)

            # Move to (1210, 395) and left click
            pyautogui.moveTo(1210, 395, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)

            # Close Action Center (Win + A again)
            pyautogui.hotkey('win', 'a')
        else:
            action_text = "No Bluetooth adapter detected."
            print("No Bluetooth adapter detected.")
    elif "hotspot" in command.lower():
        pyautogui.hotkey('win', 'a')
        time.sleep(0.5)
        if is_bluetooth_present():
            pyautogui.moveTo(1019, 459, duration=0.5)
            pyautogui.click()
        else:
            pyautogui.moveTo(1299, 465, duration=0.5)
            pyautogui.click()
        time.sleep(0.5)
        # Close Action Center
        pyautogui.hotkey('win', 'a')
def turn_off_features():
    if "wi fi" in command.lower() or "wifi" in command.lower() or "wi-fi" in command.lower():
        status_net=is_connected_ne()
        if status_net :
            # Move to first position and click
            pyautogui.moveTo(1235, 749, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)  # optional pause

            # Move to second position and click
            pyautogui.moveTo(1051, 181, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)  # optional pause

            # Move to third position and click
            pyautogui.moveTo(1235, 264, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)  # optional pause
        else:
            action_text = "PC is not connected to the network."
            print("PC is not connected to the network.")
            speak("PC is not connected to the network.")
            
    elif "bluetooth" in command.lower():
        if is_bluetooth_present():
            # Open Action Center (Win + A)
            pyautogui.hotkey('win', 'a')
            time.sleep(0.5)

            # Move to (1210, 395) and left click
            pyautogui.moveTo(1210, 395, duration=0.5)
            pyautogui.click()
            time.sleep(0.5)

            # Close Action Center (Win + A again)
            pyautogui.hotkey('win', 'a')
        else:
            action_text = "No Bluetooth adapter detected."
            print("No Bluetooth adapter detected.")
    elif "hotspot" in command.lower():
        pyautogui.hotkey('win', 'a')
        time.sleep(0.5)
        if is_bluetooth_present():
            pyautogui.moveTo(1019, 459, duration=0.5)
            pyautogui.click()
        else:
            pyautogui.moveTo(1299, 465, duration=0.5)
            pyautogui.click()
        time.sleep(0.5)
        # Close Action Center
        pyautogui.hotkey('win', 'a')
def scroll_down():
    pyautogui.scroll(-500)
def scroll_up():
    pyautogui.scroll(500)
# System functions
def shutdown_pc():
    os.system("shutdown /s /t 1")

def increase_brightness():
    current = sbc.get_brightness(display=0)[0]
    sbc.set_brightness(min(current + 20, 100))

def decrease_brightness():
    current = sbc.get_brightness(display=0)[0]
    sbc.set_brightness(max(current - 20, 0))

def page_up():
    pyautogui.press("pageup")

def page_down():
    pyautogui.press("pagedown")


# Play Music
def play_music():
    folder_path = r"C:\Users\Shiv\Videos\songs"  # raw string so \ doesn't break
    songs = glob.glob(f"{folder_path}/*.mp4")
    if songs:
        song = random.choice(songs)
        os.startfile(song)
        action_text = "Playing music..."
        speak("Playing music for you.")
    else:
        action_text = "No music files found in the folder."
        speak("No music files found in the folder.")

# Chatbot (basic: using wikipedia)
def chatbot_response(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except:
        action_text = "Sorry, I don't know about that."
        speak("Sorry, I don't know about that.")

def minimize_window():
    pyautogui.hotkey("win", "down")
    action_text = "Window minimized."
    speak("Window minimized.")

def maximize_window():
    pyautogui.hotkey("win", "up")
    action_text = "Window maximized."
    speak("Window maximized.")
# global flag to track if switching is active
switching = False  

def start_switch():
    global switching
    switching = True
    pyautogui.keyDown("alt")       # hold alt
    pyautogui.press("tab")         # open switcher
    time.sleep(0.3)
    action_text = "Window switcher opened "
    speak("Window switcher opened, say next to move.")

def next_window():
    global switching
    if switching:
        pyautogui.press("tab")     # go to next window
        action_text = "Moved to next window. "
        speak("Moved to next window.")

def drop_window():
    global switching
    if switching:
        pyautogui.keyUp("alt")     # release alt
        switching = False
        action_text = "Window selected."
        speak("Window selected.")
######################################################################################################################
#############################       app control functions         ####################################################
######################################################################################################################
def clear_whatsaap_input_box():
    # Click inside the input bar
    pyautogui.click(x=565+30, y=693)
    time.sleep(0.2)
    # Select all and delete
    pyautogui.hotkey("ctrl", "a")
    pyautogui.press("backspace")
    
def whatsaap_control():
    status_text = "-WhatsApp control mode activated-"
    speak("WhatsApp control mode activated. Say exit WhatsApp to quit.")

    while True:
        ws_command = listen_command()

        if not ws_command:
            continue
        if "close whatsap" in ws_command :
            action_text = "Closing WhatsApp"
            speak("Closing WhatsApp ")
            pyautogui.hotkey("alt", "f4")
            break
        elif "exit whatsapp" in ws_command:
            action_text = "Exiting WhatsApp control mode."
            speak("Exiting WhatsApp control mode.")
            break

        elif "select" in ws_command and "me" not in ws_command:
            action_text = "Selecting contact."
            speak("Selecting contact")
            pyautogui.click(x=146, y=119)#x=120+20, y=103)
            time.sleep(0.3)
            pyautogui.hotkey("ctrl", "a")   # select any existing text
            pyautogui.press("backspace")    # clear it
            time.sleep(0.2)
            name = ws_command.replace("select", "").strip()
            while not name :
                action_text = "Contact name please"
                speak("Contact name please")
                name = listen_command().replace("select", "").strip()
            pyautogui.typewrite(name)
            time.sleep(1)
            speak("Select correct or not")
            action_text = "ok "
            done = listen_command()
            if "yes" in done or "ok" in done or "okay" in done or "correct" in done:
                pyautogui.click(x=112, y=296)#Cursor position: x=426, y=107x=112, y=296
                time.sleep(1)
                pyautogui.click(x=428, y=113)#426+40, y=107+40)
            else :
                speak("ok please select again ")
                action_text = " ok "
                pyautogui.click(x=428, y=113)# cordinates of the cross button in search bar of whatsaap 

        elif "select me" in ws_command:
            action_text = "Selecting your chat"
            speak("Selecting your chat")
            pyautogui.click(x=112, y=208)

        elif ws_command.startswith("type"):
            message = ws_command.replace("type", "").strip()
            if message:
                action_text = "Typing your message"
                speak("Typing your message")
                pyautogui.click(x=565+30, y=693)
                time.sleep(0.2)

                # Move cursor to end if there is existing text
                pyautogui.hotkey("ctrl", "end")  # go to end
                pyautogui.press("space")         # add space
                pyautogui.typewrite(message)# Type the new message
            else:
                action_text = "No message detected"
                speak("No message detected")

        elif "send" in ws_command or "enter" in ws_command:
            action_text = "Sending message"
            speak("Sending message")
            pyautogui.press("enter")

        elif "show emojis" in ws_command or "show emojies" in ws_command:
            action_text = "Opening emoji panel"
            speak("Opening emoji panel")
            pyautogui.click(x=536, y=688)
        elif ("back" in ws_command or "undo" in ws_command or "clear" in ws_command) and ("all" not in ws_command ):
            action_text = "BACK"
            speak("Clearing last typed word")
            # Move cursor to end, delete last word
            pyautogui.hotkey("ctrl", "backspace")
        elif "clear all" in ws_command:
            clear_whatsaap_input_box()
            action_text = "Input cleared"
            speak("Input cleared")
        elif "increase brightness" in ws_command:
            increase_brightness()
        elif "decrease brightness" in ws_command:
            decrease_brightness()
        elif "page up" in ws_command:
            page_up()
        elif "page down" in ws_command:
            page_down()
        elif "minimize" in ws_command :
            minimize_window()
        elif "maximize" in ws_command :
            maximize_window()
        elif "switch" in ws_command:
            start_switch()
        elif "next" in ws_command:
            next_window()
        elif "drop" in ws_command:
            drop_window()

        else:
            action_text = "Command not recognized in WhatsApp mode"
            speak("Command not recognized in WhatsApp mode")

def play_home_video(n):
    """
    Play specific video from YouTube home screen by fixed coordinates.
    Supports first 6 videos.
    """
    coords = {
        1: (267, 275),
        2: (710, 273),
        3: (1135, 275),
        4: (185, 688),
        5: (724, 700),
        6: (1137, 681)
    }

    if n in coords:
        x, y = coords[n]
        action_text = "Playing video"
        speak(f"Playing video number {n}")
        pyautogui.click(x, y)
        time.sleep(1)
    else:
        action_text = "Sorry!"
        speak("Sorry, only videos 1 to 6 are supported right now")

# === YOUTUBE CONTROL FUNCTION ===
def youtube_control():
    action_text = "YouTube control mode activated."
    speak("YouTube control mode activated. Say exit YouTube to quit.")
    side_panel_record=0   # when opening youtube this is closed
    video_searched=False
    video_playing=False
    while True:
        command = listen_command()
        if not command:
            continue

        # Exit
        if "close youtube" in command :
            action_text = "Closing youtube"
            speak("Closing youtube")
            pyautogui.hotkey("alt", "f4")
            break
        elif "exit youtube" in command:
            action_text = "Exiting YouTube control mode."
            speak("Exiting YouTube control mode.")
            break

        # Always open menu first to stabilize side panel
        elif "home" in command:
            action_text = "Going to home"
            speak("Going to home")
            if video_playing:
                #pyautogui.click(x=35, y=56)
                pyautogui.click(x=35, y=123)  # home
            else:
                pyautogui.click(x=35, y=123)  # home
                #pyautogui.click(x=30, y=117)  # home
                if video_playing:
                    video_playing=False

        elif "shorts" in command:
            action_text = "Going to shorts"
            speak("Going to shorts")
            if video_playing:
                pyautogui.click(x=35, y=56)
                pyautogui.click(x=33, y=155)  # home
            else:
                pyautogui.click(x=33, y=155)  # home
                #pyautogui.click(x=30, y=181)  # shorts
                if video_playing:
                    video_playing=False

        elif "downloads" in command or "download" in command:
            action_text = "Going to downloads"
            speak("Going to downloads")
            if video_playing:
                pyautogui.click(x=35, y=56)
                time.sleep(0.5)
                pyautogui.click(x=31, y=500)  # home
            else:
                pyautogui.click(x=31, y=500)  # home
                #pyautogui.click(x=30, y=381)  # downloads
                if video_playing:
                    video_playing=False

        # Navigation
        elif "scroll down" in command or "page down" in command:
            pyautogui.click(x=1356, y=57)  # scroll bar 
            for i in range(22):
                pyautogui.press("down")

        elif "scroll up" in command or "page up" in command:
            pyautogui.click(x=1356, y=57)  # scroll bar 
            for i in range(22):
                pyautogui.press("up")

        # Playback controls (keyboard shortcuts)
        elif "pause" in command or "resume" in command:
            if video_playing:
                pyautogui.click(x=461, y=344)
            else :
                pyautogui.click(x=749, y=392)

        elif "next video" in command:
            pyautogui.hotkey("shift", "n")

        elif "previous video" in command:
            pyautogui.hotkey("shift", "p")

        elif "next short" in command or "next" in command:
            pyautogui.press("down")

        elif "previous short" in command or "previous short" in command:
            pyautogui.press("up")
            
        elif "full screen" in command:
            for i in range(2):
                pyautogui.click(x=461, y=344)

        elif "theater mode" in command:
            pyautogui.press("t")

        elif "volume up" in command:
            current = volume.GetMasterVolumeLevelScalar() * 100
            if current<=85:
                new = (current)+15
            else :
                new=100
            volume.SetMasterVolumeLevelScalar(new / 100, None)
            
        elif "volume down" in command:
            current = volume.GetMasterVolumeLevelScalar() * 100
            if current>15:
                new = (current)-15
            else :
                new=0
            volume.SetMasterVolumeLevelScalar(new / 100, None)

        elif "mute" in command:
            pyautogui.press("m")

        # Search
        elif "search" in command:
            action_text = "What do you want to search?"
            speak("What do you want to search?")
            pyautogui.click(x=404, y=59)  # search bar (center top)
            time.sleep(0.3)
            query = listen_command()
            if query:
                pyautogui.hotkey("ctrl", "a")   # select any existing text
                pyautogui.press("backspace")    # clear it
                time.sleep(0.2)
                pyautogui.typewrite(query)
                pyautogui.press("enter")
                action_text = "Searching"
                speak(f"Searching for {query}")
                video_searched=True
                

        elif "play video" in command:
            words = command.split()
            for w in words:
                if w.isdigit():
                    n = int(w)
                    if video_searched :
                        if n == 1:
                            pyautogui.click(338, 220)
                            video_playing=True
                        elif n == 2:
                            pyautogui.click(349, 576)
                            video_playing=True
                    else :
                        play_home_video(n)
                        video_playing=True
                    break
        elif "skip ad" in command:
            pyautogui.click(823, 471)
        elif "close video" in command or "stop video" in command :
            if video_playing :
                action_text = "Going to home"
                speak("Going to home")
                pyautogui.click(x=35, y=56)
                time.sleep(1)
                pyautogui.click(x=35, y=123)  # home
                time.sleep(1)
                speak("Closing the video ")
                time.sleep(1)
                pyautogui.click(x=1313,y=432)
                if video_playing:
                    video_playing=False

        else:
            action_text = "Command not recognized in YouTube mode."
            speak("Command not recognized in YouTube mode.")
# === EDGE CONTROL FUNCTION ===
def ms_edge_control():
    action_text = "Microsoft Edge control mode activated."
    speak("Microsoft Edge control mode activated. Say exit Edge to quit.")
    while True:
        command = listen_command()
        if not command:
            continue

        # Exit
        if "close microsoft edge" in command or "close edge" in command :
            action_text = "Closing Microsoft Edge"
            speak("Closing Microsoft Edge")
            pyautogui.hotkey("alt", "f4")
            break
        elif "exit edge" in command or "exit microsoft edge" in command :
            action_text = "Exiting Microsoft Edge control mode."
            speak("Exiting Microsoft Edge control mode.")
            break

        # === SEARCH ===
        elif "search" in command:
            action_text = "What do you want to search?"
            speak("What do you want to search?")
            query = listen_command()
            if query:
                pyautogui.click(x=129, y=53)   # search bar coordinates
                time.sleep(0.5)
                pyautogui.hotkey("ctrl", "a")  # select all
                pyautogui.press("backspace")   # clear
                pyautogui.typewrite(query)
                pyautogui.press("enter")
                action_text = "Searching"
                speak(f"Searching for {query}")
        # === SEARCH CATEGORY BUTTONS ===
        elif "all" in command:
            pyautogui.click(x=190, y=198)
            action_text = "Showing all results"
            speak("Showing all results")

        elif "images" in command or "show images" in command:
            pyautogui.click(x=367, y=198)
            action_text = "Opening images"
            speak("Opening images")

        elif "videos" in command or "show videos" in command:
            pyautogui.click(x=452, y=200)
            action_text = "Opening videos"
            speak("Opening videos")

        elif "maps" in command or "show maps" in command:
            pyautogui.click(x=524, y=208)
            action_text = "Opening maps"
            speak("Opening maps")

        elif "news" in command or "show news" in command:
            pyautogui.click(x=591, y=201)
            action_text = "Opening news"
            speak("Opening news")

        elif "copilot" in command or "ai" in command:
            pyautogui.click(x=664, y=202)
            action_text = "Opening Copilot"
            speak("Opening Copilot")

        # === ZOOM IN ===
        elif "zoom in" in command:
            pyautogui.hotkey("ctrl", "+")
            action_text = "Zooming in"
            speak("Zooming in")

        # === ZOOM OUT ===
        elif "zoom out" in command:
            pyautogui.hotkey("ctrl", "-")
            action_text = "Zooming out"
            speak("Zooming out")

        # === RESET ZOOM ===
        elif "reset zoom" in command or "default zoom" in command:
            pyautogui.hotkey("ctrl", "0")
            action_text = "Zooming reset"
            speak("Zoom reset")

        # === NEW TAB ===
        elif "new tab" in command:
            pyautogui.hotkey("ctrl", "t")
            action_text = "New tab opened"
            speak("New tab opened")

        # === CLOSE TAB ===
        elif "close tab" in command:
            pyautogui.hotkey("ctrl", "w")
            action_text = "Tab closed"
            speak("Tab closed")

        # === RELOAD TAB ===
        elif "reload" in command or "refresh" in command:
            pyautogui.hotkey("ctrl", "r")
            action_text = "Page reloaded"
            speak("Page reloaded")

        # === NEXT TAB ===
        elif "next tab" in command:
            pyautogui.hotkey("ctrl", "tab")
            action_text = "Switching to next tab"
            speak("Switching to next tab")

        # === PREVIOUS TAB ===
        elif "previous tab" in command:
            pyautogui.hotkey("ctrl", "shift", "tab")
            action_text = "Switching to previous tab"
            speak("Switching to previous tab")

        # === PDF READER MODE ===
        elif "read pdf" in command:
            pyautogui.hotkey("ctrl", "shift", "u")  # read aloud shortcut
            action_text = "Reading PDF aloud"
            speak("Reading PDF aloud")

        # === PAGE DOWN ===
        elif "page down" in command:
            pyautogui.press("pagedown")
            action_text = "Page down"
            speak("Page down")

        # === PAGE UP ===
        elif "page up" in command:
            pyautogui.press("pageup")
            action_text = "Page up"
            speak("Page up")

        else:
            action_text = "Command not recognized in Microsoft Edge mode."
            speak("Command not recognized in Microsoft Edge mode.")

def clear_input_box():
    global y_co
    # Click inside the input bar
    pyautogui.click(x=534, y=682-y_co)
    time.sleep(0.2)
    # Select all and delete
    pyautogui.hotkey("ctrl", "a")
    pyautogui.press("backspace")
# === CHATGPT CONTROL FUNCTION ===
def chatgpt_control():
    global y_co
    action_text = "ChatGPT control mode activated. Say exit chat to quit."
    speak("ChatGPT control mode activated. Say exit chat to quit.")
    y_co = 335     #new_chat in chatgpt has search bar in mid 
    while True:
        command = listen_command()
        if not command:
            continue

        # Exit
        if "close chatgpt" in command or "close gpt" in command :
            action_text = "Closing Chatgpt "
            speak("Closing Chatgpt ")
            pyautogui.hotkey("alt", "f4")
            break
        elif "exit chat" in command or "exit chatgpt" in command  :
            action_text = "Exiting ChatGPT control mode."
            speak("Exiting ChatGPT control mode.")
            break

        # === TYPE TEXT ===
        elif command.startswith("type"):
            text = command.replace("type", "").strip()
            if text:
                pyautogui.click(x=534, y=682-y_co )  # input bar
                time.sleep(0.3)
                pyautogui.hotkey("ctrl", "end")
                pyautogui.typewrite(text + " ", interval=0.05)
                action_text = f"Typing {text}"
                speak(f"Typing {text}")
        elif "clear" in command or "clear all" in command:
            clear_input_box()
            action_text = "Input cleared"
            speak("Input cleared")

        # === DELETE LAST WORD ===
        elif "back" in command:
            pyautogui.hotkey("ctrl", "backspace")
            action_text = "Deleted last word"
            speak("Deleted last word")

        # === SEND / ENTER ===
        elif "send" in command or "enter" in command:
            pyautogui.press("enter")
            y_co = 0 ############################################## first times enter shifts the bar down
            action_text = "Message sent"
            speak("Message sent")

        # === CLICK MIC ===
        elif "mike" in command or "mic" in command:
            pyautogui.click(x=1016, y=670-y_co)
            action_text = "Mic clicked"
            speak("Mic clicked")

        # === CLICK TICK ===
        elif "ok" in command or "okay" in command:
            pyautogui.click(x=1049, y=679-y_co)
            action_text = "Confirmed"
            speak("Confirmed")

        # === CUT ===
        elif "cut" in command:
            pyautogui.click(x=1016, y=670-y_co)
            action_text = "Cut clicked"
            speak("Cut clicked")

        # === NEW CHAT ===
        elif "new chat" in command:
            pyautogui.click(x=36, y=86)
            action_text = "New chat opened"
            speak("New chat opened")

        else:
            action_text = "Command not recognized in ChatGPT control mode."
            speak("Command not recognized in ChatGPT control mode.")

            
def chrome_control():
    action_text = "Google Chrome control mode activated."
    speak("Google Chrome control mode activated. Say exit Chrome to quit.")
    while True:
        command = listen_command()
        if not command:
            continue

        # Exit
        if "close chrome" in command  :
            action_text = "Closing Google Chrome"
            speak("Closing Google Chrome")
            pyautogui.hotkey("alt", "f4")
            break
        elif "exit chrome" in command:
            action_text = "Exiting Google Chrome control mode."
            speak("Exiting Google Chrome control mode.")
            break

        # === SEARCH ===
        elif "search" in command:
            action_text = "What do you want to search?"
            speak("What do you want to search?")
            query = listen_command()
            if query:
                pyautogui.click(x=174, y=62)   # Chrome search bar coordinates
                time.sleep(0.5)
                pyautogui.hotkey("ctrl", "a")  # select all
                pyautogui.press("backspace")   # clear
                pyautogui.typewrite(query)
                pyautogui.press("enter")
                action_text = f"Searching for {query}"
                speak(f"Searching for {query}")
        # === IMAGES ===
        elif "images" in command or "show images" in command:
            pyautogui.click(x=322, y=198)
            action_text = "Opening images"
            speak("Opening images")

        # === VIDEOS ===
        elif "videos" in command or "show videos" in command:
            pyautogui.click(x=392, y=199)
            action_text = "Opening videos"
            speak("Opening videos")

        # === SHOPPING ===
        elif "shopping" in command or "show shopping" in command:
            pyautogui.click(x=625, y=200)
            action_text = "Opening shopping results"
            speak("Opening shopping results")

        # === ZOOM IN ===
        elif "zoom in" in command:
            pyautogui.hotkey("ctrl", "+")
            action_text = "Zooming in"
            speak("Zooming in")

        # === ZOOM OUT ===
        elif "zoom out" in command:
            pyautogui.hotkey("ctrl", "-")
            action_text = "Zooming out"
            speak("Zooming out")

        # === RESET ZOOM ===
        elif "reset zoom" in command or "default zoom" in command:
            pyautogui.hotkey("ctrl", "0")
            action_text = "Zoom reset"
            speak("Zoom reset")

        # === NEW TAB ===
        elif "new tab" in command:
            pyautogui.hotkey("ctrl", "t")
            action_text = "New tab opened"
            speak("New tab opened")

        # === CLOSE TAB ===
        elif "close tab" in command:
            pyautogui.hotkey("ctrl", "w")
            action_text = "Tab closed"
            speak("Tab closed")

        # === RELOAD TAB ===
        elif "reload" in command or "refresh" in command:
            pyautogui.hotkey("ctrl", "r")
            action_text = "Page reloaded"
            speak("Page reloaded")

        # === NEXT TAB ===
        elif "next tab" in command:
            pyautogui.hotkey("ctrl", "tab")
            action_text = "Switching to next tab"
            speak("Switching to next tab")

        # === PREVIOUS TAB ===
        elif "previous tab" in command:
            pyautogui.hotkey("ctrl", "shift", "tab")
            action_text = "Switching to previous tab"
            speak("Switching to previous tab")

        # === PAGE DOWN ===
        elif "page down" in command:
            pyautogui.press("pagedown")
            action_text = "Page down"
            speak("Page down")

        # === PAGE UP ===
        elif "page up" in command:
            pyautogui.press("pageup")
            action_text = "Page up"
            speak("Page up")

        else:
            action_text = "Command not recognized in Chrome mode."
            speak("Command not recognized in Chrome mode.")

def go_to_folder(path, name):
    # Focus address bar -> type path -> Enter
    pyautogui.hotkey("alt", "d")
    time.sleep(0.2)
    pyautogui.typewrite(path)
    time.sleep(0.2)
    pyautogui.press("enter")
    time.sleep(1)
    action_text = f"Entering {name}"
    speak(f"Entering {name}")

def press_arrow(direction, times=1):
    for _ in range(times):
        pyautogui.press(direction)
        time.sleep(0.1)
    if times == 1:
        action_text = f"Moving {direction}"
        speak(f"Moving {direction}")
    else:
        action_text = f"Moving {direction} {times} times"
        speak(f"Moving {direction} {times} times")
# ---- Folder positions for left/right navigation ----
folder_positions = {
    "desktop": 0,
    "downloads": 1,
    "documents": 2,
    "pictures": 3,
    "music": 4,
    "videos": 5
}
l_or_r=0

def explorer_control():
    global l_or_r
    action_text = "File Explorer control started."
    speak("File Explorer control started. Say stop to exit.")

    while True:
        command = listen_command()
        if not command:
            continue

        # ---- Stop ----
        if "close file explorer" in command or "close files" in command :
            action_text = "Closing File Explorer"
            speak("Closing File Explorer ")
            pyautogui.hotkey("alt", "f4")
            break
        elif "stop" in command or "exit" in command :
            action_text = "Stopping File Explorer control"
            speak("Stopping File Explorer control")
            break

        # ---- Activate Explorer ----
        pyautogui.click(1276, 307)
        time.sleep(0.2)

        # ---- Folder navigation with dynamic l_or_r tracking ----
        matched_folder = None
        for folder in folder_positions:
            if folder in command:
                matched_folder = folder
                break

        if matched_folder:
            target_pos = folder_positions[matched_folder]
            moves = target_pos - l_or_r

            if moves > 0:
                for _ in range(moves):
                    pyautogui.press("right")
                    time.sleep(0.1)
                action_text = "Moved right"
                speak(f"Moved right {moves} times to {matched_folder}")
            elif moves < 0:
                for _ in range(abs(moves)):
                    pyautogui.press("left")
                    time.sleep(0.1)
                action_text = "Moved left"
                speak(f"Moved left {abs(moves)} times to {matched_folder}")
            elif moves==0:
                pyautogui.press("right")
                time.sleep(0.1)
                pyautogui.press("left")
                time.sleep(0.1)

            # Enter to open folder
            pyautogui.press("enter")
            action_text = f"Opening {matched_folder}"
            speak(f"Opening {matched_folder}")
            l_or_r = target_pos
            continue

        # ---- Arrow key navigation ----
        if "down" in command:
            times = 1
            for word in command.split():
                if word.isdigit():
                    times = int(word)
            press_arrow("down", times)

        elif "up" in command:
            times = 1
            for word in command.split():
                if word.isdigit():
                    times = int(word)
            press_arrow("up", times)

        elif "left" in command:
            times = 1
            for word in command.split():
                if word.isdigit():
                    times = int(word)
            press_arrow("left", times)

        elif "right" in command or "write" in command :
            times = 1
            for word in command.split():
                if word.isdigit():
                    times = int(word)
            press_arrow("right", times)

        # ---- Enter key ----
        elif "enter" in command or "open this" in command:
            pyautogui.press("space")   # space = activates focus on the item
            time.sleep(0.2)
            pyautogui.press("enter")
            action_text = "Exiting..."
            speak("Opening selected item")

        # ---- Go back / next ----
        elif "go back" in command or "back" in command:
            pyautogui.hotkey("alt", "left")
            action_text = "Going back"
            speak("Going back")

        elif "go next" in command or "forward" in command:
            pyautogui.hotkey("alt", "right")
            action_text = "Going forward"
            speak("Going forward")
        elif "select all and play" in command or "play" in command:
            # Select all files/folders
            pyautogui.hotkey("ctrl", "a")
            time.sleep(0.3)

            # Right click at given coordinates (context menu position)
            pyautogui.click(256, 121, button="right")
            time.sleep(0.3)

            # Move down twice in context menu
            pyautogui.press("down", presses=2, interval=0.2)

            # Hit Enter to confirm (Play option)
            pyautogui.press("enter")

            action_text = "Playing all selected items"
            speak("Playing all selected items")
#################################################################### multiple commands at a time
def split_commands(command):
    """
    Splits a user command into separate tasks,
    duplicating the action word for each target.

    Examples:
    "open calculator and edge" -> ["open calculator", "open edge"]
    "open whatsapp and exit" -> ["open whatsapp", "exit"]
    "hello vishva open calculator and edge and play music then exit"
        -> ["hello vishva", "open calculator", "open edge", "play music", "exit"]
    """
    if not command or not command.strip():
        return []

    command = command.lower().strip()
    tasks = []

    # Primary action keywords
    actions = ["open", "close", "start", "play", "exit", "quit", "turn on", "turn off", "tell me"]

    words = command.split()
    current_action = None
    current_task = []
    i = 0

    while i < len(words):
        word = words[i]
        match = None

        # Match if word starts an action
        for action in actions:
            action_words = action.split()
            if words[i:i + len(action_words)] == action_words:
                match = action
                break

        if match:
            # Save previous task if exists
            if current_action and current_task:
                tasks.append(f"{current_action} {' '.join(current_task)}".strip())
            elif not current_action and current_task:
                # If something came before any known action (like 'hello vishva')
                tasks.append(' '.join(current_task).strip())

            current_action = match
            current_task = []
            i += len(match.split())
            continue

        # Split tasks on 'and' or 'then'
        if word in ["and", "then"]:
            if current_action and current_task:
                tasks.append(f"{current_action} {' '.join(current_task)}".strip())
            current_task = []
        else:
            current_task.append(word)
        i += 1

    # Add last collected task
    if current_action and current_task:
        tasks.append(f"{current_action} {' '.join(current_task)}".strip())
    elif not current_action and current_task:
        tasks.append(' '.join(current_task).strip())

    # ✅ Handle trailing exit/quit safely
    if command.endswith("exit") and (not tasks or "exit" not in tasks[-1]):
        tasks.append("exit")
    elif command.endswith("quit") and (not tasks or "quit" not in tasks[-1]):
        tasks.append("quit")

    return tasks

# Main loop
running = True 
while running:
    command = listen_command()
    if command:
        com=split_commands(command.lower())######################check multiple commands
        #print(com)### for checking the command what is recognzied
        for i in com:
            command=i
            #print(command)
            if "exit" in command or "quit" in command:
                status_text = "Exiting..."
                speak("Exiting. Goodbye!")

                if mini and mini.winfo_exists():
                    mini.quit()
                    print("Mini window closed ✅")
                running = False
                break
            elif "minimize" in command or "minimise" in command:
                status_text = "Minimizing"
                speak("Minimized ")
                min_button()
            elif "maximize" in command  :
                status_text = "Maximized"
                speak("Maximized ")
                mini.deiconify()
            elif "hello" in command:
                status_text = "Hi Shiv!"
                speak("Hi Shiv! Hope things are running smooth today. How can I assist you?")
            elif "time" in command or "date" in command or " current date and time" in command :
                now = datetime.now()
                current_time = now.strftime("%I:%M %p")   # Example: 08:45 PM
                current_date = now.strftime("%A, %d %B %Y")  # Example: Tuesday, 07 October 2025
                status_text = f"Shiv, it's {current_time} right now,\n and today is {current_date}."
                speak(f"Shiv, it's {current_time} right now, and today is {current_date}.")
            elif "open" in command :########################3open
                open_app(command)
            elif "close" in command :##########################3close
                close_app(command)
            elif "turn" in command :################################3turn
                if "turn on" in command: ####################################turn on 
                    turn_on_features()
                elif "turn off" in command :
                    turn_off_features()############################turn off
            elif "press" in command :
                speak("pressing ")
                if "left" in command:
                    pyautogui.press("left")
                elif "right" in command:
                    pyautogui.press("right")
                elif "up" in command:
                    pyautogui.press("up")
                elif "down" in command:
                    pyautogui.press("down")
                else:
                    print("Arrow key not recognized.")
            elif "enter" in command:###########################################enter
                pyautogui.press("enter")  # just once
            elif "scroll up" in command:
                scroll_up()
            elif "scroll down" in command:
                scroll_down()
            elif "shutdown" in command:
                shutdown_pc()
            elif "increase brightness" in command:
                increase_brightness()
            elif "decrease brightness" in command:
                decrease_brightness()
            elif "volume up" in command:
                current = volume.GetMasterVolumeLevelScalar() * 100
                if current<=85:
                    new = (current)+15
                else :
                    new=100
                volume.SetMasterVolumeLevelScalar(new / 100, None)
                
            elif "volume down" in command:
                current = volume.GetMasterVolumeLevelScalar() * 100
                if current>15:
                    new = (current)-15
                else :
                    new=0
                volume.SetMasterVolumeLevelScalar(new / 100, None)
            elif "page up" in command:
                page_up()
            elif "page down" in command:
                page_down()
            elif "play music" in command:
                play_music()   # change path to your folder
            elif "tell me" in command:
                query = command.replace("tell me", "").strip()
                chatbot_response(query)
            elif "minimize" in command :
                minimize_window()
            elif "maximize" in command :
                maximize_window()
            elif "switch" in command:
                start_switch()

            elif "next" in command:
                next_window()

            elif "drop" in command:
                drop_window()
            elif "start" in command:
                if "whatsapp" in command:#####################whatsaap control system 
                    whatsaap_control()
                elif "youtube" in command :
                    youtube_control()#########################youtube control system
                elif "microsoft edge" in command or "edge" in command :
                    ms_edge_control()
                elif "chatgpt" in command or "gpt" in command:
                    chatgpt_control()
                elif "chrome" in command or "google chrome" in command:
                    chrome_control()
                elif "file explorer" in command or "explorer" in command or "windows explorer" in command :
                    explorer_control()
            time.sleep(2)
    status_text = "Listening..."
    action_text = ""
    if not running:
        break  # exit while loop immediately
                
print("Thank You Sir ")
