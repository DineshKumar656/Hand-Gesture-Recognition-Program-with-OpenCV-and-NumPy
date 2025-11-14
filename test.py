##from tensorflow.keras.models import Sequential, model_from_json
##from keras.models import load_model
##from keras.models import model_from_json
##import numpy as np
##
##
##json_file = open('model.json', 'r')
##loaded_model_json = json_file.read()
##json_file.close()
##model = model_from_json(loaded_model_json)
##model.load_weights("model.h5")
##print("Loaded model from disk")
##
##
##def classify(img_file):
##    img_name = img_file
##    test_image = image.load_img(img_name, target_size = (256, 256),grayscale=True)
##
##    test_image = image.img_to_array(test_image)
##    test_image = np.expand_dims(test_image, axis=0)
##    result = model.predict(test_image)
##    arr = np.array(result[0])
##    print("ARRAY",arr)
##    maxx = np.amax(arr)
##    max_prob = arr.argmax(axis=0)
##    max_prob = max_prob + 1
##    classes=["NONE", "ONE", "TWO", "THREE", "FOUR", "FIVE"]
##    result = classes[max_prob - 1]
##    print("Ing_name",img_name,"RESULT",result)
##
##
##import os
##path = 'C:/Users/hp/Documents/LEARNNINGS/NOVITECH.intern/ARTIFICIAL INTELLIGENCE.intern/DAY 14/checck'
##files = []
### r=root, d=directories, f = files
##for r, d, f in os.walk(path):
##   for file in f:
##     if '.png' in file:
##       files.append(os.path.join(r, file))
##
##for f in files:
##   classify(f)
##   print('\n')

##from tensorflow.keras.models import model_from_json
##from tensorflow.keras.preprocessing import image
from tensorflow.keras.models import model_from_json, load_model
import numpy as np
import os

# Load model
with open('model.json', 'r') as json_file:
    loaded_model_json = json_file.read()

model = model_from_json(loaded_model_json)
model.load_weights("model.h5")
print("✅ Loaded model from disk")

# Classification function
def classify(img_file):
    test_image = image.load_img(img_file, target_size=(256, 256), color_mode='grayscale')
    test_image = image.img_to_array(test_image)
    test_image = np.expand_dims(test_image, axis=0)

    result = model.predict(test_image)
    arr = np.array(result[0])
    print("🔍 Prediction array:", arr)

    max_prob = arr.argmax()
    classes = ["NONE", "ONE", "TWO", "THREE", "FOUR", "FIVE"]
    prediction = classes[max_prob]

    print(f"🖼️ Image: {img_file} → Predicted Class: {prediction}")

# Run classification on all PNG files
path = 'C:/Users/hp/Documents/LEARNNINGS/NOVITECH.intern/ARTIFICIAL INTELLIGENCE.intern/DAY 14/checck'
files = [os.path.join(r, file) for r, _, f in os.walk(path) for file in f if file.endswith('.png')]

for f in files:
    classify(f)
    print('\n')
