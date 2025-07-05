from django import forms

class PatientForm(forms.Form):
    # Personal Information
    age = forms.FloatField(label='Age (years)')
    height = forms.FloatField(label='Height (cm)')
    weight = forms.FloatField(label='Weight (kg)')
    bmi = forms.FloatField(label='BMI')
    sex = forms.ChoiceField(choices=[('Male', 'Male'), ('Female', 'Female')])
    
    # Clinical Measurements
    body_temperature = forms.FloatField(label='Body Temperature (°C)')
    wbc_count = forms.FloatField(label='WBC Count (10^9/L)')
    neutrophil_percentage = forms.FloatField(label='Neutrophil Percentage (%)')
    crp = forms.FloatField(label='CRP (mg/L)')
    length_of_stay = forms.IntegerField(label='Length of Stay (days)')
    
    # Alvarado Score Components
    alvarado_numeric = forms.IntegerField(label='Alvarado Numeric Score (1-10)')
    alvarado_score_cat = forms.ChoiceField(choices=[
        ('Low', 'Low (1-4)'), 
        ('Intermediate', 'Intermediate (5-6)'), 
        ('High', 'High (7-10)')
    ])
    migratory_pain = forms.BooleanField(label='Migratory Pain', required=False)
    lower_right_abd_pain = forms.BooleanField(label='Lower Right Abdominal Pain', required=False)
    nausea = forms.BooleanField(label='Nausea/Vomiting', required=False)
    loss_of_appetite = forms.BooleanField(label='Loss of Appetite', required=False)
    contralateral_rebound_tenderness = forms.BooleanField(
        label='Contralateral Rebound Tenderness', required=False)
    coughing_pain = forms.BooleanField(label='Pain on Coughing', required=False)
    
    # Ultrasound Findings
    appendix_on_us = forms.ChoiceField(
        choices=[('Yes', 'Yes'), ('No', 'No'), ('Uncertain', 'Uncertain')],
        label='Appendix Visible on Ultrasound'
    )
    
    # Peritonitis Status
    peritonitis = forms.ChoiceField(
        choices=[('None', 'None'), ('Local', 'Local'), ('Generalized', 'Generalized')],
        label='Peritonitis'
    )
    peritonitis_generalized = forms.BooleanField(label='Generalized Peritonitis', required=False)
    peritonitis_local = forms.BooleanField(label='Local Peritonitis', required=False)
    peritonitis_none = forms.BooleanField(label='No Peritonitis', required=False)
    
    # Other Clinical Data
    stool_normal = forms.ChoiceField(
        choices=[('Yes', 'Yes'), ('No', 'No')],
        label='Normal Stool'
    )
    abnormal_urinalysis = forms.ChoiceField(
        choices=[('Yes', 'Yes'), ('No', 'No')],
        label='Abnormal Urinalysis'
    )
    management = forms.ChoiceField(
        choices=[('Surgical', 'Surgical'), ('Conservative', 'Conservative')],
        label='Management Plan'
    )
    
    # Image Upload
    ultrasound_image = forms.ImageField(label='Upload Ultrasound Image')