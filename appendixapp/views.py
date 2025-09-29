from django.shortcuts import render, redirect
from django.conf import settings
from .forms import PatientForm
import os
from tensorflow import keras
import tensorflow as tf
import joblib
import numpy as np
import pandas as pd
from PIL import Image
import uuid
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

model = None
preprocessor = None 
@csrf_exempt
def text_to_speech(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('text', '')
            
            # In a real implementation, you might use a TTS service here
            # For now, we'll just return the text to be spoken by the browser's SpeechSynthesis API
            
            return JsonResponse({
                'status': 'success',
                'text': text
            })
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=400)
    return JsonResponse({
        'status': 'error',
        'message': 'Invalid request method'
    }, status=405)
def about(request):
    return render(request,  'about.html') 
def load_model():
    global model, preprocessor
     
    def weighted_binary_crossentropy(y_true, y_pred): 
        y_true = tf.cast(y_true, tf.float32)
        y_pred = tf.cast(y_pred, tf.float32)
        weight_for_0 = 4.60
        weight_for_1 = 1.28
        weights = tf.where(y_true == 1, weight_for_1, weight_for_0)
        bce = tf.keras.losses.binary_crossentropy(y_true, y_pred)
        return tf.reduce_mean(bce * weights)
    
    if model is None:
        custom_objects = {'weighted_binary_crossentropy': weighted_binary_crossentropy}
        model = keras.models.load_model(os.path.join(settings.BASE_DIR, 'appendicitis_model.keras'), 
                                      custom_objects=custom_objects)
        preprocessor = joblib.load(os.path.join(settings.BASE_DIR, 'preprocessor.joblib'))
def index(request):
    load_model()
    if request.method == 'POST':
        print("Form submitted!")  
        form = PatientForm(request.POST, request.FILES)
        print("Form is valid?", form.is_valid())  
        print("Files received:", request.FILES)  
        
        if form.is_valid():
            print("Processing valid form...")
            
            try:
                # 1. Ensure media directory exists
                os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
                
                # 2. Handle file upload with unique filename
                image = form.cleaned_data['ultrasound_image']
                ext = os.path.splitext(image.name)[1]
                unique_filename = f"{uuid.uuid4()}{ext}"
                image_path = os.path.join(settings.MEDIA_ROOT, unique_filename)
                
                # 3. Save the file chunk by chunk
                with open(image_path, 'wb+') as destination:
                    for chunk in image.chunks():
                        destination.write(chunk)
                
                # 4. Prepare patient data
                patient_data = {
                    'Age': form.cleaned_data['age'],
                    'BMI': form.cleaned_data['bmi'],
                    'Height': form.cleaned_data['height'],
                    'Weight': form.cleaned_data['weight'],
                    'Length_of_Stay': form.cleaned_data['length_of_stay'],
                    'Body_Temperature': form.cleaned_data['body_temperature'],
                    'WBC_Count': form.cleaned_data['wbc_count'],
                    'Neutrophil_Percentage': form.cleaned_data['neutrophil_percentage'],
                    'CRP': form.cleaned_data['crp'],
                    'Alvarado_Numeric': form.cleaned_data['alvarado_numeric'],
                    'Sex': form.cleaned_data['sex'],
                    'Alvarado_Score_Cat': form.cleaned_data['alvarado_score_cat'],
                    'Appendix_on_US': form.cleaned_data['appendix_on_us'],
                    'Peritonitis': form.cleaned_data['peritonitis'],
                    'Stool_normal': form.cleaned_data['stool_normal'],
                    'Abnormal_Urinalysis': form.cleaned_data['abnormal_urinalysis'],
                    'Management': form.cleaned_data['management'],
                    'Migratory_Pain': 1 if form.cleaned_data['migratory_pain'] else 0,
                    'Lower_Right_Abd_Pain': 1 if form.cleaned_data['lower_right_abd_pain'] else 0,
                    'Nausea': 1 if form.cleaned_data['nausea'] else 0,
                    'Loss_of_Appetite': 1 if form.cleaned_data['loss_of_appetite'] else 0,
                    'Contralateral_Rebound_Tenderness': 1 if form.cleaned_data['contralateral_rebound_tenderness'] else 0,
                    'Coughing_Pain': 1 if form.cleaned_data['coughing_pain'] else 0,
                    'Peritonitis_generalized': 1 if form.cleaned_data['peritonitis_generalized'] else 0,
                    'Peritonitis_local': 1 if form.cleaned_data['peritonitis_local'] else 0,
                    'Peritonitis_none': 1 if form.cleaned_data['peritonitis_none'] else 0,
                }
                
                # 5. Make prediction
                img = Image.open(image_path).convert('RGB')
                img = img.resize((224, 224))
                img_array = tf.keras.preprocessing.image.img_to_array(img) / 255.0
                img_array = np.expand_dims(img_array, axis=0)
                
                patient_df = pd.DataFrame([patient_data])
                tabular_processed = preprocessor.transform(patient_df)
                tabular_processed = tabular_processed.astype(np.float32)
                
                proba = model.predict([img_array, tabular_processed])[0][0]
                
                # 6. Prepare results
                result = {
                    'probability': float(proba),
                    'diagnosis': 'Appendicitis' if proba > 0.5 else 'Normal',
                    'confidence': max(proba, 1-proba),
                    'image_url': os.path.join(settings.MEDIA_URL, unique_filename),
                    'patient_data': patient_data
                }
                
                return render(request,  'result.html', {'result': result})
                
            except Exception as e:
                print(f"Error during processing: {str(e)}")  # Debugging
                return render(request,  'index.html', {
                    'form': form,
                    'error': f"System error: {str(e)}"
                })
        else:
            print("Form errors:", form.errors)  # Debugging
            return render(request,  'index.html', {
                'form': form,
                'error': "Please correct the errors below"
            })
    else:
        form = PatientForm()
    
    return render(request, 'index.html', {'form': form})