from rounding import round_number

## fix Q9 (ADD) ##
from qt_units import qt_in_msec, heart_rate_bpm
## fix Q9 ##

def rautaharju_calculator_explanation(input_variables):
    ## fix Q9 (REPLACE) ##
    # heart_rate = input_variables["heart_rate"][0]
    # qt_interval = input_variables["qt_interval"][0]

    heart_rate = heart_rate_bpm(*input_variables["heart_rate"])
    qt_interval = qt_in_msec(*input_variables["qt_interval"])
    ## fix Q9 ##

    explanation = "The corrected QT interval using the Rautaharju formula is computed as QTc = QT interval x (120 + HR) / 180, where QT interval is in msec, and HR is the heart rate in beats per minute.\n"

    explanation += f"The QT interval is {qt_interval} msec.\n"
    explanation += f"The patient's heart rate is {heart_rate} beats per minute.\n"

    qt_c = round_number(qt_interval * (120 + heart_rate) / 180)
    
    explanation += f"Hence, plugging in these values, we will get {qt_interval} x (120 + {heart_rate}) / 180 = {qt_c}.\n"
    explanation += f"The patient's corrected QT interval (QTc) is {qt_c} msec."

    return {"Explanation": explanation, "Answer": qt_c}

