import json 
from pathlib import Path

import cv2
import numpy as np
import streamlit as st
from PIL import Image
from tensorflow import keras

CROP = 96
THE_ROWS, THE_COLS = 48, 64
HERE = Path(__file__).parent

@st.cache_resource

 
def everything_loaded():
  model = keras.models.load_model(HERE / "models" / "classifier.keras", compile = False)
  name = json.loads((HERE / "models"/ 'labels.json').read_text())
  box = json.loads((HERE / 'models'/ 'boxes.json').read_text())
  return model, name, box

def sign_crop(the_picture, the_box, pad = 0.15):
  x1, y1, x2, y2 = the_box
  the_side = max(x2 - x1, y2 -y1) * (1 + 2 * pad)
  xc, yc = (x1 + x2) / 2, (y1 + y2) / 2
  height, width = the_picture.shape[:2]
  left, right = int(max(0, xc - the_side /2)) , int(min(width, xc + the_side / 2 + 1))
  top, bottom = int(max(0, yc - the_side /2)) , int(min(height, yc + the_side / 2 + 1))
  return cv2.resize(the_picture[top:bottom, left:right],(CROP, CROP))

@st.cache_resource
def load_finder():
  return keras.models.load_model(HERE / "models" / "finder.keras", compile = False)

the_finder = load_finder()

def locate_sign(picture):
  h, w = picture.shape[:2]
  the_answer = the_finder.predict(cv2.resize(picture, (512, 384))[None], verbose = 0)
  square = int(the_answer['where'][0].argmax())
  the_row, the_col = square // THE_COLS, square % THE_COLS
  xc, yc = (the_col + 0.5) / THE_COLS * w, (the_row + 0.5) / THE_ROWS * h
  wb, hb = the_answer['size'][0] * (w, h)
  wb, hb = max(wb, 8), max(hb, 8)
  return [int(max(0, xc = wb / 2)), int(max(0, yc - hb /2)),
          int(min(w, xc + wb /2)), int (min(h, yc + hb / 2))]
  

the_model_classifier, NEW_CLASSES,  boxes = everything_loaded()

st.title("Traffic sign identifier")
st.write("Choose a road photo, find the sign and wrap a box around it and the network around it" )

for_upload = st.file_uploader("Upload a road photo", type = ['png', 'jpg', 'jpeg'])
the_examples = sorted((HERE / 'examples').glob("*.png"))
the_choice = st.selectbox("Or use a phtot that the network has not trained on", the_examples, format_func = lambda p: p.stem)
the_picture = np.array(Image.open(for_upload or the_choice).convert("RGB"))
height, width = the_picture.shape[:2]

if st.toogle("et the finder place the box", value = True):
  start = locate_sign(the_picture)
elif for_upload:
  start = [width //3, height // 3, width //2, height //2]
else:
 start = boxes[the_choice.stem]left, right = st.slider("Left and right edge of the sign", 0, width, (start[0], start[2]))

left, right = st.slider("Left and right edge of the sign", 0, width, (start[0], start[2])
top, bottom = st.slider("Top and bottom edge of the sign", 0, height, (start[1], start[3])) 
if right - left < 5 or bottom - top < 5:
  st.warning("Make the box bigger by a bit")
  st.stop()

the_crop = sign_crop(the_picture,(left, top, right, bottom))
probs = the_model_classifier.predict(the_crop[None], verbose = 0)[0]
best_answer = int(probs.argmax())

show_answer = the_picture.copy()
cv2.rectangle(show_answer, (left, top), (right, bottom), (255, 0, 0), 3)
photo_side, answer_side = st.columns([2,1])
photo_side.image(show_answer)
with answer_side:
  st.image(the_crop, width = 160, caption = 'What the network sees')
  if probs[best_answer] < 0.5:
    st.warning(f"Maybe {NEW_CLASSES[best_answer]}, but I'm not sure.")
  else:
    st.success(f"This is: {NEW_CLASSES[best_answer]}")
  st.bar_chart({NEW_CLASSES[i]: float(probs[i]) for i in probs.argsort()[::-1][:3]}, horizontal = True)
st.caption("There are 9 traffic signs. Any other will get one of those names")
